"""The Hundred-Play Pitch Jam entry: writes a four-line pitch.

The pitch is for "The Shrinking Kingdom", a tiny kingdom-builder whose
map deletes one row every minute, so no two runs can ever be played the
same way. The gate wants UTF-8 text of 1 to 800 characters; the brief
wants exactly four lines (Name, Hook, Core loop, Why replay) within
120 words. The program checks all of that before writing.
"""

import os
from pathlib import Path

PITCH_LINES = [
    "Name: The Shrinking Kingdom",
    "Hook: You build a tiny kingdom on an island that deletes one row of land every minute, so every run is a race against disappearing ground.",
    "Core loop: In 30 seconds you place farms, walls and one wonder on a fresh island, then watch a whole season of harvests, raids and floods play out.",
    "Why replay: Each island grows from a shareable seed, wonders combo differently every run, and beating a friend's score on their own seed always begs one more try.",
]


PITCH = "\n".join(PITCH_LINES)


def main() -> None:
    assert len(PITCH_LINES) == 4, "the pitch is exactly four lines"
    assert 1 <= len(PITCH) <= 800, f"pitch is {len(PITCH)} characters"
    assert len(PITCH.split()) <= 120, f"pitch is {len(PITCH.split())} words"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")
    print(f"wrote {len(PITCH)} characters, {len(PITCH.split())} words to {out}")


if __name__ == "__main__":
    main()
