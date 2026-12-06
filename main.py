#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) about how chaotic
the 2027 economic crisis will be to /output/entry.txt, then re-reads the
file to verify the write, exactly as the grader will read it.
"""

import os

FORECAST = (
    "March 2027: your card is declined at the till, and the cashier "
    "doesn't even look up \u2014 she's heard that beep forty times today."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORECAST
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"forecast is {len(text)} chars, must be 1-140")
    if "\n" in text or "\r" in text:
        raise SystemExit("forecast must be a single line, no embedded newlines")
    if text.strip() != text or not text.strip():
        raise SystemExit("forecast must be a single non-blank line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("verification failed: entry.txt differs from forecast")
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
