#!/usr/bin/env python3
# Writes one original Wi-Fi password joke line to entry.txt.
"""Wi-Fi Password Punchline Sprint entry.

Writes one original line of comedy about Wi-Fi passwords to the
output file the make.fun gate reads.
"""

import os
from pathlib import Path

# The entry line, authored for this bounty. One sentence of setup,
# then the turn: the password did its job a little too well.
# The punchline below is the original entry text for this bounty.
ENTRY_LINE = (
    "I changed the Wi-Fi password to something unguessable. "
    "It worked \u2014 I've been locked out of my own internet for a week."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
