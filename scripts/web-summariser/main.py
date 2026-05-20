"""Web-summariser starter script.

Fetches a page, hands the body to OpenAI Chat for a one-paragraph
summary, notifies the Manager with the result. Demonstrates the
"manifest declares is_secret + UI binds to Office Secret" pattern.
"""

from __future__ import annotations

import os
import urllib.request

import requests

import cubicle


def main() -> None:
    url = os.environ["URL"]
    api_key = os.environ["OPENAI_API_KEY"]
    model = os.environ.get("MODEL", "gpt-4o-mini")

    # Fetch the page. Cap at ~200 KB so a giant HTML blob doesn't
    # eat the model's context window.
    with urllib.request.urlopen(url, timeout=30) as response:
        body = response.read(200_000).decode("utf-8", errors="replace")

    completion = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "Summarise the user's web page in one paragraph.",
                },
                {"role": "user", "content": body},
            ],
        },
        timeout=60,
    )
    completion.raise_for_status()
    summary = completion.json()["choices"][0]["message"]["content"].strip()

    cubicle.notify_manager(
        workstream="general_chat",
        message=f"Summary of {url}:\n\n{summary}",
    )


if __name__ == "__main__":
    main()
