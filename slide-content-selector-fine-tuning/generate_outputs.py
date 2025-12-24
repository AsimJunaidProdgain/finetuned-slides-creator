"""
Generate 10 XML slide outputs for each report using Claude API
This script will create fine-tuning training data for the slide generation model
"""

import os
import anthropic
import time
from pathlib import Path

# Try to load from .env file if available
try:
    from dotenv import load_dotenv
    # Look for .env in current directory and parent directory (root)
    env_path = Path('.env')
    if not env_path.exists():
        env_path = Path('..') / '.env'
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✓ Loaded environment from {env_path.absolute()}")
except ImportError:
    # python-dotenv not installed, will use system environment variables
    pass

# Configuration
REPORTS_DIR = Path("reports_10")
OUTPUTS_DIR = Path("outputs")
SYSTEM_PROMPT_FILE = Path("PPT_XML_Schema_Guide.md")
API_KEY = os.environ.get("ANTHROPIC_API_KEY")

# Model configuration
MODEL = "claude-opus-4-5-20251101"
MAX_TOKENS = 20000
TEMPERATURE = 1.0  # Higher temperature for variation

def load_system_prompt():
    """Load the system prompt from the schema guide"""
    with open(SYSTEM_PROMPT_FILE, 'r', encoding='utf-8') as f:
        return f.read()

def load_report(report_path):
    """Load a report markdown file"""
    with open(report_path, 'r', encoding='utf-8') as f:
        return f.read()

def generate_output(client, system_prompt, report_content, variation_num):
    """Generate a single XML output using Claude API"""
    
    # Add variation guidance to encourage different templates
    user_prompt = f"""Convert the following research report into a presentation in XML format following the schema.

VARIATION #{variation_num}/10: Use diverse template variations for each slide type. Vary:
- Layout styles (centered, split, grid, etc.)
- Design elements (colors, emphasis)
- Content organization
- Chart types and visualizations

Make this output unique while maintaining quality and following all schema rules.

REPORT:
{report_content}

OUTPUT (XML only, no explanations):"""

    try:
        message = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )
        
        # Extract text content from the response
        response_text = message.content[0].text if message.content else ""
        return response_text
    
    except Exception as e:
        print(f"Error generating output: {e}")
        return None

def save_output(output_content, report_num, variation_num):
    """Save the generated XML output to file"""
    report_dir = OUTPUTS_DIR / f"report{report_num}"
    report_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = report_dir / f"report_{report_num}_output_{variation_num:02d}.xml"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(output_content)
    
    print(f"✓ Saved: {output_file}")

def process_report(client, system_prompt, report_path, report_num, num_variations=10):
    """Process a single report and generate all variations"""
    print(f"\n{'='*70}")
    print(f"Processing Report {report_num}: {report_path.name}")
    print(f"{'='*70}")
    
    # Load report
    report_content = load_report(report_path)
    print(f"Report loaded: {len(report_content)} characters")
    
    # Generate variations
    for i in range(1, num_variations + 1):
        print(f"\nGenerating variation {i}/{num_variations}...")
        
        output = generate_output(client, system_prompt, report_content, i)
        
        if output:
            save_output(output, report_num, i)
            print(f"✓ Variation {i} completed successfully")
        else:
            print(f"✗ Variation {i} failed")
        
        # Rate limiting: pause between requests
        if i < num_variations:
            time.sleep(2)  # 2 second pause between API calls

def main():
    """Main execution function"""
    print("="*70)
    print("XML Slide Output Generator")
    print("="*70)
    
    # Validate environment
    if not API_KEY:
        print("ERROR: ANTHROPIC_API_KEY not found in environment variables")
        print("Please set it using: export ANTHROPIC_API_KEY=your_key_here")
        return
    
    # Initialize Claude client
    client = anthropic.Anthropic(api_key=API_KEY)
    print(f"✓ Claude client initialized")
    
    # Load system prompt
    if not SYSTEM_PROMPT_FILE.exists():
        print(f"ERROR: System prompt file not found: {SYSTEM_PROMPT_FILE}")
        return
    
    system_prompt = load_system_prompt()
    print(f"✓ System prompt loaded: {len(system_prompt)} characters")
    
    # Create outputs directory
    OUTPUTS_DIR.mkdir(exist_ok=True)
    print(f"✓ Output directory ready: {OUTPUTS_DIR}")
    
    # Get all report files
    if not REPORTS_DIR.exists():
        print(f"ERROR: Reports directory not found: {REPORTS_DIR}")
        return
    
    report_files = sorted(REPORTS_DIR.glob("report*.md"))
    print(f"✓ Found {len(report_files)} report files")
    
    if not report_files:
        print("ERROR: No report files found!")
        return
    
    # Process each report
    total_reports = len(report_files)
    for idx, report_path in enumerate(report_files, 1):
        # Extract report number from filename (e.g., report1.md -> 1)
        report_num = int(report_path.stem.replace('report', ''))
        
        print(f"\n\n{'#'*70}")
        print(f"REPORT {idx}/{total_reports}")
        print(f"{'#'*70}")
        
        try:
            process_report(client, system_prompt, report_path, report_num)
            print(f"\n✓ Report {report_num} completed successfully!")
        except Exception as e:
            print(f"\n✗ Report {report_num} failed with error: {e}")
            continue
    
    # Summary
    print("\n\n" + "="*70)
    print("GENERATION COMPLETE")
    print("="*70)
    print(f"Total reports processed: {total_reports}")
    print(f"Expected outputs: {total_reports * 10}")
    
    # Count actual outputs
    total_outputs = sum(1 for _ in OUTPUTS_DIR.glob("**/*.xml"))
    print(f"Actual outputs generated: {total_outputs}")
    
    if total_outputs == total_reports * 10:
        print("\n✓ All outputs generated successfully!")
    else:
        print(f"\n⚠ Some outputs may be missing ({total_reports * 10 - total_outputs} missing)")
    
    print(f"\nOutputs saved to: {OUTPUTS_DIR.absolute()}")

if __name__ == "__main__":
    main()

