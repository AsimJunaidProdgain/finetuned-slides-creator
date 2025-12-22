#!/usr/bin/env python3
"""
Generate OpenAI fine-tuning JSONL files from markdown reports and XML variations.
"""

import json
import os
import random

# Configuration
REPORTS_DIR = "reports_10"
VARIATIONS_DIR = "Variations_v2"
TRAIN_OUTPUT = "train.jsonl"
VALIDATION_OUTPUT = "validation.jsonl"
TRAIN_RATIO = 0.8  # 80% training, 20% validation

# System instruction - identical for all examples
SYSTEM_INSTRUCTION = """You are an expert presentation designer that converts markdown research reports into structured XML slide specifications.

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


def read_file_content(filepath):
    """Read file content, handling encoding issues."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except UnicodeDecodeError:
        with open(filepath, 'r', encoding='latin-1') as f:
            return f.read()


def create_training_example(report_content, xml_content):
    """Create a single JSONL training example."""
    return {
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_INSTRUCTION
            },
            {
                "role": "user",
                "content": report_content
            },
            {
                "role": "assistant",
                "content": xml_content
            }
        ]
    }


def main():
    """Main function to generate JSONL files."""
    examples = []
    
    # Iterate through all 10 reports
    for report_num in range(1, 11):
        report_filename = f"report{report_num}.md"
        report_path = os.path.join(REPORTS_DIR, report_filename)
        
        # Check if report exists
        if not os.path.exists(report_path):
            print(f"Warning: {report_path} not found, skipping...")
            continue
        
        # Read report content
        report_content = read_file_content(report_path)
        print(f"Read report: {report_filename} ({len(report_content)} chars)")
        
        # Find variations folder for this report
        variations_folder = os.path.join(VARIATIONS_DIR, f"report{report_num}")
        
        if not os.path.exists(variations_folder):
            print(f"Warning: {variations_folder} not found, skipping...")
            continue
        
        # Iterate through all 10 variations
        for var_num in range(1, 11):
            variation_filename = f"variation_{var_num:02d}.xml"
            variation_path = os.path.join(variations_folder, variation_filename)
            
            if not os.path.exists(variation_path):
                print(f"Warning: {variation_path} not found, skipping...")
                continue
            
            # Read XML content
            xml_content = read_file_content(variation_path)
            
            # Create training example
            example = create_training_example(report_content, xml_content)
            examples.append(example)
            print(f"  Created example: report{report_num} + {variation_filename}")
    
    print(f"\nTotal examples created: {len(examples)}")
    
    # Shuffle examples for better train/validation split
    random.seed(42)  # For reproducibility
    random.shuffle(examples)
    
    # Split into train and validation
    split_idx = int(len(examples) * TRAIN_RATIO)
    train_examples = examples[:split_idx]
    validation_examples = examples[split_idx:]
    
    print(f"Training examples: {len(train_examples)}")
    print(f"Validation examples: {len(validation_examples)}")
    
    # Write train.jsonl
    with open(TRAIN_OUTPUT, 'w', encoding='utf-8') as f:
        for example in train_examples:
            json_line = json.dumps(example, ensure_ascii=False)
            f.write(json_line + '\n')
    print(f"\nWritten: {TRAIN_OUTPUT}")
    
    # Write validation.jsonl
    with open(VALIDATION_OUTPUT, 'w', encoding='utf-8') as f:
        for example in validation_examples:
            json_line = json.dumps(example, ensure_ascii=False)
            f.write(json_line + '\n')
    print(f"Written: {VALIDATION_OUTPUT}")
    
    # Print summary statistics
    print("\n" + "="*50)
    print("SUMMARY")
    print("="*50)
    print(f"Total (report, variation) pairs: {len(examples)}")
    print(f"Training examples: {len(train_examples)} (~{len(train_examples)/len(examples)*100:.0f}%)")
    print(f"Validation examples: {len(validation_examples)} (~{len(validation_examples)/len(examples)*100:.0f}%)")
    print(f"\nFiles created:")
    print(f"  - {TRAIN_OUTPUT}")
    print(f"  - {VALIDATION_OUTPUT}")
    print("\nReady for OpenAI Fine-tuning upload!")


if __name__ == "__main__":
    main()

