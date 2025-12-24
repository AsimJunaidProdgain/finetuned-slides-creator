#!/usr/bin/env python3
"""
Flask API Server for Slide Generation Web Interface
Provides REST API for managing report processing and serving slides
"""

from flask import Flask, jsonify, request, send_file, send_from_directory
from flask_cors import CORS
import os
import threading
import time
import uuid
from pathlib import Path
from datetime import datetime, timedelta
from generate_slides import (
    process_report_parallel,
    REPORTS_DIR,
    OUTPUT_DIR,
    MODEL1_SYSTEM_PROMPT,
    MODEL2_SYSTEM_PROMPT
)

app = Flask(__name__, static_folder='static')
CORS(app)

# In-memory storage for generation jobs
generation_jobs = {}
job_cleanup_hours = 1  # Clean up completed jobs after 1 hour


def cleanup_old_jobs():
    """Remove completed jobs older than job_cleanup_hours"""
    cutoff_time = datetime.now() - timedelta(hours=job_cleanup_hours)
    jobs_to_remove = [
        job_id for job_id, job in generation_jobs.items()
        if job['status'] in ['completed', 'failed'] and job['updated_at'] < cutoff_time
    ]
    for job_id in jobs_to_remove:
        del generation_jobs[job_id]


def generate_slides_task(job_id, report_path, report_name):
    """Background task to generate slides"""
    try:
        def progress_callback(current, total, slide_num, report_name):
            """Update job progress"""
            generation_jobs[job_id].update({
                'current': current,
                'total': total,
                'last_slide': slide_num,
                'updated_at': datetime.now()
            })

        # Call parallel processing function
        xml_output, html_outputs, output_path = process_report_parallel(
            report_path,
            max_workers=2,
            progress_callback=progress_callback
        )

        # Update job status
        generation_jobs[job_id].update({
            'status': 'completed',
            'current': len(html_outputs),
            'total': len(html_outputs),
            'output_path': str(output_path),
            'updated_at': datetime.now(),
            'completed_at': datetime.now()
        })

    except Exception as e:
        generation_jobs[job_id].update({
            'status': 'failed',
            'error': str(e),
            'updated_at': datetime.now()
        })


@app.route('/')
def index():
    """Serve the main web interface"""
    return send_from_directory('static', 'index.html')


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'active_jobs': len([j for j in generation_jobs.values() if j['status'] == 'in_progress']),
        'total_jobs': len(generation_jobs)
    })


