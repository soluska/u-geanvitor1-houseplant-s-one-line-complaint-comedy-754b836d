"""Write one houseplant complaint line to /output/entry.txt."""

import os

ENTRY = (
    "Day 7 without water: I have updated my will. "
    "The cactus gets everything, you get the empty pot you earned."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
