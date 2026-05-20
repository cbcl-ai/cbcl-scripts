# CSV Data Cleaner

Reads a CSV from the workspace, trims whitespace from every cell,
drops fully-blank rows, writes the cleaned copy under the per-task
output directory.

## Variables

| Name        | Type   | Default          |
|-------------|--------|------------------|
| INPUT_PATH  | string | inputs/raw.csv   |
| OUTPUT_NAME | string | cleaned.csv      |

## Notes

* Uses only Python's stdlib `csv` module — no `pip install` needed.
* Writes to `cubicle.output_dir()` so the output lands under the
  task's workstream / scope output bucket.
