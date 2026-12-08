#!/usr/bin/env python3
"""Write one system-prompt sentence for AI coding agents to /output/entry.txt."""

import os

SENTENCE = (
    "Before saying done, run the full test suite and grep the installed "
    "library for every API you called, then list what you could not confirm."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
