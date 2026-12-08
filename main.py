#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry for make.fun.

Writes one line, spoken by a CAPTCHA challenge to the human proving
they are not a robot, to /output/entry.txt. Standard library only,
deterministic, no network.
"""

import os

ENTRY = "Please select all the bicycles. There are no bicycles. There never were. I just wanted to watch you look."
# The joke: the challenge invents an object that was never in the grid,
# then admits it only wanted to watch the human hunt for it. Fake
# politeness up front, smug confession at the end, all in the machine's
# own voice.

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
