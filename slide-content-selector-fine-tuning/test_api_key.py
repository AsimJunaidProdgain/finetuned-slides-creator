#!/usr/bin/env python3
"""
Test script to verify API key loading from .env file
"""

import os
from pathlib import Path

print("="*70)
print("API Key Configuration Test")
print("="*70)

# Try loading from .env
try:
    from dotenv import load_dotenv
    print("\n✓ python-dotenv is installed")
    
    # Check current directory
    env_path = Path('.env')
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✓ Found .env in current directory: {env_path.absolute()}")
    else:
        print(f"✗ No .env in current directory: {env_path.absolute()}")
    
    # Check parent directory
    parent_env = Path('..') / '.env'
    if parent_env.exists():
        load_dotenv(parent_env)
        print(f"✓ Found .env in parent directory: {parent_env.absolute()}")
    else:
        print(f"✗ No .env in parent directory: {parent_env.absolute()}")
        
except ImportError:
    print("\n⚠ python-dotenv is NOT installed")
    print("  Install with: pip install python-dotenv")
    print("  (Optional - can use environment variables instead)")

# Check if API key is accessible
print("\n" + "="*70)
print("API Key Status")
print("="*70)

api_key = os.environ.get("ANTHROPIC_API_KEY")

if api_key:
    # Mask the key for security
    masked = api_key[:8] + "..." + api_key[-4:] if len(api_key) > 12 else "***"
    print(f"✓ ANTHROPIC_API_KEY is set: {masked}")
    print(f"  Length: {len(api_key)} characters")
else:
    print("✗ ANTHROPIC_API_KEY is NOT set")
    print("\nTo fix:")
    print("  Option 1: Create .env file")
    print("    echo 'ANTHROPIC_API_KEY=your_key_here' > .env")
    print("  Option 2: Export environment variable")
    print("    export ANTHROPIC_API_KEY='your_key_here'")

print("\n" + "="*70)
if api_key:
    print("✓ Ready to generate outputs!")
else:
    print("⚠ Set API key before running generation")
print("="*70)

