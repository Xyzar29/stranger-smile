"""One sentence that makes a stranger smile.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "You have the exact smile of someone whose coffee order the barista "
    "remembers \u2014 and honestly, the rest of us are just standing here "
    "hoping some of that luck rubs off before noon."
)


def main() -> None:
    # Self-check the competition gate: one sentence, 1-280 chars.
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars, gate is 1-280"
    assert LINE.count(".") >= 1, "entry must be a sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
