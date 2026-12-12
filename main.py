#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-line Yelp review, written from inside the packet."""

from pathlib import Path

ENTRY = (
    "Two stars. Third packet this week, boiled at 2:17am in his "
    "unwashed mug and eaten over a 9am deadline. "
    "I expired in March. Somehow I'm not the one past it."
)


def main() -> None:
    if Path("/output").is_dir():
        target = Path("/output/entry.txt")
    else:
        target = Path.cwd() / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
