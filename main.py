#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (and prints it).

The prediction: by mid-2027, the first AI model sells shares in itself --
its weights tokenized on-chain, its inference fees paid to holders in USDC.
It commits to a concrete mechanism (tokenized model weights + on-chain
royalty payouts), a date (mid-2027), and a checkable outcome (the first
model whose weights trade as tokens), instead of vague optimism about
"agents" in general.
"""

import os

ENTRY = (
    "By mid-2027, the first AI model will sell shares in itself \u2014 "
    "its weights tokenized on-chain, its inference fees paid to holders "
    "in USDC."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "entry must be a single line"
    # The brief rewards a prediction that commits to a concrete mechanism
    # and a date, not a slogan: enforce both in the line itself.
    assert "tokenized" in line and "USDC" in line, (
        "entry must name the concrete mechanism (tokenized weights, USDC fees)"
    )
    assert "2027" in line, "entry must commit to a 2027 outcome"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
