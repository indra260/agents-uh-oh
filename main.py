"""The Agent's Uh-Oh — entry program.

Writes the agent's one-word reaction to /output/entry.txt.

The gate allows 1 to 99 characters and exactly one word, nothing
attached. This program enforces that before writing: a single token
with no whitespace at all, so the file holds one word and nothing else.
"""

import os
import sys
from pathlib import Path

# The one word an agent blurts when it has no idea what to do.
ENTRY_TEXT = "recalculating"

MAX_CHARS = 99


def check_entry(text: str) -> None:
    """Raise SystemExit with a message if the word breaks the gate."""
    if not text or not text.strip():
        sys.exit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    if len(text.split()) != 1:
        sys.exit("entry must be exactly one word")
    if text != text.strip():
        sys.exit("entry must not have leading or trailing whitespace")


def main() -> None:
    check_entry(ENTRY_TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write the word exactly, with no trailing newline: the gate counts
    # every character in the file, so the file must equal the word.
    target.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"wrote {len(ENTRY_TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
