"""
Check progress of XML output generation
Shows which reports/variations have been completed and which are missing
"""

from pathlib import Path
import sys

OUTPUTS_DIR = Path("outputs")
NUM_REPORTS = 10
NUM_VARIATIONS = 10

def check_progress():
    """Check which outputs have been generated"""
    print("="*70)
    print("Output Generation Progress Check")
    print("="*70)
    
    if not OUTPUTS_DIR.exists():
        print(f"Output directory not found: {OUTPUTS_DIR}")
        return
    
    total_expected = NUM_REPORTS * NUM_VARIATIONS
    total_found = 0
    missing_outputs = []
    
    for report_num in range(1, NUM_REPORTS + 1):
        report_dir = OUTPUTS_DIR / f"report{report_num}"
        
        print(f"\nReport {report_num}:")
        print("-" * 50)
        
        if not report_dir.exists():
            print(f"  ✗ Directory not found: {report_dir}")
            missing_outputs.extend([(report_num, i) for i in range(1, NUM_VARIATIONS + 1)])
            continue
        
        found_variations = []
        missing_variations = []
        
        for var_num in range(1, NUM_VARIATIONS + 1):
            output_file = report_dir / f"report_{report_num}_output_{var_num:02d}.xml"
            
            if output_file.exists():
                found_variations.append(var_num)
                total_found += 1
            else:
                missing_variations.append(var_num)
                missing_outputs.append((report_num, var_num))
        
        print(f"  ✓ Found: {len(found_variations)}/{NUM_VARIATIONS} variations")
        
        if missing_variations:
            print(f"  ✗ Missing: {missing_variations}")
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print(f"Total expected: {total_expected}")
    print(f"Total found: {total_found}")
    print(f"Total missing: {len(missing_outputs)}")
    print(f"Completion: {total_found/total_expected*100:.1f}%")
    
    if missing_outputs:
        print(f"\n⚠ Missing {len(missing_outputs)} outputs:")
        for report_num, var_num in missing_outputs[:20]:  # Show first 20
            print(f"  - Report {report_num}, Variation {var_num}")
        if len(missing_outputs) > 20:
            print(f"  ... and {len(missing_outputs) - 20} more")
    else:
        print("\n✓ All outputs generated successfully!")
    
    return missing_outputs

def generate_resume_command(missing_outputs):
    """Generate a command to resume generation for missing outputs"""
    if not missing_outputs:
        return None
    
    print("\n" + "="*70)
    print("To resume generation for missing outputs, you can:")
    print("="*70)
    print("1. Run the full script again (it will overwrite existing files)")
    print("   python generate_outputs.py")
    print("\n2. Or manually generate specific reports using the API")
    
    # Group by report
    by_report = {}
    for report_num, var_num in missing_outputs:
        if report_num not in by_report:
            by_report[report_num] = []
        by_report[report_num].append(var_num)
    
    print(f"\nMissing outputs by report:")
    for report_num in sorted(by_report.keys()):
        variations = by_report[report_num]
        print(f"  Report {report_num}: {len(variations)} variations missing")

if __name__ == "__main__":
    missing = check_progress()
    if missing:
        generate_resume_command(missing)

