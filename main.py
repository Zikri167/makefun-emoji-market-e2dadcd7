"""One Emoji for the Market Today.

Writes a single emoji that reads today's market at a glance.
"""

import os

MARKET_EMOJI = "🦀"

# Candidates weighed for today's tape, and why each one lost:
CANDIDATES_CONSIDERED = [
    ("📈", "generic up-arrow; no texture, could fit any green day"),
    ("🚀", "moon hype; promises a breakout the chop never delivers"),
    ("🐂", "bull mascot; needs a real trend to land, today has none"),
    ("🐻", "bear mascot; same problem, opposite costume"),
    ("🎢", "says wild swings, but today is a tight sideways grind"),
    ("🦀", "winner: sideways by anatomy, funny, readable in a blink"),
]


def main():
    # Crab walks sideways: range-bound chop with no breakout,
    # so the sharpest one-glance read today is sideways, not up or down.
    emoji = MARKET_EMOJI
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as out:
        out.write(emoji)


if __name__ == "__main__":
    main()
