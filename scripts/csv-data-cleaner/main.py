"""CSV data-cleaning starter script.

Reads INPUT_PATH (workspace-relative), strips whitespace from every
field, drops fully-blank rows, writes the result to
``{CUBICLE_OUTPUT_DIR}/{OUTPUT_NAME}``. Uses only the stdlib so the
script runs without any pip install on first launch.
"""

from __future__ import annotations

import csv
import os
from pathlib import Path

import cubicle


def main() -> None:
    input_rel = os.environ["INPUT_PATH"]
    output_name = os.environ.get("OUTPUT_NAME", "cleaned.csv")

    src = Path("/workspace") / input_rel
    if not src.is_file():
        raise FileNotFoundError(
            f"Input CSV not found at {src}. Place the file under "
            f"/workspace/{input_rel} or update the INPUT_PATH variable."
        )

    out_dir = Path(cubicle.output_dir())
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / output_name

    kept = 0
    dropped = 0
    with src.open(newline="", encoding="utf-8") as fin, dest.open(
        "w", newline="", encoding="utf-8",
    ) as fout:
        reader = csv.reader(fin)
        writer = csv.writer(fout)
        for row in reader:
            stripped = [cell.strip() for cell in row]
            if any(cell for cell in stripped):
                writer.writerow(stripped)
                kept += 1
            else:
                dropped += 1

    cubicle.notify_manager(
        workstream="general_chat",
        message=(
            f"CSV cleaned: kept {kept} rows, dropped {dropped} blanks. "
            f"Output at {dest.relative_to('/workspace')}."
        ),
        attachments=[str(dest.relative_to("/workspace"))],
    )


if __name__ == "__main__":
    main()
