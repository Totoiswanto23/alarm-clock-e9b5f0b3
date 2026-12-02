"""The Alarm Clock's Funniest Excuse.

One line, spoken by the alarm clock itself: the excuse it gives its
owner for failing to wake them up. Writes the line to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = "You hit snooze so hard I filed for workers' comp and took the morning off."


def main() -> None:
    # The gate counts every character in /output/entry.txt, so the file
    # holds the line alone: no trailing newline, no extra whitespace.
    assert 1 <= len(EXCUSE) <= 100, f"entry is {len(EXCUSE)} chars, must be 1-100"
    assert "\n" not in EXCUSE and EXCUSE == EXCUSE.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
