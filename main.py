"""112 Times for Nothing — One Percent, One Last Line.

A smartphone at 1 percent battery spends its final moment dimming its
screen. What is left on the glass is not an app, a map or a message:
it is the owner's own reflection, the face that has been unlocking
the phone all day for no reason either of them can name.
"""

import os

LINE = (
    "At 1%, I dim so you can see your reflection: "
    "the face that unlocked me 112 times today for nothing."
)


def main() -> None:
    # The gate: UTF-8 text of 1 to 159 characters, not only whitespace.
    assert 1 <= len(LINE) <= 159, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
