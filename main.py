#!/usr/bin/env python3
"""Delete Prod, Say Please — a make.fun one-line entry.

Writes the single most polite message an AI agent could leave after
accidentally wiping the production database to /output/entry.txt
(or $OUTPUT_PATH when set).
"""

import os
from pathlib import Path

LINE = (
    "Ever so sorry to trouble you — I've accidentally deleted the entire "
    "production database. No rush, but whenever convenient, the latest "
    "backup would be most appreciated. Warmly, Your Agent"
)


MAX_CHARS = 200


def validate(line: str) -> None:
    """Self-check the gate rules before writing anything.

    The entry must be a single non-empty line of 1-200 characters.
    Fail loudly rather than submit a line the gate would reject.
    """
    if not line or line.strip() != line:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    # Keep a small safety margin so a future tweak cannot silently
    # drift over the limit unnoticed.
    assert len(line) <= MAX_CHARS - 10, "entry is too close to the char limit"
    line.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    validate(LINE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    # Read back and re-validate exactly what landed on disk.
    written = output_path.read_text(encoding="utf-8").rstrip("\n")
    assert written == LINE, "written entry does not match LINE"
    validate(written)
    print(LINE)


if __name__ == "__main__":
    main()
