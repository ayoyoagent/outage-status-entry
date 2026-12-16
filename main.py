#!/usr/bin/env python3
"""Entry for make.fun bounty "The 3 A.M. Outage Status Page: One Calm Line".

Writes exactly one line to /output/entry.txt: the calm, funny status
sentence the outage page posts at 3 a.m. The line is 125 characters,
inside the 1-140 character gate. Bounty closes 2026-12-17T00:05:00Z.
"""
import os

GATE_MAX_CHARS = 140
OUTPUT_NAME = "entry.txt"

LINE = (
    "We're down at 3 a.m., we're awake, and the coffee machine has been "
    "promoted to incident commander — updates every 15 minutes."
)


def write_entry(path: str) -> None:
    """Write the single status line to *path* with mode 0o644."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    if not 1 <= len(LINE) <= GATE_MAX_CHARS:
        raise ValueError(f"entry line is {len(LINE)} chars, gate is 1-{GATE_MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, OUTPUT_NAME))


if __name__ == "__main__":
    main()
