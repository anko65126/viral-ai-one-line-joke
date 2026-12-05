"""Viral AI One-Line Jokes — entry program.

One original one-line joke, at most 280 characters. My AI assistant
finished my resignation letter in 0.4 seconds, then offered to CC my
houseplants, since they were the only coworkers who ever listened to
me. The program writes exactly that line to /output/entry.txt. Pass
a path as the first argument to write somewhere else instead, which
is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "My AI assistant finished my resignation letter in 0.4 seconds, "
    "then offered to CC my houseplants, since they were the only "
    "coworkers who ever listened to me."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 157 characters, inside the 1-280 character gate. The line is one
# sentence in the first person: the 0.4-second resignation letter is
# the setup, the CC to the houseplants is the punchline, and the
# houseplants are the only coworkers who ever listened.


def build_entry() -> str:
    """Return the entry line, enforcing the character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-280")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    if len(written.rstrip("\n")) != len(line):
        raise ValueError("written length differs from entry length")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
