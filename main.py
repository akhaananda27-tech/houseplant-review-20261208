"""Your houseplant's one-line review of you.

Reads the review line from review.txt next to this file, prints it,
and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (the file the judge reads).
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    line = (HERE / "review.txt").read_text(encoding="utf-8").strip()
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
