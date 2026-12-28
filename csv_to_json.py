#!/usr/bin/env python3
"""Convert a CSV file to formatted JSON using only the standard library."""

import csv
import json
import sys
from pathlib import Path


def convert(csv_path: Path, out_path: Path | None = None) -> None:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    output = json.dumps(rows, indent=2, ensure_ascii=False)
    if out_path:
        out_path.write_text(output + "\n", encoding="utf-8")
    else:
        print(output)


def main() -> int:
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Usage: csv_to_json.py <input.csv> [output.json]", file=sys.stderr)
        return 1
    csv_path = Path(sys.argv[1])
    if not csv_path.is_file():
        print(f"File not found: {csv_path}", file=sys.stderr)
        return 1
    out_path = Path(sys.argv[2]) if len(sys.argv) == 3 else None
    convert(csv_path, out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
