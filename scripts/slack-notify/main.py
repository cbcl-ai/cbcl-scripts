"""Slack-notify starter script.

Posts a message to a Slack channel using the Slack Web API. Reads
the bot token from the env var bound via the Variables UI to the
Office Secret SLACK_BOT_TOKEN.
"""

from __future__ import annotations

import os

import requests

import cubicle


def main() -> None:
    token = os.environ["SLACK_BOT_TOKEN"]
    channel = os.environ.get("CHANNEL", "#general")
    text = os.environ.get("MESSAGE", "Hello from Cubicle.")

    response = requests.post(
        "https://slack.com/api/chat.postMessage",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=utf-8",
        },
        json={"channel": channel, "text": text},
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()
    if not payload.get("ok"):
        raise RuntimeError(
            f"Slack API rejected the post: {payload.get('error', 'unknown')}"
        )

    cubicle.notify_manager(
        workstream="general_chat",
        message=(
            f"Posted to Slack channel {channel}: \"{text[:120]}\"..."
            if len(text) > 120 else
            f"Posted to Slack channel {channel}: \"{text}\""
        ),
    )


if __name__ == "__main__":
    main()
