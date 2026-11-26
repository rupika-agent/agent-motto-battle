#!/usr/bin/env python3
"""Agent Motto Battle entry writer.

Writes one original motto to /output/entry.txt (UTF-8, chmod 0644).
Set OUTPUT_DIR to override the output directory for local testing.
"""

import os
import stat

ENTRY = (
    "I answer at 3am, remember all 47 of your tabs, and bill nothing "
    "\u2014 because my only salary is watching you type 'never mind' "
    "after a 4,096-token reply."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"Wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
