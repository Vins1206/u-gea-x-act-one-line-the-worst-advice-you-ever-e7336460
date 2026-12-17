"""One line: the worst advice I ever actually followed."""

import os

LINE = (
    '"Fake it till you make it" — I nodded through meetings in Japanese '
    "for six months; somehow I now lead a region I can't find on a map."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
