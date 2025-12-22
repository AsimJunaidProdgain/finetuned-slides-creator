#!/usr/bin/env python3
"""
Extract individual slides from XML presentation files.

This script reads XML files from Variations_v2 and extracts each <slide> element
as a separate item, ready for processing or fine-tuning dataset creation.

Output structure per slide:
{
    "source_file": "Variations_v2/report1/variation_01.xml",
    "slide_number": 1,
    "slide_type": "title",
    "total_slides": 10,
    "slide_xml": "<slide number=\"1\" type=\"title\">...</slide>"
}
"""

import os
import re
import json
from pathlib import Path


def extract_slides_from_xml(xml_content: str, source_file: str) -> list[dict]:
    """
    Extract individual slide elements from an XML presentation.
    
    Args:
        xml_content: Full XML content of the presentation
        source_file: Path to the source file (for reference)
    
    Returns:
        List of dictionaries, one per slide
    """
    slides = []
    
    # Extract total slides from metadata
    total_match = re.search(r'<total_slides>(\d+)</total_slides>', xml_content)
    total_slides = int(total_match.group(1)) if total_match else 0
    
    # Find all slide elements
    # Pattern matches: <slide number="X" type="TYPE">...content...</slide>
    slide_pattern = re.compile(
        r'<slide\s+number="(\d+)"\s+type="([^"]+)">(.*?)</slide>',
        re.DOTALL
    )
    
    for match in slide_pattern.finditer(xml_content):
        slide_number = int(match.group(1))
        slide_type = match.group(2)
        slide_content = match.group(3).strip()
        
        # Reconstruct the full slide XML element
        slide_xml = f'<slide number="{slide_number}" type="{slide_type}">\n{slide_content}\n</slide>'
        
        slides.append({
            "source_file": source_file,
            "slide_number": slide_number,
            "slide_type": slide_type,
            "total_slides": total_slides,
            "slide_xml": slide_xml,
            "slide_content_markdown": slide_content
        })
    
    return slides


def process_variations_folder(variations_dir: str) -> list[dict]:
    """
    Process all XML files in the Variations_v2 folder structure.
    
    Args:
        variations_dir: Path to the Variations_v2 directory
    
    Returns:
        List of all extracted slides
    """
    all_slides = []
    variations_path = Path(variations_dir)
    
    if not variations_path.exists():
        print(f"Error: {variations_dir} does not exist")
        return []
    
    # Iterate through report folders
    for report_dir in sorted(variations_path.iterdir()):
        if not report_dir.is_dir():
            continue
        
        print(f"Processing {report_dir.name}...")
        
        # Iterate through variation XML files
        for xml_file in sorted(report_dir.glob("variation_*.xml")):
            try:
                with open(xml_file, 'r', encoding='utf-8') as f:
                    xml_content = f.read()
                
                relative_path = str(xml_file.relative_to(variations_path.parent))
                slides = extract_slides_from_xml(xml_content, relative_path)
                all_slides.extend(slides)
                
                print(f"  - {xml_file.name}: {len(slides)} slides extracted")
                
            except Exception as e:
                print(f"  - Error processing {xml_file.name}: {e}")
    
    return all_slides


def save_slides_jsonl(slides: list[dict], output_file: str):
    """Save extracted slides to a JSONL file."""
    with open(output_file, 'w', encoding='utf-8') as f:
        for slide in slides:
            f.write(json.dumps(slide, ensure_ascii=False) + '\n')
    print(f"\nSaved {len(slides)} slides to {output_file}")


def save_slides_by_type(slides: list[dict], output_dir: str):
    """Save slides grouped by type for easier review."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Group by slide type
    by_type = {}
    for slide in slides:
        slide_type = slide['slide_type']
        if slide_type not in by_type:
            by_type[slide_type] = []
        by_type[slide_type].append(slide)
    
    # Save each type to separate file
    for slide_type, type_slides in by_type.items():
        output_file = output_path / f"{slide_type}_slides.jsonl"
        with open(output_file, 'w', encoding='utf-8') as f:
            for slide in type_slides:
                f.write(json.dumps(slide, ensure_ascii=False) + '\n')
        print(f"  - {slide_type}: {len(type_slides)} slides → {output_file.name}")


def print_statistics(slides: list[dict]):
    """Print statistics about extracted slides."""
    print("\n" + "="*60)
    print("EXTRACTION STATISTICS")
    print("="*60)
    
    print(f"\nTotal slides extracted: {len(slides)}")
    
    # Count by type
    type_counts = {}
    for slide in slides:
        t = slide['slide_type']
        type_counts[t] = type_counts.get(t, 0) + 1
    
    print("\nSlides by type:")
    for slide_type, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"  {slide_type:25} : {count:4} slides")
    
    # Count by source
    source_counts = {}
    for slide in slides:
        # Extract report name from source_file
        parts = slide['source_file'].split('/')
        if len(parts) >= 2:
            report = parts[-2]  # e.g., "report1"
            source_counts[report] = source_counts.get(report, 0) + 1
    
    print("\nSlides by report:")
    for report, count in sorted(source_counts.items()):
        print(f"  {report:15} : {count:4} slides")


def main():
    # Configuration
    script_dir = Path(__file__).parent
    
    # Try to find Variations_v2 in slide-content-selector-fine-tuning
    variations_dir = script_dir.parent / "slide-content-selector-fine-tuning" / "Variations_v2"
    
    if not variations_dir.exists():
        # Fallback to looking in the parent's Variations_v2
        variations_dir = script_dir.parent / "Variations_v2"
    
    if not variations_dir.exists():
        print(f"Error: Could not find Variations_v2 folder")
        print(f"Looked in: {variations_dir}")
        return
    
    print(f"Source: {variations_dir}")
    print("="*60 + "\n")
    
    # Extract all slides
    slides = process_variations_folder(str(variations_dir))
    
    if not slides:
        print("No slides extracted!")
        return
    
    # Print statistics
    print_statistics(slides)
    
    # Create output directory
    output_dir = script_dir / "extracted_slides"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Save all slides to single JSONL
    save_slides_jsonl(slides, str(output_dir / "all_slides.jsonl"))
    
    # Save slides grouped by type
    print("\nSaving slides by type...")
    save_slides_by_type(slides, str(output_dir / "by_type"))
    
    print("\n" + "="*60)
    print("DONE!")
    print("="*60)
    print(f"\nOutput files created in: {output_dir}")
    print("\nNext steps:")
    print("1. Review extracted slides in extracted_slides/by_type/")
    print("2. Generate HTML for each slide type")
    print("3. Create training pairs (slide_xml → html)")
    print("4. Run generate_finetuning_data.py to create JSONL")


if __name__ == "__main__":
    main()

