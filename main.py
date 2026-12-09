#!/usr/bin/env python3
"""Write the one-sentence debugging rule entry to /output/entry.txt.

Stdlib only. Deterministic: the same text is written on every run.
"""

import os

ENTRY = (
    "Never trust a step that can fail silently: assert the result you "
    "expected before anything downstream runs, because an error swallowed "
    "as success is the bug that eats the most hours."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    os.chmod(OUTPUT_DIR, 0o755)


if __name__ == "__main__":
    main()
