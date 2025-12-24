"""
Convert generated XML outputs to JSONL format for fine-tuning
Creates training pairs with report markdown as input and XML as output
"""

import json
from pathlib import Path

REPORTS_DIR = Path("reports_10")
OUTPUTS_DIR = Path("outputs")
SYSTEM_PROMPT_FILE = Path("system_prompt_condensed.md")  # Using condensed version
# Alternative: Use Path("PPT_XML_Schema_Guide.md") for full version
OUTPUT_JSONL = Path("training_data.jsonl")

def load_system_prompt():
    """Load the system prompt"""
    with open(SYSTEM_PROMPT_FILE, 'r', encoding='utf-8') as f:
        return f.read()

def load_report(report_num):
    """Load a report markdown file"""
    report_path = REPORTS_DIR / f"report{report_num}.md"
    if not report_path.exists():
        return None
    with open(report_path, 'r', encoding='utf-8') as f:
        return f.read()

def load_output(report_num, variation_num):
    """Load a generated XML output"""
    output_path = OUTPUTS_DIR / f"report{report_num}" / f"report_{report_num}_output_{variation_num:02d}.xml"
    if not output_path.exists():
        return None
    with open(output_path, 'r', encoding='utf-8') as f:
        return f.read()

def create_training_pair(system_prompt, report_content, xml_output):
    """Create a training pair in OpenAI/Anthropic format"""
    return {
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": report_content
            },
            {
                "role": "assistant",
                "content": xml_output
            }
        ]
    }

def generate_jsonl(output_path=OUTPUT_JSONL, include_system=True, system_prompt_file=None):
    """Generate JSONL file with all training pairs"""
    print("="*70)
    print("Generating JSONL Training Data")
    print("="*70)
    
    # Use provided system prompt file or default
    if system_prompt_file is None:
        system_prompt_file = SYSTEM_PROMPT_FILE
    
    print(f"System prompt file: {system_prompt_file}")
    
    system_prompt = None
    if include_system:
        with open(system_prompt_file, 'r', encoding='utf-8') as f:
            system_prompt = f.read()
        print(f"System prompt loaded: {len(system_prompt)} characters")
    else:
        print("System prompt: Excluded")
    
    training_pairs = []
    total_pairs = 0
    skipped_pairs = 0
    
    for report_num in range(1, 11):
        print(f"\nProcessing Report {report_num}...")
        
        report_content = load_report(report_num)
        if not report_content:
            print(f"  ✗ Report file not found")
            continue
        
        for var_num in range(1, 11):
            xml_output = load_output(report_num, var_num)
            
            if not xml_output:
                print(f"  ✗ Variation {var_num:02d}: Output not found")
                skipped_pairs += 1
                continue
            
            # Create training pair
            pair = create_training_pair(system_prompt, report_content, xml_output)
            training_pairs.append(pair)
            total_pairs += 1
            
            if var_num % 5 == 0:
                print(f"  ✓ Processed {var_num} variations")
    
    # Write to JSONL
    print(f"\nWriting to {output_path}...")
    with open(output_path, 'w', encoding='utf-8') as f:
        for pair in training_pairs:
            f.write(json.dumps(pair) + '\n')
    
    # Summary
    print("\n" + "="*70)
    print("JSONL GENERATION COMPLETE")
    print("="*70)
    print(f"Training pairs generated: {total_pairs}")
    print(f"Skipped (missing): {skipped_pairs}")
    print(f"Output file: {output_path.absolute()}")
    print(f"File size: {output_path.stat().st_size / 1024 / 1024:.2f} MB")
    
    return total_pairs

def split_data(input_jsonl=OUTPUT_JSONL, train_ratio=0.8):
    """Split JSONL into train/val sets (80/20)"""
    print("="*70)
    print("Splitting Data into Train/Val")
    print("="*70)
    
    # Read all pairs
    pairs = []
    with open(input_jsonl, 'r', encoding='utf-8') as f:
        for line in f:
            pairs.append(json.loads(line))
    
    total = len(pairs)
    train_size = int(total * train_ratio)
    val_size = total - train_size
    
    print(f"Total pairs: {total}")
    print(f"Train: {train_size} ({train_ratio*100:.0f}%)")
    print(f"Val: {val_size} ({(1-train_ratio)*100:.0f}%)")
    
    # Split
    train_pairs = pairs[:train_size]
    val_pairs = pairs[train_size:]
    
    # Write splits
    train_file = input_jsonl.parent / "training_data_train.jsonl"
    val_file = input_jsonl.parent / "training_data_val.jsonl"
    
    # Write training set
    with open(train_file, 'w', encoding='utf-8') as f:
        for pair in train_pairs:
            f.write(json.dumps(pair) + '\n')
    print(f"✓ Written train: {train_file} ({len(train_pairs)} pairs)")
    
    # Write validation set
    with open(val_file, 'w', encoding='utf-8') as f:
        for pair in val_pairs:
            f.write(json.dumps(pair) + '\n')
    print(f"✓ Written val: {val_file} ({len(val_pairs)} pairs)")
    
    print("\n✓ Data split complete!")
    print(f"\nTraining files:")
    print(f"  - {train_file.name} ({len(train_pairs)} pairs, 80%)")
    print(f"  - {val_file.name} ({len(val_pairs)} pairs, 20%)")

if __name__ == "__main__":
    import sys
    
    # Check for command line argument to choose system prompt
    system_prompt_file = SYSTEM_PROMPT_FILE  # Default: condensed
    
    if len(sys.argv) > 1 and sys.argv[1] == '--full':
        system_prompt_file = Path("PPT_XML_Schema_Guide.md")
        print("Using FULL system prompt (PPT_XML_Schema_Guide.md)")
    else:
        print("Using CONDENSED system prompt (system_prompt_condensed.md)")
    
    # Generate full JSONL
    count = generate_jsonl(system_prompt_file=system_prompt_file)
    
    if count > 0:
        print("\nSplit data into train/val (80/20)? (y/n): ", end='')
        response = input().strip().lower()
        if response == 'y':
            split_data()

