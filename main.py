"""Grandma's Funniest One-Liner — one-line text entry."""

import os

ENTRY = (
    "Sweetheart, your cousin got engaged, so I lit a candle, made soup, "
    "and told the church group you're available."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120  # gate: 1-120 characters
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
