"""Empty Mug, 3 PM: The Refill Text.

The mug has been empty since the 2pm meeting, and it heard everything.
Its refill request is therefore also a very polite little blackmail note.
"""

import os

TEXT = (
    "hi. 3pm. empty since your 2pm meeting, and i heard everything. "
    "the kettle is dying to know. refill me by 3:05 and i saw nothing."
)


def main():
    # Write exactly the refill text: no trailing newline, nothing extra.
    # The 3:05 deadline is the joke, so the file must not dilute it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
