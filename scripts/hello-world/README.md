# Hello World

The smallest possible Cubicle script. Reads `GREETING` from the
environment, prints it, and notifies the Manager.

## Variables

| Name     | Type   | Default                          |
|----------|--------|----------------------------------|
| GREETING | string | "Hello from a Cubicle script"    |

## Collections (optional)

`cubicle.collections` gives scripts read/write access to the office's
shared data tables: `query`, `get`, `upsert`, `delete`, `count`, and
`import_csv` (bulk CSV append — 2 MB / 5000-row caps apply). The demo
in `main.py` is guarded: it skips with a printed note when
`CUBICLE_COLLECTIONS_TOKEN` is absent (older cbcl daemons don't inject
it) and treats a missing demo collection as a skip, not a failure.
Every call raises `cubicle.CollectionsError` on failure, carrying a
teaching `.message` and an HTTP-ish `.status`.

## Adapting

Replace `main()` with the actual work. Add helpers under `lib/`.
Pin third-party packages in `requirements.txt`.
