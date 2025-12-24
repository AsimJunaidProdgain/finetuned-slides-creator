"""
Call GPT-4o to clean the first 10 entries of training_data.jsonl.

What it does:
- Reads training_data.jsonl
- Sends the first 10 assistant HTML payloads to GPT-4o with a cleaning prompt
- Writes a new file training_data_first10_gpt4o.jsonl with cleaned entries
- Leaves entries after the first 10 untouched

Notes:
- Requires OPENAI_API_KEY in the environment.
- Network is needed; this script was not executed in this environment.
- Adjust the prompt to your exact cleanup rules as needed.
"""

import json
import os
from typing import List, Dict

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None  # optional

import openai

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


INPUT_FILE = "training_data.jsonl"
OUTPUT_FILE = "training_data_first10_gpt4o.jsonl"
MODEL = "gpt-4o"

# System prompt describing the situation and desired changes
SYSTEM_PROMPT = """
You are cleaning HTML slides for fine-tuning. Current issues:
- Decorative borders, shadows, paddings, and card-like panels were added by the model.
- We want slides to be edge-to-edge within 1280x720 without gray panels or card borders.
- Keep body/slide base white; keep gradients only where clearly intentional accents (e.g., slim accent bars).
- Remove flat background fills on inner containers (e.g., #fafbfc, #f8fafb, rgba tints) that create a panel look.
- Remove box-shadows and borders unless they are essential (e.g., data tables).
- Keep content, layout, and fonts otherwise unchanged.

Your task:
- Return cleaned HTML only (no markdown fences).
- Keep the document self-contained with existing CSS/JS inlined as given.
- Do not invent new content; only adjust styling to remove decorative borders/panels/shadows/paddings that add a border feel.
"""


def load_entries(path: str) -> List[Dict]:
    with open(path, "r") as f:
        return [json.loads(line) for line in f if line.strip()]


def save_entries(entries: List[Dict], path: str) -> None:
    with open(path, "w") as f:
        for entry in entries:
            f.write(json.dumps(entry) + "\n")


def clean_html_with_gpt4o(client, html: str) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT.strip()},
        {
            "role": "user",
            "content": (
                "Here is one slide's HTML. Clean it per the instructions and "
                "return the full HTML only.\n\n"
                f"{html}"
            ),
        },
    ]

    resp = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        # gpt-4o completion cap ~16k; keep well under to avoid 400 errors
        max_tokens=8000,
        temperature=0,
    )
    return resp.choices[0].message.content.strip()


def main():
    # Best effort: load ../.env or .env
    if load_dotenv:
        load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))
        load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("OPENAI_API_KEY not set. Export it or place in ../.env")

    # Remove proxy env vars to avoid httpx/proxies TypeError with some versions
    for key in ["HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"]:
        os.environ.pop(key, None)

    if not OpenAI:
        raise SystemExit("openai>=1.0 required. Install with: pip install 'openai>=1.35.0'")

    try:
        client = OpenAI(api_key=api_key)
    except TypeError as e:
        raise SystemExit(
            "Failed to initialize OpenAI client (likely httpx/proxies mismatch). "
            "Try upgrading openai and httpx:\n"
            "  pip install --upgrade 'openai>=1.35.0' 'httpx>=0.27'\n"
            f"Original error: {e}"
        )

    entries = load_entries(INPUT_FILE)
    if not entries:
        raise SystemExit("No entries found in training_data.jsonl")

    cleaned = []
    for idx, entry in enumerate(entries):
        if idx < 10:
            html = entry["messages"][2]["content"]
            cleaned_html = clean_html_with_gpt4o(client, html)
            entry["messages"][2]["content"] = cleaned_html
        cleaned.append(entry)

    save_entries(cleaned, OUTPUT_FILE)
    print(f"Done. Wrote cleaned first 10 entries to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

