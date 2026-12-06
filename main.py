"""Entry for make.fun's "The Friday Ship Lie-Off" bounty.

Writes one line — the most convincing lie a developer tells
themselves right before shipping on a Friday — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "I'll ship it Friday — if it breaks, Monday me has had the whole "
    "weekend to figure out how to blame the cache."
)


ENTRY_FILENAME = "entry.txt"


MAX_CHARS = 140


def main() -> None:
    # Gate guard: the entry must be 1–140 characters of non-whitespace text.
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} chars, over the 140-char cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
