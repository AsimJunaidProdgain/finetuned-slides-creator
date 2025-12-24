# HTML Slide Generator for Fine-Tuning

This tool generates HTML slides from XML specifications using Claude Opus API, with automated quality validation via GPT-4o Vision. It creates training data for fine-tuning models to convert XML slide specifications into production-ready HTML presentations.

## Features

- 🎨 **Automated HTML Generation**: Uses Claude Opus 4 to convert XML to HTML slides
- 🔍 **Quality Validation**: GPT-4o Vision analyzes screenshots for overflow and layout issues
- ⚡ **Smart Retry**: Auto-retries up to 3 times if validation fails
- 📊 **Progress Tracking**: Resume from where you left off
- ⌨️ **Keyboard Shortcuts**: A (Accept), P (Pause), S (Stop)
- 🎯 **Diverse Selection**: Intelligently selects ~300 slides covering all slide types
- 💾 **Training Data Export**: Generates JSONL format for fine-tuning

## Prerequisites

- Modern web browser (Chrome, Firefox, Edge, Safari)
- Anthropic API key (Claude Opus)
- OpenAI API key (GPT-4o)

## Setup

### Step 1: Organize XML Files

Ensure your XML files are in the correct structure:

```
slide-content-to-html-parser/
├── xml_inputs/
│   ├── report1/
│   │   ├── report_1_output_01.xml
│   │   ├── report_1_output_02.xml
│   │   └── ... (10 files)
│   ├── report2/
│   │   └── ... (10 files)
│   └── ... (report1 through report10)
```

### Step 2: Open the Application

1. Open `index.html` in your web browser
2. Enter your API keys:
   - **Anthropic API Key**: For Claude Opus (generates HTML)
   - **OpenAI API Key**: For GPT-4o (validates screenshots)
3. Click "Start Generation"

## How It Works

### Generation Flow

```mermaid
flowchart LR
    A[Load XML] --> B[Select ~300 Slides]
    B --> C[Generate HTML with Claude]
    C --> D[Render in 16:9 Viewport]
    D --> E{User Action?}
    E -->|Accept| F[Save to JSONL]
    E -->|5s Timeout| G[Screenshot + GPT-4o]
    G -->|Overflow?| H{Retry Count}
    H -->|< 3| C
    H -->|>= 3| I[Mark Failed]
    F --> J[Next Slide]
    I --> J
```

### Slide Selection Strategy

The tool intelligently selects ~300 slides from 100 XML files:

1. **Priority Types** (selected first):
   - data_visualization
   - comparison
   - table_data
   - timeline
   - process_flow
   - executive_summary

2. **Diversity Ensured**:
   - All 12 slide types represented
   - Multiple template variations (v1-v10)
   - Coverage across all 10 reports
   - Mix of simple and complex slides

### Validation Process

1. **After 5 seconds** (if no user action):
   - Captures screenshot of rendered slide (1280×720)
   - Sends to GPT-4o Vision for analysis
   
2. **GPT-4o checks for**:
   - Text extending beyond boundaries
   - Incorrectly overlapping elements
   - Footer content cut off
   - Clipped charts/visualizations
   - Unreadable or too-small content

3. **If overflow detected**:
   - Retry with additional constraints (up to 3 times)
   - Log to `failed_slides.json` if all retries fail

## Controls

### Keyboard Shortcuts

- **A** - Accept current slide (save and continue)
- **P** - Pause generation (save progress)
- **S** - Stop generation (save progress and close)

### Buttons

- **✓ Accept**: Manually accept the slide and move to next
- **⏸ Pause**: Pause generation, can resume later
- **⏹ Stop**: Stop and save progress
- **↻ Reset**: Clear all progress (confirmation required)

## Output Files

### training_data.jsonl

Format for fine-tuning:
```json
{
  "messages": [
    {"role": "system", "content": "<xml_to_ppt_system_prompt.md>"},
    {"role": "user", "content": "<metadata>...</metadata>\n<slide>...</slide>"},
    {"role": "assistant", "content": "<!DOCTYPE html>..."}
  ]
}
```

### failed_slides.json

Logs slides that failed after 3 retries:
```json
{
  "reportNum": 3,
  "slideNum": 7,
  "type": "data_visualization",
  "reason": "Overflow issues: Chart extends beyond boundaries",
  "attempts": 3,
  "timestamp": "2025-01-XX..."
}
```

## Progress & Resume

Progress is automatically saved:
- After each accepted slide
- When pausing
- When stopping

To resume:
1. Open `index.html` again
2. Enter same API keys
3. Click "Start Generation"
4. Generation continues from last position

## Tips

### For Best Results

1. **Monitor First Few Slides**: Watch the first 5-10 slides to ensure quality
2. **Use Accept Button**: If a slide looks good before 5s, press A to skip validation
3. **Check Failed Slides**: Review `failed_slides.json` for patterns in failures
4. **Adjust Timeout**: Edit `timerDuration` in code if needed (default 5000ms)

### Handling Issues

**Slow Generation?**
- Each slide takes ~10-30 seconds (Claude API + optional validation)
- ~300 slides = 1-2 hours total
- Can pause/resume anytime

**High Failure Rate?**
- Check if slides are too complex
- May need to adjust system prompt
- Review failed slides for common issues

**API Errors?**
- Verify API keys are correct
- Check API rate limits
- Ensure sufficient API credits

## Cost Estimation

### Claude Opus (Generation)
- ~300 requests
- Input: ~50k tokens (system prompt) + ~2k tokens (user prompt) each
- Output: ~8k tokens each
- **Total**: ~15-20M tokens

### GPT-4o Vision (Validation)
- ~300 requests (if all timeout)
- Input: ~500 tokens + 1 image each
- **Total**: ~150k tokens + 300 images

**Estimated Cost**: $15-25 USD (varies by actual usage)

## Data Storage

All data is stored in browser localStorage:
- **progress**: Current position and stats
- **trainingData**: Accumulated JSONL entries
- **failedSlides**: Failed slides log
- **API keys**: Session storage only

Downloads trigger automatically when generation completes.

## Troubleshooting

### "Failed to load XML files"
- Ensure `xml_inputs/` folder structure is correct
- Check browser console for specific errors
- Verify XML files are valid

### "API Key not found"
- Re-enter API keys
- Check for extra spaces
- Verify keys are active

### "Screenshot capture failed"
- html2canvas library may not have loaded
- Check browser console
- Try refreshing page

### Progress not resuming
- Check browser localStorage
- Click "Reset" and start fresh if needed
- Progress saved per browser/device

## Browser Compatibility

- ✅ Chrome/Edge 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ❌ Internet Explorer (not supported)

## Security Notes

- API keys stored in session storage only (cleared on browser close)
- No keys sent to external servers except official APIs
- All processing happens client-side
- Training data stays local until you download

## Support

For issues or questions:
1. Check browser console for errors
2. Review failed_slides.json for patterns
3. Test with a single slide first
4. Verify API keys and credits

## License

Internal tool for fine-tuning data generation.

