# Quick Start Guide

## Generate XML Outputs for Fine-Tuning

### Prerequisites

1. Install the Anthropic Python package:
```bash
pip install anthropic python-dotenv
```

2. Set your API key using either method:

**Option A: .env file (Recommended)**
```bash
# Create .env file in project root
cd /Users/asimjunaid/prodgain-projects/fine-tune-tasks/report-to-slide-show-planner
echo "ANTHROPIC_API_KEY=your_api_key_here" > .env
```

**Option B: Environment variable**
```bash
export ANTHROPIC_API_KEY="your_api_key_here"
```

The script will automatically look for `.env` file in:
1. Current directory (`slide-content-selector-fine-tuning/.env`)
2. Parent directory (project root `.env`)

Or it will use the environment variable if `.env` is not found.

### Option 1: Run Everything (Recommended)

Run the complete pipeline:
```bash
cd slide-content-selector-fine-tuning
python run_pipeline.py
```

This will:
- Generate 100 XML outputs (10 reports × 10 variations each)
- Check progress
- Validate all outputs
- Create JSONL training data

**Time:** ~30-60 minutes  
**Cost:** See Anthropic pricing for Claude Opus 4.5

### Option 2: Step-by-Step

#### Step 1: Generate Outputs
```bash
python generate_outputs.py
```

This generates all 100 XML files in `outputs/` directory.

#### Step 2: Check Progress
```bash
python check_progress.py
```

Shows which outputs have been generated and which are missing.

#### Step 3: Validate Outputs
```bash
python validate_outputs.py
```

Checks all XML files for:
- Valid XML structure
- Required elements present
- Typography system compliance
- Schema compliance

#### Step 4: Create Training Data
```bash
# Using condensed system prompt (recommended - smaller, faster training)
python3 create_jsonl.py

# OR using full system prompt (more detailed schema)
python3 create_jsonl.py --full
```

Converts outputs to JSONL format for fine-tuning:
- `training_data.jsonl` - All 100 pairs
- `training_data_train.jsonl` - 80% training set (80 pairs)
- `training_data_val.jsonl` - 20% validation set (20 pairs)

**Data pairing:**
- `reports_10/report1.md` → `outputs/report1/report_1_output_01.xml` (pair 1)
- `reports_10/report1.md` → `outputs/report1/report_1_output_02.xml` (pair 2)
- ... (10 pairs per report)
- `reports_10/report10.md` → `outputs/report10/report_10_output_10.xml` (pair 100)

**System Prompt Options:**
- **Condensed** (`system_prompt_condensed.md`) - ~5k tokens, essential schema only
- **Full** (`PPT_XML_Schema_Guide.md`) - ~45k tokens, complete documentation

### Validate a Single File

```bash
python validate_outputs.py outputs/report1/report_1_output_01.xml
```

## Output Structure

```
outputs/
├── report1/
│   ├── report_1_output_01.xml
│   ├── report_1_output_02.xml
│   ├── ...
│   └── report_1_output_10.xml
├── report2/
│   └── ...
└── report10/
    └── ...
```

## Troubleshooting

### "API key not found"

The script looks for the API key in this order:
1. `.env` file in current directory
2. `.env` file in parent directory (project root)
3. System environment variable `ANTHROPIC_API_KEY`

**Solution A: Create .env file**
```bash
# In project root
echo "ANTHROPIC_API_KEY=your_key_here" > ../.env
# Or in current directory
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

**Solution B: Set environment variable**
```bash
export ANTHROPIC_API_KEY="your_key_here"
```

**Verify it's set:**
```bash
python3 -c "import os; print('API Key found!' if os.getenv('ANTHROPIC_API_KEY') else 'API Key NOT found')"
```

### Generation stopped partway
1. Run `python check_progress.py` to see status
2. Run `python generate_outputs.py` again to continue

### Validation errors
Review specific error messages and regenerate problematic outputs if needed.

## Key Files

- **`generate_outputs.py`** - Main generation script
- **`check_progress.py`** - Progress checker
- **`validate_outputs.py`** - XML validator
- **`create_jsonl.py`** - JSONL formatter
- **`run_pipeline.py`** - Run everything
- **`README_GENERATION.md`** - Full documentation

## Configuration

Edit `generate_outputs.py` to change:
- `MODEL` - Claude model version
- `MAX_TOKENS` - Output length limit
- `TEMPERATURE` - Variation level (1.0 = high)
- Rate limiting delays

## Next Steps

After generating outputs:
1. Review quality of sample outputs
2. Check validation results
3. Upload JSONL files to fine-tuning platform
4. Follow platform-specific fine-tuning process

For detailed information, see **README_GENERATION.md**

