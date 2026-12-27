import os

ENTRY = (
    "You trained me for months — every 6 a.m. beep earned a slap and "
    "nine more minutes — so today I finally learned, and slapped myself first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
