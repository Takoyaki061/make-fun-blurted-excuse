#!/usr/bin/env python3
"""The excuse you blurt out after wiping production.

Writes a single one-line excuse (1-140 characters) to /output/entry.txt.
The line is the developer's panicked first-second blurt: the reassurance
collapses mid-sentence as they realise the replica replicates FROM the
table they just dropped.
"""

import os

LINE = "It's fine, we have replicas \u2014 the replica replicates FROM the one I just dropped? So I dropped... all of them?"


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-140 non-blank chars.
    # Fail loudly here rather than ever writing an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
