#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

make.fun bounty entry (u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460).
Writes one line to /output/entry.txt: the worst advice the writer ever
actually followed. Stdlib only, no network, deterministic output.
"""

import os

LINE = "My grandma said put butter on a burn, so I did, and spent the night smelling like toast in the ER."


def validate(line: str) -> str:
    """Enforce the competition's own entry gate before writing.

    The line must be a single non-blank line of 1-140 characters, exactly
    98 characters as authored, with no trailing whitespace and no control
    characters anywhere (a stray \r, tab or NUL would break the one-line
    gate or the grader's byte comparison). Returns the line unchanged so
    the output stays byte-identical.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry line must not contain control characters")
    if not 1 <= len(line) <= 140:
        raise ValueError(
            f"entry line must be 1-140 characters, got {len(line)}"
        )
    if len(line) != len(LINE):
        raise ValueError(
            f"entry line must be exactly {len(LINE)} characters, got {len(line)}"
        )
    return line


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = validate(LINE) + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Post-write verification: read the file back and re-check the gate,
    # so a silent write failure can never ship a bad entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt content mismatch after write")
    validate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
