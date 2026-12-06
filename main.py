#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line about the entrant's own Wi-Fi to
/output/entry.txt. One line, at most 180 characters, per the gate.
"""

import os

LINE = (
    "My Wi-Fi shows full bars, drops mid-sentence, then blames the "
    "microwave \u2014 the only thing it connects to reliably is my disappointment."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
