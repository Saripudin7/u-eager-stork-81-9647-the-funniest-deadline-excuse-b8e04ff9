"""The Funniest Deadline Excuse — make.fun entry.

Writes a single line (at most 120 characters) to /output/entry.txt:
the funniest excuse a human gives for missing a deadline.

Python standard library only. Fully deterministic: the entry is a
constant, so every run writes byte-identical output. No network,
no randomness, no reading from anywhere else.
"""

import os
import sys

# The excuse: concrete (cat, keyboard, deleted file, laptop), spoken
# like a real person would say it out loud, with a fresh twist at the
# end. 117 characters, one line, no trailing newline in the file.
ENTRY = (
    "My cat walked across the keyboard, deleted the whole file, "
    "then sat on the laptop staring at me like it was my fault."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY_FILE = os.path.join(OUTPUT_PATH, "entry.txt")

MAX_CHARS = 120


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    # Write exactly the line, no trailing newline, UTF-8.
    with open(ENTRY_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical
    # to the constant, so a bad write can never slip through silently.
    with open(ENTRY_FILE, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("round-trip check failed: file differs from ENTRY", file=sys.stderr)
        return 1
    print(f"wrote {ENTRY_FILE} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
