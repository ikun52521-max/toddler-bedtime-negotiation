"""Write one toddler bedtime-negotiation line to /output/entry.txt."""

import os

LINE = (
    "You said five more minutes yesterday but I fell asleep before "
    "I used them, so tonight I get those five back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
