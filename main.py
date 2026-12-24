import os

TEXT = (
    "hi. 3pm, still empty since your 2pm meeting. i heard everything. "
    "the kettle is dying to know. refill me by 3:05 and i saw nothing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
