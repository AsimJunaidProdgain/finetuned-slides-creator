#!/usr/bin/env python3
"""
Two-Stage Fine-Tuned Model Pipeline for Slide Generation
Stage 1: Report MD -> XML Slides (slide-content-director)
Stage 2: XML -> HTML Slides (slide-xml-to-html)
"""

import os
import sys
import json
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed

# Load environment variables
load_dotenv()

# Model IDs
MODEL_1_ID = "ft:gpt-4.1-2025-04-14:prodgain:slide-content-director:Cpqx8P4G"
MODEL_2_ID = "ft:gpt-4.1-2025-04-14:prodgain:slide-xml-to-html:CqDrRflM"

# Paths
SCRIPT_DIR = Path(__file__).parent
REPORTS_DIR = SCRIPT_DIR / "reports_10"
MODEL1_SYSTEM_PROMPT = SCRIPT_DIR / "model1_system_prompt.md"
MODEL2_SYSTEM_PROMPT = SCRIPT_DIR / "model2_system_prompt.md"
OUTPUT_DIR = SCRIPT_DIR / "generated_slides"


def read_file(file_path):
    """Read file content"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def call_model_1(client, system_prompt, user_prompt):
    """
    Call the first fine-tuned model (Report MD -> XML Slides)

    Args:
        client: OpenAI client
        system_prompt: System prompt content
        user_prompt: Report markdown content

    Returns:
        XML output from the model
    """
    print("📊 Stage 1: Generating XML slides from report...")

    response = client.chat.completions.create(
        model=MODEL_1_ID,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.7,
        max_tokens=16000
    )

    xml_output = response.choices[0].message.content
    print(f"✅ Stage 1 complete. Generated {len(xml_output)} characters of XML")

    return xml_output


def call_model_2(client, system_prompt, xml_input):
    """
    Call the second fine-tuned model (XML -> HTML Slide)

    Args:
        client: OpenAI client
        system_prompt: System prompt content
        xml_input: XML slide content

    Returns:
        HTML output from the model
    """
    print("🎨 Stage 2: Converting XML to HTML slide...")

    response = client.chat.completions.create(
        model=MODEL_2_ID,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": xml_input}
        ],
        temperature=0.3,
        max_tokens=8000
    )

    html_output = response.choices[0].message.content
    print(f"✅ Stage 2 complete. Generated {len(html_output)} characters of HTML")

    return html_output


def extract_slides_from_xml(xml_content):
    """
    Extract individual slide XML blocks from the full XML output.
    Assumes each slide is wrapped in <slide>...</slide> tags.

    Args:
        xml_content: Full XML content with multiple slides

    Returns:
        List of individual slide XML strings (including metadata)
    """
    import re

    # Strip markdown code fences if present
    xml_content = re.sub(r'^```xml\s*\n', '', xml_content)
    xml_content = re.sub(r'\n```\s*$', '', xml_content)
    xml_content = xml_content.strip()

    # Extract metadata (everything before first <slide>)
    metadata_match = re.search(r'<metadata>.*?</metadata>', xml_content, re.DOTALL)
    metadata = metadata_match.group(0) if metadata_match else ""

    # Extract all individual slides (with attributes like number, type, template)
    slide_pattern = r'<slide[^>]*>.*?</slide>'
    slides = re.findall(slide_pattern, xml_content, re.DOTALL)

    # Combine metadata with each slide
    individual_slides = []
    for slide in slides:
        full_slide_xml = f"{metadata}\n{slide}"
        individual_slides.append(full_slide_xml)

    return individual_slides


def process_report(report_path, output_subdir=None):
    """
    Process a single report through both models

    Args:
        report_path: Path to the report markdown file
        output_subdir: Optional subdirectory name for outputs

    Returns:
        Tuple of (xml_output, html_outputs_list)
    """
    report_path = Path(report_path)

    if not report_path.exists():
        raise FileNotFoundError(f"Report not found: {report_path}")

    # Initialize OpenAI client
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables")

    client = OpenAI(api_key=api_key)

    # Read prompts and report
    print(f"\n{'='*60}")
    print(f"Processing: {report_path.name}")
    print(f"{'='*60}\n")

    model1_system = read_file(MODEL1_SYSTEM_PROMPT)
    model2_system = read_file(MODEL2_SYSTEM_PROMPT)
    report_content = read_file(report_path)

    print(f"📖 Read report: {len(report_content)} characters")

    # Stage 1: Report -> XML
    xml_output = call_model_1(client, model1_system, report_content)

    # Extract individual slides from XML
    print("\n🔍 Extracting individual slides from XML...")
    individual_slides = extract_slides_from_xml(xml_output)
    print(f"✅ Found {len(individual_slides)} slides in XML")

    # Create output directory
    report_name = report_path.stem
    if output_subdir:
        output_path = OUTPUT_DIR / output_subdir / report_name
    else:
        output_path = OUTPUT_DIR / report_name

    output_path.mkdir(parents=True, exist_ok=True)

    # Save full XML output
    xml_file = output_path / "slides.xml"
    with open(xml_file, 'w', encoding='utf-8') as f:
        f.write(xml_output)
    print(f"💾 Saved XML to: {xml_file}")

    # Stage 2: Convert each slide XML -> HTML
    html_outputs = []
    for idx, slide_xml in enumerate(individual_slides, 1):
        print(f"\n--- Processing slide {idx}/{len(individual_slides)} ---")
        html_output = call_model_2(client, model2_system, slide_xml)
        html_outputs.append(html_output)

        # Save individual HTML slide
        html_file = output_path / f"slide_{idx}.html"
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_output)
        print(f"💾 Saved HTML to: {html_file}")

    print(f"\n{'='*60}")
    print(f"✅ Complete! Generated {len(html_outputs)} HTML slides")
    print(f"📁 Output directory: {output_path}")
    print(f"{'='*60}\n")

    return xml_output, html_outputs


def process_report_parallel(report_path, output_subdir=None, max_workers=2, progress_callback=None):
    """
    Process a single report through both models with parallel HTML generation

    Args:
        report_path: Path to the report markdown file
        output_subdir: Optional subdirectory name for outputs
        max_workers: Number of slides to process simultaneously (default: 2)
        progress_callback: Optional callback function(current, total, slide_num, report_name)

    Returns:
        Tuple of (xml_output, html_outputs_list, output_path)
    """
    report_path = Path(report_path)

    if not report_path.exists():
        raise FileNotFoundError(f"Report not found: {report_path}")

    # Initialize OpenAI client
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables")

    client = OpenAI(api_key=api_key)

    # Read prompts and report
    print(f"\n{'='*60}")
    print(f"Processing: {report_path.name}")
    print(f"{'='*60}\n")

    model1_system = read_file(MODEL1_SYSTEM_PROMPT)
    model2_system = read_file(MODEL2_SYSTEM_PROMPT)
    report_content = read_file(report_path)

    print(f"📖 Read report: {len(report_content)} characters")

    # Stage 1: Report -> XML (Sequential)
    xml_output = call_model_1(client, model1_system, report_content)

    # Extract individual slides from XML
    print("\n🔍 Extracting individual slides from XML...")
    individual_slides = extract_slides_from_xml(xml_output)
    print(f"✅ Found {len(individual_slides)} slides in XML")

    # Create output directory
    report_name = report_path.stem
    if output_subdir:
        output_path = OUTPUT_DIR / output_subdir / report_name
    else:
        output_path = OUTPUT_DIR / report_name

    output_path.mkdir(parents=True, exist_ok=True)

    # Save full XML output
    xml_file = output_path / "slides.xml"
    with open(xml_file, 'w', encoding='utf-8') as f:
        f.write(xml_output)
    print(f"💾 Saved XML to: {xml_file}")

    # Stage 2: Convert each slide XML -> HTML (Parallel)
    print(f"\n🚀 Processing {len(individual_slides)} slides in parallel (max {max_workers} workers)...")

    html_outputs = [None] * len(individual_slides)  # Pre-allocate list
    completed_count = 0

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all slide generation tasks
        future_to_slide = {
            executor.submit(call_model_2, client, model2_system, slide_xml): (idx, slide_xml)
            for idx, slide_xml in enumerate(individual_slides, 1)
        }

        # Process completed tasks
        for future in as_completed(future_to_slide):
            slide_idx, slide_xml = future_to_slide[future]

            try:
                html_output = future.result()
                html_outputs[slide_idx - 1] = html_output
                completed_count += 1

                # Save individual HTML slide
                html_file = output_path / f"slide_{slide_idx}.html"
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(html_output)

                print(f"✅ Saved slide {slide_idx}/{len(individual_slides)} to: {html_file}")

                # Call progress callback if provided
                if progress_callback:
                    progress_callback(completed_count, len(individual_slides), slide_idx, report_name)

            except Exception as e:
                print(f"❌ Error processing slide {slide_idx}: {e}")
                html_outputs[slide_idx - 1] = None

    print(f"\n{'='*60}")
    print(f"✅ Complete! Generated {completed_count}/{len(individual_slides)} HTML slides")
    print(f"📁 Output directory: {output_path}")
    print(f"{'='*60}\n")

    return xml_output, html_outputs, output_path


def main():
    """Main execution"""
    if len(sys.argv) < 2:
        print("Usage: python generate_slides.py <report_name>")
        print("Example: python generate_slides.py report1")
        print("\nAvailable reports:")
        for report in sorted(REPORTS_DIR.glob("*.md")):
            print(f"  - {report.stem}")
        sys.exit(1)

    report_name = sys.argv[1]

    # Add .md extension if not provided
    if not report_name.endswith('.md'):
        report_name += '.md'

    report_path = REPORTS_DIR / report_name

    try:
        xml_output, html_outputs, output_path = process_report_parallel(report_path)
        print("\n🎉 Pipeline completed successfully!")

    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
