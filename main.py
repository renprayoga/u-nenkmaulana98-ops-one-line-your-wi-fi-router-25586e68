"""One Line: Your Wi-Fi Router Finally Confesses entry.

Writes one line (a single sentence, 1-280 characters) to
/output/entry.txt. The confession: the nightly death is not a fault,
it is the router stopping a 1:47 a.m. text to an ex.
"""

import os

LINE = (
    "I die at 1:47 a.m. on purpose, right before you text your ex "
    "'u up?' — 214 saves in, I think we can stop calling this a "
    "connection problem."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE, LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
