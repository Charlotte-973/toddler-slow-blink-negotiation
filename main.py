#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry.

Candidates drafted and dueled on toddler voice, one-read joke,
freshness, and staying one line:
- teddy/moon goodnight (sweet, joke soft)
- broccoli tree lonely (fresh, but stock vegetable refusal)
- bear in the book didn't finish his soup (vivid, slightly long setup)
- feet need a goodnight hug from the floor (fresh, strong runner-up)
- peas rolling away from being eaten (visual, stock peas)
- shadow gets scared in the dark (sweet, less of a negotiation)
- eyes practicing slow blinks (toddler logic inversion: the proof of
  tiredness reframed as a skill being practiced — winner)
"""

import os

# Revised after first write/test: dropped the repeated "slow" and the
# weak "okay?" tail, and tied the excuse directly to the negotiation
# ask — one more story, framed as the parent getting to watch the
# slow-blink practice. Tighter rhythm, joke lands in one read.
LINE = (
    "I'm not tired, Mama, my eyes are just practicing slow blinks. "
    "One more story so you can watch."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
