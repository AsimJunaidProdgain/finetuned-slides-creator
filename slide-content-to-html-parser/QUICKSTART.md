# Quick Start Guide

## 1. Setup (One Time)

1. Open `index.html` in your browser
2. Enter your API keys:
   - Anthropic API Key (for Claude Opus)
   - OpenAI API Key (for GPT-4o Vision)
3. Click "Start Generation"

## 2. Generation Process

The app will automatically:
1. Load all 100 XML files
2. Select ~300 diverse slides
3. Start generating HTML slides

## 3. For Each Slide

You'll see:
- Generated HTML rendered in 16:9 viewport
- 5-second countdown timer
- Stats showing progress

### Your Options:

**Option A: Manual Accept** (Recommended for first ~10 slides)
- Review the slide
- Press **A** or click **✓ Accept** if it looks good
- Slide is saved immediately

**Option B: Auto-Validate** (Let timer run out)
- Wait 5 seconds
- App captures screenshot
- GPT-4o validates for overflow
- If no issues: auto-saves
- If issues found: auto-retries (up to 3 times)

**Option C: Pause**
- Press **P** or click **⏸ Pause**
- Progress saved
- Resume anytime

**Option D: Stop**
- Press **S** or click **⏹ Stop**
- Progress saved
- Files downloaded automatically

## 4. Monitor Progress

Watch the stats bar:
- **Completed**: Successfully generated slides
- **Failed**: Slides that failed after 3 retries
- **Total**: Target number of slides
- **Current**: Which slide is being processed

## 5. When Complete

The app will:
1. Show completion summary
2. Auto-download `training_data.jsonl`
3. Auto-download `failed_slides.json` (if any failures)

## 6. Resume Later

If you pause or stop:
1. Open `index.html` again
2. Enter same API keys
3. Click "Start Generation"
4. App continues from where you left off

## Tips

- **First 5-10 slides**: Manually accept to verify quality
- **After that**: Let auto-validate handle it
- **If many failures**: Check failed_slides.json for patterns
- **Estimated time**: 1-2 hours for 300 slides

## Keyboard Shortcuts

- **A** = Accept slide
- **P** = Pause generation
- **S** = Stop generation

## Troubleshooting

- **Slow generation?** Normal - each slide takes 10-30 seconds
- **API errors?** Check API keys and credits
- **Can't resume?** Click Reset button to start fresh

