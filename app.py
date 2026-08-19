"""Minimal Claude API setup lab: send one Messages API request and inspect it."""

import json
import os
import sys

import anthropic
from dotenv import load_dotenv

PROMPT = "Give me a 3-bullet introduction to Claude agents for developers."


def load_config() -> tuple[str, str]:
    load_dotenv()

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    model = os.environ.get("CLAUDE_MODEL")

    missing = [
        name
        for name, value in (("ANTHROPIC_API_KEY", api_key), ("CLAUDE_MODEL", model))
        if not value
    ]
    if missing:
        print(
            f"Missing required environment variable(s): {', '.join(missing)}.\n"
            "Copy .env.example to .env and fill in the values before running this script."
        )
        sys.exit(1)

    return api_key, model


def main() -> None:
    api_key, model = load_config()
    client = anthropic.Anthropic(api_key=api_key)

    request_payload = {
        "model": model,
        "max_tokens": 1024,
        "messages": [{"role": "user", "content": PROMPT}],
    }

    print("=== Outgoing request ===")
    print(json.dumps(request_payload, indent=2))

    try:
        response = client.messages.create(**request_payload)
    except anthropic.AuthenticationError:
        print("Authentication failed: check that ANTHROPIC_API_KEY is valid.")
        sys.exit(1)
    except anthropic.NotFoundError:
        print(f"Model not found: '{model}'. Check CLAUDE_MODEL in your .env file.")
        sys.exit(1)
    except anthropic.RateLimitError as e:
        retry_after = e.response.headers.get("retry-after", "unknown")
        print(f"Rate limited. Retry after {retry_after}s.")
        sys.exit(1)
    except anthropic.APIStatusError as e:
        print(f"API error ({e.status_code}): {e.message}")
        sys.exit(1)
    except anthropic.APIConnectionError:
        print("Network error: could not reach the Anthropic API.")
        sys.exit(1)

    print("\n=== Incoming response ===")
    print(response.to_json())

    print("\n=== Generated text ===")
    for block in response.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()
