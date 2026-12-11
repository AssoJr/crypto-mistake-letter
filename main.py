#!/usr/bin/env python3
"""Letter after a first crypto mistake: short letter, <=700 chars."""
from pathlib import Path

# Final, benchmarked against "tuition, not a verdict" clichés: the exact
# refresh-the-hash ritual, the one rule that stops a second loss tonight,
# and a concrete tomorrow ritual. Warm, plain, under the 700 cap.
LETTER = (
    "Hey. I know that loop: refresh the transaction hash, stomach drops, "
    "refresh again like the blockchain might change its mind. It won't, "
    "and that doesn't make you stupid, just new. One rule tonight: never "
    "send a second transaction to rescue the first while your hands are "
    "shaking; that's how one mistake becomes two. Screenshot everything, "
    "close the app, eat something, sleep. Tomorrow we look together, and "
    "from now on a tiny test send goes first, every single time. Keep the "
    "lesson, drop the shame. I'm not going anywhere."
)
GATE_MAX = 700


def main() -> None:
    assert len(LETTER) <= GATE_MAX, f"{len(LETTER)} > {GATE_MAX}"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LETTER + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LETTER)


if __name__ == "__main__":
    main()
