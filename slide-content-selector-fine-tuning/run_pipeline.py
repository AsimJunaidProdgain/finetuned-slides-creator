#!/usr/bin/env python3
"""
Master script to run the complete output generation pipeline
"""

import subprocess
import sys
from pathlib import Path

def run_command(command, description):
    """Run a command and report status"""
    print("\n" + "="*70)
    print(f"STEP: {description}")
    print("="*70)
    
    result = subprocess.run(command, shell=True)
    
    if result.returncode == 0:
        print(f"✓ {description} completed successfully")
        return True
    else:
        print(f"✗ {description} failed with exit code {result.returncode}")
        return False

def main():
    """Run the complete pipeline"""
    print("="*70)
    print("XML SLIDE OUTPUT GENERATION PIPELINE")
    print("="*70)
    print("\nThis will run the complete pipeline:")
    print("1. Generate all XML outputs (100 files)")
    print("2. Check progress")
    print("3. Validate outputs")
    print("\nEstimated time: 30-60 minutes")
    print("Estimated cost: Check Anthropic pricing for Claude Opus 4.5")
    
    print("\nProceed? (y/n): ", end='')
    response = input().strip().lower()
    
    if response != 'y':
        print("Aborted.")
        return
    
    # Step 1: Generate outputs
    success = run_command(
        "python3 generate_outputs.py",
        "Generate XML outputs"
    )
    
    if not success:
        print("\n⚠ Generation failed. Check errors above.")
        return
    
    # Step 2: Check progress
    run_command(
        "python3 check_progress.py",
        "Check generation progress"
    )
    
    # Step 3: Validate outputs
    success = run_command(
        "python3 validate_outputs.py",
        "Validate XML outputs"
    )
    
    if not success:
        print("\n⚠ Validation found errors. Review outputs.")
    
    # Final summary
    print("\n" + "="*70)
    print("PIPELINE COMPLETE")
    print("="*70)
    print("\nNext steps:")
    print("1. Review generated outputs in outputs/ directory")
    print("2. Check validation results")
    print("3. Run 'python create_jsonl.py' when ready to create training data")
    print("\nSee README_GENERATION.md for more details.")

if __name__ == "__main__":
    main()

