#!/usr/bin/env python3
"""
Test your fine-tuned model with different reports
"""

import os
import json
from pathlib import Path

# System prompt used during training
SYSTEM_PROMPT = """You are an expert presentation designer that converts markdown research reports into structured XML slide specifications.

Your task is to analyze the provided markdown report and generate a comprehensive XML presentation suitable for executive audiences.

OUTPUT REQUIREMENTS:
- Output ONLY valid XML, nothing else
- Wrap all output in a <presentation> root element
- Include <metadata> section with title, report_type, total_slides, color_scheme, and audience
- Include ordered <slide> elements with number, type, and template attributes
- Each slide must contain <design>, <content>, and optionally <footer> and <notes> sections

SLIDE CONSTRAINTS:
- Generate 10-15 slides total
- Each slide should convey ONE key message
- Extract only key insights, metrics, and strategic findings
- Do not copy full paragraphs - distill to essential points

REQUIRED SLIDE STRUCTURE:
1. First slide: type="title"
2. Second slide: type="executive_summary"
3. Middle slides: Mix of data_visualization, comparison, key_insight, takeaways, timeline, process_flow, table_data, text_visual, section_divider
4. Last slide: type="closing"

AVAILABLE SLIDE TYPES:
- title: Cover slide with report title
- executive_summary: Key findings with 1-2 big numbers
- section_divider: Section breaks between major topics
- text_visual: Text with supporting visual (50/50 split)
- data_visualization: Chart/graph as hero element
- comparison: Side-by-side comparison (2-4 items)
- table_data: Structured data table
- timeline: Chronological events or phases
- process_flow: Sequential steps or workflow
- key_insight: Highlight box with critical finding
- takeaways: Bulleted key points (3-5 items)
- recommendations: Action items with priority
- closing: Thank you / Q&A

CONTENT EXTRACTION RULES:
✅ Include: Key metrics, main trends, critical comparisons, strategic implications, actionable recommendations
❌ Exclude: Detailed methodology, lengthy citations, technical jargon, repetitive information

OUTPUT FORMAT:
Output ONLY the XML presentation. Do not include any explanation, markdown formatting, or text outside the XML tags."""


def test_with_openai_api(report_path: str, output_dir: str = "test_outputs"):
    """
    Test the fine-tuned model using OpenAI API
    
    Args:
        report_path: Path to the markdown report file
        output_dir: Directory to save the output XML
    """
    try:
        import openai
    except ImportError:
        print("❌ Error: openai package not installed")
        print("Install with: pip install openai")
        return
    
    # Read the report
    report_path = Path(report_path)
    if not report_path.exists():
        print(f"❌ Error: Report file not found: {report_path}")
        return
    
    print(f"📖 Reading report: {report_path.name}")
    with open(report_path, 'r', encoding='utf-8') as f:
        report_content = f.read()
    
    print(f"📊 Report size: {len(report_content)} characters")
    
    # Check for API key
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("❌ Error: OPENAI_API_KEY environment variable not set")
        print("Set it with: export OPENAI_API_KEY='your-key-here'")
        return
    
    # Your fine-tuned model ID (update if different)
    model_id = "ft:gpt-4.1-2025-04-14:prodgain:slide-content-selector:CoVAp9AB"
    
    print(f"🤖 Testing model: {model_id}")
    print("⏳ Generating XML presentation...")
    
    try:
        client = openai.OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=model_id,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": report_content
                }
            ],
            temperature=0.7,
            max_tokens=16000
        )
        
        output_xml = response.choices[0].message.content
        
        # Create output directory
        output_dir = Path(output_dir)
        output_dir.mkdir(exist_ok=True)
        
        # Save output
        output_file = output_dir / f"{report_path.stem}_output.xml"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(output_xml)
        
        print(f"✅ Success! Output saved to: {output_file}")
        print(f"📏 Output size: {len(output_xml)} characters")
        
        # Basic validation
        if output_xml.startswith("<?xml") or output_xml.startswith("<presentation"):
            print("✅ Output appears to be valid XML")
        else:
            print("⚠️  Warning: Output may not be valid XML")
            print(f"Starts with: {output_xml[:100]}...")
        
        # Count slides
        slide_count = output_xml.count('<slide number=')
        print(f"📊 Slides generated: {slide_count}")
        
        if 10 <= slide_count <= 15:
            print("✅ Slide count is within expected range (10-15)")
        else:
            print(f"⚠️  Warning: Slide count {slide_count} is outside expected range")
        
        return output_file
        
    except Exception as e:
        print(f"❌ Error calling API: {e}")
        return None


