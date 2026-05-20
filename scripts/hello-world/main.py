"""Hello-world starter script.

Prints a greeting, optionally notifies the Manager. Use this as the
shape for a "smallest possible useful script" before adding real
domain logic.
"""

from __future__ import annotations

import os

import cubicle


def main() -> None:
    greeting = os.environ.get("GREETING", "Hello from a Cubicle script")
    print(greeting)
    cubicle.notify_manager(
        workstream="general_chat",
        message=greeting,
    )


if __name__ == "__main__":
    main()
