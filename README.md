# cbcl-scripts

Public, Cubicle-curated catalog of starter scripts for the Cubicle
platform. The platform's **Browse marketplace** dialog (Scripts page
→ "+" → "Browse marketplace…") installs templates from here directly
into an office's workspace.

* Sister CLI repo: [`github.com/cbcl-ai/cbcl-cli`](https://github.com/cbcl-ai/cbcl-cli)
* Platform repo: private — see your Cubicle admin.

## What's in a script template

Every entry under [`scripts/`](scripts/) is a self-contained mini-project
the Cubicle Runner can execute inside an office's Docker container.
The platform reads each subfolder verbatim at install time. A template
ships four files:

| File | Purpose |
|---|---|
| `script.yaml` | Manifest: description, entry point, runtime, declared variables, pip dependencies. |
| `main.py` | Entry point. Reads variables from `os.environ`, does the work, calls `cubicle.notify_manager(...)` when relevant. |
| `requirements.txt` | Pinned pip specs. Empty for stdlib-only scripts. |
| `README.md` | Human docs: what the script does, variable table, setup notes. |

The platform **injects** the `lib/cubicle/` SDK and `lib/__init__.py`
at install time — scripts should not vendor them. Use `import cubicle`
in `main.py`; the platform handles the rest.

If a script needs its own helper modules, drop them under
`scripts/<name>/lib/` (any subdir name other than `cubicle/`). They
will be copied as-is.

## Catalog

| Template | Category | Estimated runtime | Office secrets |
|---|---|---|---|
| [`hello-world`](scripts/hello-world/) | Getting Started | <1m | none |
| [`csv-data-cleaner`](scripts/csv-data-cleaner/) | Data Processing | <5m | none |
| [`web-summariser`](scripts/web-summariser/) | Integrations | <2m | `OPENAI_API_KEY` |
| [`slack-notify`](scripts/slack-notify/) | Communication | <1m | `SLACK_BOT_TOKEN` |

## How the platform fetches

Each template is referenced from the platform's catalog
(`backend/app/scripts/script_templates.py`) via a `github_url` of the
form:

```
https://github.com/cbcl-ai/cbcl-scripts/tree/main/scripts/<name>
```

At install time:

1. The platform parses the URL, calls the GitHub tree API once
   (`api.github.com/repos/cbcl-ai/cbcl-scripts/git/trees/main?recursive=1`),
   filters entries under the template's subfolder.
2. Each file is fetched from `raw.githubusercontent.com` with a per-file
   256 KB cap and a 50-file-per-template cap.
3. Files are cached in-memory for 24h to avoid hammering the
   unauthenticated rate limit (60 req/h).
4. The SDK + `lib/__init__.py` are injected by the platform after the
   fetch — author files always win for everything else.
5. On any fetch failure (rate limit, 404, network), the platform falls
   back to its bundled `default_files` copy of this template, so an
   install never fails because GitHub is unreachable.

This means: a change pushed to `main` here lands in new installs after
the 24h cache expires (or after a backend restart), and the bundled
copy in the platform repo is the safety net.

## Adding a template

1. Create `scripts/<slug>/` with the four required files.
2. Variable names in `script.yaml` MUST be UPPER_SNAKE_CASE.
3. Mark credential variables `is_secret: true` and recommend an Office
   Secret name in their `description` field.
4. NEVER hardcode credentials or write to a `.secrets.json` file. The
   platform binds variables to Office Secrets at run time.
5. Submit a PR. The platform team mirrors the entry into the bundled
   catalog (`script_templates.py`) so it appears in **Browse marketplace**
   for every office.

## Manifest schema (`script.yaml`)

```yaml
description: "One sentence: what does the script do?"
entry_point: main.py              # default; lib/cli/run.py also OK
runtime: python3.12               # required, fixed for now
callback_manager: true            # UI hint; set false if no cubicle.notify_manager call

variables:
  - name: SEARCH_QUERY            # UPPER_SNAKE_CASE
    type: string                  # string | number | boolean
    description: "Human-readable explanation."
    default: ""                   # optional; omit for "no default"
  - name: API_KEY
    type: string
    is_secret: true               # masked in UI; user binds to Office Secret
    description: "Service API key. Bind to Office Secret SERVICE_API_KEY."

dependencies:
  - requests>=2.31,<3.0
  - tenacity>=8.0
```

**Reserved names** the Runner injects (declaring one as a variable is
rejected): `PYTHONPATH`, `CUBICLE_SCRIPT_DIR`, `CUBICLE_SCRIPT_NAME`,
`CUBICLE_EXECUTION_ID`, `CUBICLE_TASK_ID`, `CUBICLE_OUTPUT_DIR`.

## Running manually (outside the platform)

The SDK lives in your office container at `/workspace/.scripts/<name>/lib/cubicle/`
once the platform installs the script. To run a script from a local
clone of this repo outside the platform, copy the SDK source from the
Cubicle communicator package (`cubicle.communicator.scripts.templates.cubicle_helper`)
into `lib/cubicle/__init__.py` and set these env vars:

```bash
export CUBICLE_SCRIPT_DIR=$(pwd)/scripts/hello-world
export CUBICLE_SCRIPT_NAME=hello-world
export CUBICLE_EXECUTION_ID=manual-test
export PYTHONPATH=$CUBICLE_SCRIPT_DIR:$CUBICLE_SCRIPT_DIR/lib
python scripts/hello-world/main.py
```

This is for SDK / template development only — normal users install
through the platform's Browse marketplace dialog.

## License

MIT. See [LICENSE](LICENSE).
