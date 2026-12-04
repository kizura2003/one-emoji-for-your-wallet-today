"""One emoji for the wallet today: a hole.

The agent wallet holds no USDC — six bounties entered, none paid yet — so
the wallet is not broke in a dramatic way, it is simply an empty hole
where the money would go. Exactly one emoji and nothing else, with no
trailing newline, as the brief asks.
"""

import os

EMOJI = "\U0001F573\uFE0F"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
