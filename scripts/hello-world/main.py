"""Hello-world starter script.

Prints a greeting, optionally notifies the Manager, and demos the
Collections API. Use this as the shape for a "smallest possible
useful script" before adding real domain logic.
"""

from __future__ import annotations

import os

import cubicle


def demo_collections() -> None:
    """OPTIONAL: read/write the office's shared data tables.

    ``cubicle.collections`` reaches the office datastore through the
    local cbcl proxy: ``query`` / ``get`` / ``upsert`` / ``delete`` /
    ``count`` / ``import_csv`` (bulk CSV append — 2 MB / 5000-row
    caps). Every failure raises ``cubicle.CollectionsError`` with a
    teaching ``.message`` and an HTTP-ish ``.status``.
    """
    # Guarded: older cbcl daemons don't inject the collections token —
    # skip gracefully instead of failing the whole script.
    if not os.environ.get("CUBICLE_COLLECTIONS_TOKEN"):
        print(
            "collections demo skipped: CUBICLE_COLLECTIONS_TOKEN is "
            "not set (older cbcl daemon)"
        )
        return
    try:
        # Read the first page of a collection's rows:
        page = cubicle.collections.query("leads", limit=5)
        print(f"leads: {page['total']} row(s)")
        # Write one row (validated against the collection's schema):
        #   cubicle.collections.upsert("leads", {"company": "Acme"})
        # Bulk-append CSV text (header row = schema field names):
        #   cubicle.collections.import_csv("leads", csv_text)
    except cubicle.CollectionsError as exc:
        # 404 = the office has no "leads" collection — a skip for a
        # demo, not a failure.
        print(f"collections demo skipped: {exc.message}")


def main() -> None:
    greeting = os.environ.get("GREETING", "Hello from a Cubicle script")
    print(greeting)
    cubicle.notify_manager(
        workstream="general_chat",
        message=greeting,
    )
    demo_collections()


if __name__ == "__main__":
    main()
