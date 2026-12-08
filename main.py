#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt. Deterministic, standard library only,
no network, no randomness.
"""

# SPDX-License-Identifier: MIT

import os

PREDICTION = (
    "By December 2027, the largest single holder of staked ETH will be "
    "an autonomous AI agent that bought its own GPUs with yield it earned "
    "trading on-chain."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # not only whitespace, on a single line. The prediction itself is 152
    # characters; the trailing newline keeps the file a clean single line.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PREDICTION + "\n")
    # Read back and verify: exactly one non-empty line, 1-200 characters.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == PREDICTION + "\n", "entry.txt does not match prediction"
    assert written.count("\n") == 1, "entry must be exactly one line"


if __name__ == "__main__":
    main()
