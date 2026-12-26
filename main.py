"""Write one ~100-word monologue for a fantasy villain who is just very tired.

Candidate selection: I drafted ten openings (see build-log.md) and kept the
one where the exhaustion shows in the rhythm itself -- a grand title that
loses its thread, threats abandoned mid-sentence for practical objections,
and small resignations (open gates, a sleeping dragon, a unionized staff)
instead of the villain ever announcing that he is tired. The dry turn
"nobody warned me I'd have to run it" carries the joke; the closing
concession to the minions lands the weariness without mourning.
"""

import os
import sys

ENTRY = (
    "Heroes of the Dawn, I am Malachar, Scourge of the Nine Kingdoms, "
    "Keeper of the Ashen Throne, and — sorry. Where was I? Doom. Yes. "
    "I conquered the world; nobody warned me I'd have to run it. "
    "Your kingdoms will burn, your banners will — actually, banners take "
    "forever. Damp wool. Everything in this castle is damp. Look, the "
    "prophecy says one of you kills me at sunrise. Sunrise is in six "
    "hours. So: gates open, dragon asleep, cursed sword by the door. "
    "Do be quick about it. And quiet. The minions have unionized, "
    "and frankly, they have a point."
)


def check(text):
    """Gate guard: 1..800 characters, not only whitespace, one paragraph."""
    if not text.strip():
        return False
    if len(text) > 800:
        return False
    if "\n" in text:
        return False
    return True


def main():
    if not check(ENTRY):
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
