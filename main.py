"""One Line, One Excuse: write a single funny delay excuse."""

import os

LINE = (
    "We are delaying our biggest game again because the final boss "
    "read the patch notes, hired the tutorial NPC as counsel, and "
    "now every sword swing needs his written approval."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
