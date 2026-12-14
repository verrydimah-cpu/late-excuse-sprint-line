"""Print a one-line late excuse."""

import os

LINE = (
    "Sorry I'm late — a goose blocked the park gate demanding a toll, "
    "and I only had exact emotional change."
)


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
