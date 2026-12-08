#!/usr/bin/env python3
"""Write one original office one-liner to /output/entry.txt.

Pure standard library. Deterministic: the same text every run.
"""

import os

JOKE = (
    "Told my boss I'm 90% done with the report. "
    "The remaining 10% is figuring out what the report is actually about."
)


def main() -> None:
    # Gate: the entry must be 1-280 characters of non-whitespace text.
    assert 1 <= len(JOKE) <= 280 and JOKE.strip(), "entry out of gate bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    # Mode the file itself (never the /output directory).
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
