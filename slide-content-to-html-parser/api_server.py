#!/usr/bin/env python3
"""
API Proxy Server for HTML Slide Generator
Handles Claude Opus and GPT-4o API calls to avoid CORS issues
Also handles file saving for training data
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import anthropic
import openai
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

app = Flask(__name__)

# Enable CORS for all routes and origins
CORS(app)

# Output directory for training data
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
TRAINING_FILE = os.path.join(OUTPUT_DIR, 'training_data.jsonl')
FAILED_FILE = os.path.join(OUTPUT_DIR, 'failed_slides.json')
PROGRESS_FILE = os.path.join(OUTPUT_DIR, 'progress.json')

# Initialize API clients
anthropic_client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

# OpenAI uses OPENAI_API_KEY environment variable automatically
# No need to initialize client here, use module-level functions
import openai as openai_module
if os.environ.get("OPENAI_API_KEY"):
    openai_module.api_key = os.environ.get("OPENAI_API_KEY")

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'anthropic_key': 'set' if os.environ.get("ANTHROPIC_API_KEY") else 'missing',
        'openai_key': 'set' if os.environ.get("OPENAI_API_KEY") else 'missing'
    })

@app.route('/api/claude', methods=['POST'])
def call_claude():
    """Proxy Claude Opus API calls"""
    try:
        data = request.json
        
        # Extract parameters
        system_prompt = data.get('system')
        user_prompt = data.get('user')
        model = data.get('model', 'claude-opus-4-20250514')
        max_tokens = data.get('max_tokens', 16000)
        temperature = data.get('temperature', 0.7)
        
        # Call Claude API
        message = anthropic_client.messages.create(
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system_prompt,
            messages=[{
                'role': 'user',
                'content': user_prompt
            }]
        )
        
        # Extract text response
        response_text = message.content[0].text
        
        return jsonify({
            'success': True,
            'content': response_text,
            'usage': {
                'input_tokens': message.usage.input_tokens,
                'output_tokens': message.usage.output_tokens
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/gpt4o-vision', methods=['POST'])
def call_gpt4o_vision():
    """Proxy GPT-4o Vision API calls"""
    try:
        data = request.json
        
        # Extract parameters
        text_prompt = data.get('text')
        image_data_url = data.get('image')
        
        # Call OpenAI API using module-level method for compatibility
        from openai import OpenAI
        client = OpenAI()  # Will use OPENAI_API_KEY from environment
        
        response = client.chat.completions.create(
            model='gpt-4o',
            max_tokens=500,
            messages=[{
                'role': 'user',
                'content': [
                    {
                        'type': 'text',
                        'text': text_prompt
                    },
                    {
                        'type': 'image_url',
                        'image_url': {
                            'url': image_data_url
                        }
                    }
                ]
            }]
        )
        
        # Extract response
        content = response.choices[0].message.content
        
        return jsonify({
            'success': True,
            'content': content,
            'usage': {
                'prompt_tokens': response.usage.prompt_tokens,
                'completion_tokens': response.usage.completion_tokens
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ============== File Saving Endpoints ==============

@app.route('/api/save-training', methods=['POST'])
def save_training():
    """Append a training entry to the JSONL file"""
    try:
        data = request.json
        entry = data.get('entry')
        
        if not entry:
            return jsonify({'success': False, 'error': 'No entry provided'}), 400
        
        # Append to JSONL file
        with open(TRAINING_FILE, 'a', encoding='utf-8') as f:
            f.write(json.dumps(entry, ensure_ascii=False) + '\n')
        
        # Count lines to return current count
        with open(TRAINING_FILE, 'r', encoding='utf-8') as f:
            count = sum(1 for _ in f)
        
        return jsonify({
            'success': True,
            'message': 'Training entry saved',
            'total_entries': count,
            'file': TRAINING_FILE
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/save-failed', methods=['POST'])
def save_failed():
    """Append a failed slide to the failed slides JSON file"""
    try:
        data = request.json
        failed_slide = data.get('failed_slide')
        
        if not failed_slide:
            return jsonify({'success': False, 'error': 'No failed slide provided'}), 400
        
        # Load existing failed slides or create empty list
        failed_slides = []
        if os.path.exists(FAILED_FILE):
            with open(FAILED_FILE, 'r', encoding='utf-8') as f:
                try:
                    failed_slides = json.load(f)
                except json.JSONDecodeError:
                    failed_slides = []
        
        # Append new failed slide
        failed_slides.append(failed_slide)
        
        # Save back to file
        with open(FAILED_FILE, 'w', encoding='utf-8') as f:
            json.dump(failed_slides, f, indent=2, ensure_ascii=False)
        
        return jsonify({
            'success': True,
            'message': 'Failed slide saved',
            'total_failed': len(failed_slides),
            'file': FAILED_FILE
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/save-progress', methods=['POST'])
def save_progress():
    """Save generation progress to file"""
    try:
        data = request.json
        progress = data.get('progress')
        
        if not progress:
            return jsonify({'success': False, 'error': 'No progress provided'}), 400
        
        # Save progress to file
        with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
            json.dump(progress, f, indent=2, ensure_ascii=False)
        
        return jsonify({
            'success': True,
            'message': 'Progress saved',
            'file': PROGRESS_FILE
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/load-progress', methods=['GET'])
def load_progress():
    """Load generation progress from file"""
    try:
        if not os.path.exists(PROGRESS_FILE):
            return jsonify({
                'success': True,
                'progress': None,
                'message': 'No progress file found'
            })
        
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            progress = json.load(f)
        
        return jsonify({
            'success': True,
            'progress': progress
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/reset-data', methods=['POST'])
def reset_data():
    """Reset all training data files"""
    try:
        # Remove files if they exist
        for filepath in [TRAINING_FILE, FAILED_FILE, PROGRESS_FILE]:
            if os.path.exists(filepath):
                os.remove(filepath)
        
        return jsonify({
            'success': True,
            'message': 'All data files reset'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get current training data statistics"""
    try:
        stats = {
            'training_entries': 0,
            'failed_slides': 0,
            'has_progress': False
        }
        
        if os.path.exists(TRAINING_FILE):
            with open(TRAINING_FILE, 'r', encoding='utf-8') as f:
                stats['training_entries'] = sum(1 for _ in f)
        
        if os.path.exists(FAILED_FILE):
            with open(FAILED_FILE, 'r', encoding='utf-8') as f:
                try:
                    failed = json.load(f)
                    stats['failed_slides'] = len(failed)
                except:
                    pass
        
        stats['has_progress'] = os.path.exists(PROGRESS_FILE)
        
        return jsonify({
            'success': True,
            'stats': stats
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    # Check for API keys
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("⚠️  WARNING: ANTHROPIC_API_KEY not found in .env file")
    if not os.environ.get("OPENAI_API_KEY"):
        print("⚠️  WARNING: OPENAI_API_KEY not found in .env file")
    
    print("🚀 Starting API Proxy Server on http://localhost:5001")
    print("📝 Make sure your .env file is in the parent directory")
    print("🔑 API Keys loaded from .env")
    
    # Using port 5001 because macOS uses 5000 for AirPlay Receiver
    app.run(host='127.0.0.1', port=5001, debug=True)