@app.route('/api/reports', methods=['GET'])
def list_reports():
    """List all available reports with their generation status"""
    try:
        reports = []
        for report_file in sorted(REPORTS_DIR.glob('*.md')):
            report_name = report_file.stem
            output_path = OUTPUT_DIR / report_name

            # Check if slides exist
            slides_generated = output_path.exists() and (output_path / 'slides.xml').exists()
            slide_count = len(list(output_path.glob('slide_*.html'))) if slides_generated else 0

            reports.append({
                'name': report_name,
                'file': report_file.name,
                'generated': slides_generated,
                'slide_count': slide_count,
                'output_path': str(output_path) if slides_generated else None
            })

        return jsonify({'reports': reports})

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate/<report_name>', methods=['POST'])
def generate_slides(report_name):
    """Generate slides for a report (async with progress tracking)"""
    try:
        # Add .md extension if not provided
        if not report_name.endswith('.md'):
            report_file = report_name + '.md'
        else:
            report_file = report_name
            report_name = report_name[:-3]

        report_path = REPORTS_DIR / report_file

        if not report_path.exists():
            return jsonify({'error': f'Report not found: {report_file}'}), 404

        # Create job ID
        job_id = str(uuid.uuid4())

        # Initialize job status
        generation_jobs[job_id] = {
            'job_id': job_id,
            'report_name': report_name,
            'status': 'in_progress',
            'current': 0,
            'total': 0,
            'last_slide': 0,
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        }

        # Start background thread
        thread = threading.Thread(
            target=generate_slides_task,
            args=(job_id, report_path, report_name)
        )
        thread.daemon = True
        thread.start()

        # Clean up old jobs
        cleanup_old_jobs()

        return jsonify({
            'job_id': job_id,
            'report_name': report_name,
            'status': 'started'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/progress/<job_id>', methods=['GET'])
def get_progress(job_id):
    """Get generation progress for a job"""
    if job_id not in generation_jobs:
        return jsonify({'error': 'Job not found'}), 404

    job = generation_jobs[job_id]

    return jsonify({
        'job_id': job_id,
        'report_name': job['report_name'],
        'status': job['status'],
        'current': job['current'],
        'total': job['total'],
        'last_slide': job.get('last_slide', 0),
        'error': job.get('error'),
        'output_path': job.get('output_path')
    })


@app.route('/api/slides/<report_name>', methods=['GET'])
def list_slides(report_name):
    """List all generated slides for a report"""
    try:
        output_path = OUTPUT_DIR / report_name

        if not output_path.exists():
            return jsonify({'error': 'No slides generated for this report'}), 404

        # Get all slide files
        slide_files = sorted(output_path.glob('slide_*.html'),
                           key=lambda x: int(x.stem.split('_')[1]))

        slides = []
        for idx, slide_file in enumerate(slide_files, 1):
            slides.append({
                'number': idx,
                'filename': slide_file.name,
                'path': f'/api/slide/{report_name}/{idx}',
                'size': slide_file.stat().st_size
            })

        # Check for XML
        xml_path = output_path / 'slides.xml'
        has_xml = xml_path.exists()

        return jsonify({
            'report_name': report_name,
            'total_slides': len(slides),
            'slides': slides,
            'has_xml': has_xml,
            'xml_path': f'/api/xml/{report_name}' if has_xml else None
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/slide/<report_name>/<int:slide_num>', methods=['GET'])
def get_slide(report_name, slide_num):
    """Get HTML content for a specific slide"""
    try:
        slide_file = OUTPUT_DIR / report_name / f'slide_{slide_num}.html'

        if not slide_file.exists():
            return jsonify({'error': f'Slide {slide_num} not found'}), 404

        return send_file(slide_file, mimetype='text/html')

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/xml/<report_name>', methods=['GET'])
def get_xml(report_name):
    """Get XML structure for a report"""
    try:
        xml_file = OUTPUT_DIR / report_name / 'slides.xml'

        if not xml_file.exists():
            return jsonify({'error': 'XML not found'}), 404

        return send_file(xml_file, mimetype='application/xml')

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/jobs', methods=['GET'])
def list_jobs():
    """List all generation jobs"""
    cleanup_old_jobs()

    jobs = [{
        'job_id': job['job_id'],
        'report_name': job['report_name'],
        'status': job['status'],
        'current': job['current'],
        'total': job['total'],
        'created_at': job['created_at'].isoformat(),
        'updated_at': job['updated_at'].isoformat()
    } for job in generation_jobs.values()]

    return jsonify({'jobs': jobs})


if __name__ == '__main__':
    print("="*60)
    print("Slide Generation API Server")
    print("="*60)
    print(f"Server running on: http://localhost:5002")
    print(f"API Documentation:")
    print(f"  GET  /api/health              - Health check")
    print(f"  GET  /api/reports             - List all reports")
    print(f"  POST /api/generate/<name>     - Generate slides")
    print(f"  GET  /api/progress/<job_id>   - Get job progress")
    print(f"  GET  /api/slides/<name>       - List slides for report")
    print(f"  GET  /api/slide/<name>/<num>  - Get specific slide HTML")
    print(f"  GET  /api/xml/<name>          - Get report XML")
    print(f"  GET  /api/jobs                - List all jobs")
    print("="*60)

    app.run(debug=True, port=5002, threaded=True)
