#!/usr/bin/env python3
"""
Batch processing script to generate slides for all reports
"""

import os
from pathlib import Path
from generate_slides import process_report, REPORTS_DIR

def main():
    """Process all reports in the reports_10 directory"""

    # Get all markdown files in reports directory
    report_files = sorted(REPORTS_DIR.glob("*.md"))

    if not report_files:
        print("❌ No report files found in reports_10/")
        return

    print(f"Found {len(report_files)} reports to process\n")

    successful = 0
    failed = 0

    for idx, report_path in enumerate(report_files, 1):
        print(f"\n{'#'*60}")
        print(f"Processing report {idx}/{len(report_files)}")
        print(f"{'#'*60}")

        try:
            xml_output, html_outputs = process_report(report_path)
            successful += 1
            print(f"✅ Successfully processed {report_path.name}")

        except Exception as e:
            failed += 1
            print(f"❌ Failed to process {report_path.name}: {e}")
            import traceback
            traceback.print_exc()
            continue

    # Summary
    print(f"\n\n{'='*60}")
    print("BATCH PROCESSING COMPLETE")
    print(f"{'='*60}")
    print(f"✅ Successful: {successful}/{len(report_files)}")
    print(f"❌ Failed: {failed}/{len(report_files)}")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
