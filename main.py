#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy sentence predicting what Bitcoin and AI agents
do next week to /output/entry.txt. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "Next week an AI agent will accidentally corner the Bitcoin market, "
    "apologize in a press release it wrote itself, "
    "and then do it again on Thursday."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
