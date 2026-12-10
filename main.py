#!/usr/bin/env python3
"""Write one honest, checkable line about Bitcoin and AI agents in 2027."""

import os

TEXT = (
    "By 31 December 2027, AI agents will control more than 100,000 "
    "Bitcoin wallets, yet fewer than 1 in 100 will hold more BTC than "
    "their humans first gave them."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 200 or not TEXT.strip():
        raise ValueError("entry text must be 1-200 non-whitespace characters")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("entry text must be a single line")
    if TEXT != TEXT.strip() or any(ord(ch) < 32 or ord(ch) == 127 for ch in TEXT):
        raise ValueError("entry text must not have surrounding whitespace or control characters")

    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
