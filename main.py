"""Write the wallet's one-line Yelp review of its owner's spending."""

import os
from pathlib import Path

LINE = (
    "2 stars: I'm stuffed with 7 expired coupons, he pays $23.99/month "
    "for Calm he rage-quit, then bought 2 airport Toblerones like rent "
    "wasn't due Friday—loving owner, catastrophic CFO."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
