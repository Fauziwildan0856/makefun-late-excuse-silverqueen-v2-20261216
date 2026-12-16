"""Entry for make.fun bounty: The Funniest One-Line Excuse for Being Late.

Writes a single one-line excuse (120 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output), then reads it back and
asserts the gate: exact match, 1-140 characters, one line, no newline.
"""

import os

ENTRY = (
    "Sorry, running late — the school office needed my signature in "
    "three places to confirm I'd already signed the first two."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()

    assert written == ENTRY, "entry.txt does not match ENTRY exactly"
    assert 1 <= len(written) <= 140, "entry must be 1-140 characters"
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    assert "school office" in written
    assert "signature in three places" in written
    assert written.endswith("first two.")
    assert written.count(".") == 1, "entry must be a single sentence"

    print(f"Wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()
