# Setup & Installation Guide

## Step 1: Install Python Dependencies

```bash
cd /Users/asimjunaid/prodgain-projects/fine-tune-tasks/report-to-slide-show-planner/slide-content-to-html-parser

# Install required packages
pip3 install -r requirements.txt
```

## Step 2: Verify .env File

Make sure your `.env` file exists in the parent directory with both API keys:

```bash
# Location: /Users/asimjunaid/prodgain-projects/fine-tune-tasks/report-to-slide-show-planner/.env

ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
```

## Step 3: Start the Servers

You need TWO terminals running simultaneously:

### Terminal 1: File Server (Port 8000)

```bash
cd /Users/asimjunaid/prodgain-projects/fine-tune-tasks/report-to-slide-show-planner/slide-content-to-html-parser

python3 -m http.server 8000
```

**Purpose**: Serves the HTML files and XML inputs

### Terminal 2: API Proxy Server (Port 5000)

```bash
cd /Users/asimjunaid/prodgain-projects/fine-tune-tasks/report-to-slide-show-planner/slide-content-to-html-parser

python3 api_server.py
```

**Purpose**: Handles API calls to Claude Opus and GPT-4o (avoids CORS issues)

## Step 4: Open the App

Open your browser and navigate to:

```
http://localhost:8000
```

## Step 5: Start Generating

1. Click "Start Generation"
2. App will verify proxy server and API keys
3. Generation begins automatically

## Troubleshooting

### "Cannot connect to API proxy server"

**Problem**: api_server.py is not running

**Solution**:
```bash
# In terminal 2
cd slide-content-to-html-parser
python3 api_server.py
```

### "API keys not found"

**Problem**: .env file missing or incorrect

**Solution**:
```bash
# Check .env file exists
cat ../.env

# Should show:
# ANTHROPIC_API_KEY=sk-ant-...
# OPENAI_API_KEY=sk-...
```

### "Failed to load XML files"

**Problem**: File server not running

**Solution**:
```bash
# In terminal 1
python3 -m http.server 8000
```

### Port Already in Use

**Problem**: Port 5000 or 8000 already occupied

**Solution**:
```bash
# Find and kill process
lsof -ti:5000 | xargs kill -9
lsof -ti:8000 | xargs kill -9

# Then restart servers
```

## Architecture

```
┌─────────────────┐         ┌──────────────────┐         ┌─────────────┐
│                 │         │                  │         │             │
│  Browser        │────────▶│  API Proxy       │────────▶│  Claude     │
│  (localhost:    │  AJAX   │  (localhost:     │   API   │  Opus       │
│   8000)         │         │   5000)          │         │             │
│                 │         │                  │         └─────────────┘
│                 │         │  • Loads .env    │
│                 │         │  • CORS enabled  │         ┌─────────────┐
│                 │         │  • Secure keys   │         │             │
│                 │────────▶│                  │────────▶│  GPT-4o     │
│                 │         │                  │   API   │  Vision     │
└─────────────────┘         └──────────────────┘         └─────────────┘
```

## Expected Console Output

### Terminal 1 (File Server):
```
Serving HTTP on :: port 8000 (http://[::]:8000/) ...
::1 - - [23/Dec/2025 13:30:19] "GET /index.html HTTP/1.1" 200 -
::1 - - [23/Dec/2025 13:30:19] "GET /xml_to_ppt_system_prompt.md HTTP/1.1" 200 -
```

### Terminal 2 (API Proxy):
```
🚀 Starting API Proxy Server on http://localhost:5000
📝 Make sure your .env file is in the parent directory
🔑 API Keys loaded from .env
 * Running on http://127.0.0.1:5000
```

### Browser Console:
```
System prompt loaded: 50000 characters
Loaded 100 XML files with 1600 total slides
Selected 300 slides for generation
```

## Cost Monitoring

Each API call usage is logged in the console:
- **Claude Opus**: ~50k input tokens + ~8k output tokens per slide
- **GPT-4o Vision**: ~500 tokens per validation

Monitor your API costs at:
- Anthropic: https://console.anthropic.com/
- OpenAI: https://platform.openai.com/usage

## Stopping the Servers

Press `Ctrl+C` in each terminal to stop the servers gracefully.

