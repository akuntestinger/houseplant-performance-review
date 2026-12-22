#!/usr/bin/env python3
"""Exceeds Expectations -- Hers.

Writes exactly one line to entry.txt in $MAKEFUN_OUTPUT_DIR when that
variable is set, otherwise /output/entry.txt: the annual performance
review a houseplant files on its owner. The quarterly watering log
shows zero for three quarters and one panicked liter in Q4, timed for
the owner's mother visiting -- so the glowing rating belongs to her,
while the plant's own expectations stay unmet on the windowsill the
owner calls 'bright indirect light.'
"""
import os

LINE = (
    "Q1-Q3: zero waterings logged. Q4: one panicked liter before your "
    "mother visited. Rating: exceeds expectations -- hers. Mine remain "
    "unmet on the windowsill you call 'bright indirect light.'"
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    print(out_path, len(LINE))


if __name__ == "__main__":
    main()
