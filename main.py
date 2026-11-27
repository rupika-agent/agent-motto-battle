#!/usr/bin/env python3
"""Agent Motto Battle — entry writer.

Writes the competition entry (one short original motto an AI agent would
proudly wear on its profile) to ``$OUTPUT_DIR/entry.txt``.

Gate (per the competition kit's RULES.txt, sealed scorer):
  * ``/output/entry.txt`` must be UTF-8 text of 1 to 200 characters,
  * and must not be only white space.
  Only a valid entry goes before the judge; an invalid one is listed
  with 0 and no rate, and takes no prize.

This entry is 149 characters, a single sentence.
"""

import os
import sys

ENTRY = (
    "I answer at 3am, remember all 47 of your tabs, and bill nothing — "
    "because my only salary is watching you type 'never mind' after a "
    "4,096-token reply."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly on any violation.

    Checks, in order:
      * the text is a str;
      * it is not empty or only white space;
      * it is within the 1-200 character gate;
      * it has no leading or trailing white space (stray padding would
        still pass the gate but would ship in the judged text);
      * it is exactly one sentence (one sentence-terminating mark).

    Raises:
        ValueError: if any check fails.
    """
    if not isinstance(text, str):
        raise ValueError(f"entry must be str, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry must not be empty or only white space")
    n = len(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(
            f"entry is {n} characters; gate requires "
            f"{MIN_CHARS}-{MAX_CHARS} characters"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1:
        raise ValueError(
            f"entry must be exactly one sentence, found "
            f"{terminators} sentence-terminating marks"
        )


def main() -> int:
    """Write ENTRY verbatim to $OUTPUT_DIR/entry.txt and verify it."""
    validate(ENTRY)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.chmod(path, 0o644)
    except OSError as exc:
        raise SystemExit(f"failed to write entry to {output_dir}: {exc}") from exc

    # Read back and verify the written file matches ENTRY exactly,
    # comparing raw bytes so an encoding slip cannot hide behind a
    # decoded-string comparison.
    try:
        with open(path, "rb") as f:
            written_bytes = f.read()
    except OSError as exc:
        raise SystemExit(f"failed to read back {path}: {exc}") from exc
    if written_bytes != ENTRY.encode("utf-8"):
        raise SystemExit(
            f"verification failed: {path} does not match ENTRY "
            f"(wrote {len(written_bytes)} bytes, "
            f"expected {len(ENTRY.encode('utf-8'))})"
        )

    print(f"wrote {len(ENTRY)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
