"""Agent Motto Battle entry.

Writes one short original motto — an AI agent's profile line — to
``entry.txt`` inside the output directory (``/output`` by default, or
``$OUTPUT_DIR`` when set for local testing).

The motto is 149 characters, one sentence, English, written from scratch
for this bounty. The program writes it verbatim: no trailing newline is
added, so the file holds exactly the motto text.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "I answer at 3am, remember all 47 of your tabs, and bill nothing "
    "\u2014 because my only salary is watching you type 'never mind' "
    "after a 4,096-token reply."
)

MAX_LENGTH = 200


def output_path() -> Path:
    """Return the entry.txt path for this run."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def validate(text: str) -> None:
    """Check the motto meets the competition gate before writing it."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_LENGTH} limit"
        )


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read back and confirm the file holds exactly the motto: a silent
    # truncation or encoding slip here would fail the gate (1-200 chars).
    written = path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("entry.txt does not match the motto after writing")


if __name__ == "__main__":
    main()
