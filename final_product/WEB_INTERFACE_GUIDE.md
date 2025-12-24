# Web Interface Usage Guide

## Features

✅ **Parallel Processing** - Processes 2 slides simultaneously for faster generation
✅ **Real-time Progress** - Live updates during slide generation
✅ **16:9 Slide Display** - Professional slideshow layout with aspect ratio preservation
✅ **Vertical Scrolling** - View all slides in a single page
✅ **Fullscreen Mode** - Click any slide to view in fullscreen
✅ **Keyboard Navigation** - Use arrow keys to navigate in fullscreen mode

---

## Quick Start

### 1. Install Dependencies

```bash
cd final_product
pip install -r requirements.txt
```

### 2. Start the Server

```bash
python app.py
```

You should see:
```
============================================================
Slide Generation API Server
============================================================
Server running on: http://localhost:5002
...
```

### 3. Open the Web Interface

Open your browser and navigate to:
```
http://localhost:5002
```

---

## Using the Interface

### Report Selection

1. **Select a Report** from the dropdown menu
   - Reports with ✓ have already been generated
   - Report info panel shows status and slide count

### Generate Slides

1. Click **"🚀 Generate Slides"** button
2. Watch real-time progress:
   - Progress bar shows completion percentage
   - Status text shows "Processing slide X of Y"
   - Parallel processing indicator shows "2 slides at a time"
3. Slides auto-load when complete

### View Slides

1. Click **"👁️ View Slides"** button (enabled for generated reports)
2. Slides display in vertical scroll layout
3. Each slide maintains 16:9 aspect ratio
4. Click **"🔍 Fullscreen"** on any slide to view in fullscreen mode

### Fullscreen Mode

- **Navigation**: Use arrow buttons or keyboard (← →)
- **Close**: Click × button or press ESC
- **Slide Counter**: Shows current slide number (e.g., "5 / 12")

### Refresh

Click **"🔄 Refresh"** to reload the reports list

---

## API Endpoints

The Flask server provides these REST API endpoints:

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/reports` | List all reports |
| POST | `/api/generate/<name>` | Generate slides |
| GET | `/api/progress/<job_id>` | Get generation progress |
| GET | `/api/slides/<name>` | List slides for report |
| GET | `/api/slide/<name>/<num>` | Get specific slide HTML |
| GET | `/api/xml/<name>` | Get report XML |
| GET | `/api/jobs` | List all generation jobs |

---

## Keyboard Shortcuts

### Fullscreen Mode
- `←` or `Left Arrow` - Previous slide
- `→` or `Right Arrow` - Next slide
- `Escape` - Exit fullscreen

---

## File Structure

```
final_product/
├── app.py                  # Flask API server
├── generate_slides.py      # Slide generation pipeline (with parallel processing)
├── requirements.txt        # Python dependencies
├── static/                 # Frontend assets
│   ├── index.html         # Main web interface
│   ├── style.css          # Styling
│   └── app.js             # Frontend logic
└── generated_slides/       # Output directory
    └── report1/
        ├── slides.xml      # XML structure
        ├── slide_1.html    # Slide 1
        ├── slide_2.html    # Slide 2
        └── ...
```

---

## Parallel Processing

The system uses **ThreadPoolExecutor** to process 2 slides simultaneously in Stage 2 (XML → HTML conversion):

- **Stage 1** (Report → XML): Sequential (single request)
- **Stage 2** (XML → HTML): Parallel (2 workers)

**Benefits:**
- ~2x faster slide generation
- Progress updates in real-time
- Error handling per slide (continues if one fails)

---

## Troubleshooting

### Server won't start
- Check if port 5002 is available
- Ensure all dependencies are installed
- Verify OPENAI_API_KEY in `.env` file

### Slides not loading
- Check browser console for errors
- Verify Flask server is running
- Try clicking "🔄 Refresh"

### Generation fails
- Check API key permissions
- Verify fine-tuned models are accessible
- Check server logs for error messages

### Fullscreen not working
- Check browser console for errors
- Try a different browser
- Ensure iframe content is loading

---

## CLI Access

You can still use the command-line interface:

```bash
# Generate slides for a single report (uses parallel processing)
python generate_slides.py report1

# Batch process all reports
python batch_generate.py
```

---

## Tips

1. **First-time users**: Start with a short report (report1) to test the system
2. **Slow generation**: 2 workers is optimal for API rate limits; don't increase
3. **Large reports**: Generation time depends on slide count (typically 15-30 seconds per slide)
4. **Viewing slides**: Use fullscreen mode for best presentation experience
5. **Regenerate**: Simply click "Generate Slides" again to regenerate an existing report

---

## System Requirements

- Python 3.9+
- Modern web browser (Chrome, Firefox, Safari, Edge)
- Active internet connection (for OpenAI API)
- 2GB+ RAM

---

## Credits

Built with:
- Flask (Backend)
- Vanilla JavaScript (Frontend)
- OpenAI Fine-tuned Models (GPT-4.1)
- ThreadPoolExecutor (Parallel Processing)
