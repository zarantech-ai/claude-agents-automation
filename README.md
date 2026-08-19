# claude-starter-python

Minimal Python starter for a Claude API setup lab. Sends one Messages API
request and prints the outgoing request, the incoming response, and the
extracted generated text.

## Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy the example environment file and fill in your values:

   ```bash
   cp .env.example .env
   ```

   Edit `.env`:

   ```
   ANTHROPIC_API_KEY=your-api-key-here
   CLAUDE_MODEL=claude-opus-5
   ```

   `.env` is git-ignored — never commit a real API key.

## Run

```bash
python app.py
```

If either `ANTHROPIC_API_KEY` or `CLAUDE_MODEL` is missing from `.env`, the
script exits with a clear message instead of calling the API.

## What it does

1. Loads `ANTHROPIC_API_KEY` and `CLAUDE_MODEL` from `.env`.
2. Sends a single Messages API request asking for a 3-bullet introduction to
   Claude agents for developers.
3. Prints the outgoing request JSON (no secrets included).
4. Prints the full incoming response JSON.
5. Prints the extracted generated text.

Basic error handling covers authentication failures, invalid model names,
rate limits, other API errors, and network errors.
