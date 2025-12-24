# XML Slide Output Generator for Fine-Tuning

This directory contains scripts to generate training data for fine-tuning a model to convert markdown reports into XML slide specifications.

## Overview

The pipeline generates 10 diverse XML outputs for each of the 10 reports, creating 100 total training examples with varied template styles while maintaining quality and schema compliance.

## Files

- **`generate_outputs.py`** - Main script to generate all XML outputs using Claude API
- **`check_progress.py`** - Monitor generation progress and identify missing outputs
- **`validate_outputs.py`** - Validate generated XML files against schema requirements
- **`PPT_XML_Schema_Guide.md`** - System prompt and schema definition
- **`reports_10/`** - Directory containing 10 input markdown reports
- **`outputs/`** - Directory where generated XML outputs are saved

## Prerequisites

1. **Python 3.7+** with the following packages:
   ```bash
   pip install anthropic python-dotenv
   ```
   
   Note: `python-dotenv` is optional but recommended for easier API key management.

2. **Anthropic API Key** - Choose one method:
   
   **Option A: Using .env file (Recommended)**
   ```bash
   # Create a .env file in the project root
   echo "ANTHROPIC_API_KEY=your_api_key_here" > ../.env
   ```
   The script will automatically load from `.env` in the current directory or parent directory.
   
   **Option B: Environment variable**
   ```bash
   export ANTHROPIC_API_KEY="your_api_key_here"
   ```

## Usage

### 1. Generate All Outputs

Run the main generation script:

```bash
cd slide-content-selector-fine-tuning
python generate_outputs.py
```

This will:
- Process all 10 reports in `reports_10/`
- Generate 10 variations for each report
- Save outputs to `outputs/report{N}/report_{N}_output_{01-10}.xml`
- Include 2-second pauses between API calls to avoid rate limits

**Expected time:** ~30-60 minutes (depending on API response times)

### 2. Check Progress

Monitor generation progress at any time:

```bash
python check_progress.py
```

This shows:
- How many outputs have been generated per report
- Which variations are missing
- Overall completion percentage

### 3. Validate Outputs

After generation, validate the XML files:

```bash
python validate_outputs.py
```

This checks:
- XML structure validity
- Presence of required elements
- Typography system compliance
- Slide count (15-20 slides)
- Content quality indicators

## Output Structure

```
outputs/
├── report1/
│   ├── report_1_output_01.xml
│   ├── report_1_output_02.xml
│   ├── ...
│   └── report_1_output_10.xml
├── report2/
│   ├── report_2_output_01.xml
│   └── ...
└── report10/
    └── ...
```

## Variation Strategy

Each of the 10 variations for a report will have:
- **Different template selections** (e.g., v1, v2, v3... for each slide type)
- **Different layout styles** (centered, split, grid, chart-dominant, etc.)
- **Different design elements** (color emphasis, spacing, visual hierarchy)
- **Same core content** (extracted from the report)
- **Same quality standards** (schema compliance, readability)

This creates diversity for model training while maintaining consistency in structure.

## API Configuration

The script uses:
- **Model:** `claude-opus-4-5-20251101`
- **Max tokens:** 20,000
- **Temperature:** 1.0 (higher for variation)
- **Rate limiting:** 2-second pause between requests

## Troubleshooting

### API Key Not Found
```
ERROR: ANTHROPIC_API_KEY not found in environment variables
```
**Solution:** Export your API key:
```bash
export ANTHROPIC_API_KEY="your_key_here"
```

### Rate Limit Errors
If you hit rate limits, the script will show errors. You can:
1. Wait a few minutes
2. Run `check_progress.py` to see what's missing
3. Resume by running `generate_outputs.py` again (it will skip completed ones)

### Incomplete Outputs
If generation stops partway through:
1. Run `check_progress.py` to see status
2. Run `generate_outputs.py` again to continue

### XML Validation Errors
If `validate_outputs.py` shows errors:
1. Review the specific error messages
2. Check the problematic XML files
3. Re-generate failed outputs if needed

## Next Steps: Fine-Tuning

After generating all 100 outputs:

1. **Format for fine-tuning:** Convert to JSONL format with `{input, output}` pairs
2. **Split data:** 80% training, 10% validation, 10% test
3. **Upload to fine-tuning platform:** Use the formatted JSONL files
4. **Train model:** Follow platform-specific fine-tuning procedures
5. **Evaluate:** Test on held-out reports

## Cost Estimation

With Claude Opus 4.5:
- ~20,000 input tokens per request (system prompt + report)
- ~15,000 output tokens per request (XML output)
- 100 total requests (10 reports × 10 variations)

**Estimated cost:** Check current Anthropic pricing for Claude Opus 4.5

## Notes

- The system prompt (schema guide) is very large (~45k tokens), so input tokens per request are substantial
- Output quality benefits from the detailed schema guidance
- Temperature is set to 1.0 to encourage variation while maintaining schema compliance
- Each variation is independently generated (no context from previous variations)