def print_playground_instructions(report_path: str):
    """
    Print instructions for testing in OpenAI Playground
    """
    report_path = Path(report_path)
    if not report_path.exists():
        print(f"❌ Error: Report file not found: {report_path}")
        return
    
    with open(report_path, 'r', encoding='utf-8') as f:
        report_content = f.read()
    
    print("\n" + "="*80)
    print("🎮 OPENAI PLAYGROUND TESTING INSTRUCTIONS")
    print("="*80)
    print()
    print("1. Open OpenAI Playground: https://platform.openai.com/playground/chat")
    print()
    print("2. Select your fine-tuned model:")
    print("   Model: ft:gpt-4.1-2025-04-14:prodgain:slide-content-selector:CoVAp9AB")
    print()
    print("3. In the SYSTEM MESSAGE section, paste:")
    print("-" * 80)
    print(SYSTEM_PROMPT[:200] + "...")
    print("-" * 80)
    print()
    print("4. In the USER MESSAGE section, paste the report content:")
    print(f"   Report: {report_path.name}")
    print(f"   Size: {len(report_content)} characters")
    print()
    print("5. Click 'Submit' to generate the output")
    print()
    print("6. Verify output:")
    print("   - Should be pure XML (no explanations)")
    print("   - Should have 10-15 slides")
    print("   - Should include title, executive_summary, and closing slides")
    print()
    print("="*80)
    print()


def main():
    """Main test function"""
    import sys
    
    print("="*80)
    print("🧪 FINE-TUNED MODEL TESTING TOOL")
    print("="*80)
    print()
    
    # List available reports
    reports_dir = Path("reports_10")
    if not reports_dir.exists():
        print("❌ Error: reports_10 directory not found")
        return
    
    reports = sorted(reports_dir.glob("*.md"))
    
    print("📚 Available test reports:")
    for i, report in enumerate(reports, 1):
        size_kb = report.stat().st_size / 1024
        print(f"   {i}. {report.name} ({size_kb:.1f} KB)")
    print()
    
    if len(sys.argv) > 1:
        # Report specified via command line
        report_arg = sys.argv[1]
        if report_arg.isdigit():
            idx = int(report_arg) - 1
            if 0 <= idx < len(reports):
                report_path = reports[idx]
            else:
                print(f"❌ Error: Invalid report number. Choose 1-{len(reports)}")
                return
        else:
            report_path = Path(report_arg)
    else:
        # Interactive selection
        print("Choose testing method:")
        print("  1. Test via OpenAI API (requires API key)")
        print("  2. Show Playground instructions")
        print()
        
        choice = input("Enter choice (1 or 2): ").strip()
        
        report_num = input(f"Enter report number (1-{len(reports)}): ").strip()
        if not report_num.isdigit():
            print("❌ Error: Invalid input")
            return
        
        idx = int(report_num) - 1
        if not (0 <= idx < len(reports)):
            print(f"❌ Error: Invalid report number. Choose 1-{len(reports)}")
            return
        
        report_path = reports[idx]
        
        print()
        
        if choice == "1":
            test_with_openai_api(str(report_path))
        elif choice == "2":
            print_playground_instructions(str(report_path))
        else:
            print("❌ Error: Invalid choice")
            return
    
    # Default: show playground instructions
    if len(sys.argv) > 1:
        print()
        print("For Playground testing, run without arguments.")


if __name__ == "__main__":
    main()

