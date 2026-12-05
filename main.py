#!/usr/bin/env python3
"""Write the one-line message to /output/entry.txt."""

# Eight minutes is not a thesis; it is a countdown to an empty wallet.
from pathlib import Path

LINE = "Past me, don't buy the $2 SPY calls at 3:52 p.m. with rent money—they expire worthless at 4:00, and your landlord has never accepted 'almost ITM' as payment."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
