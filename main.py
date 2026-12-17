import os

LINE = (
    "Please accept my two weeks' notice: the baby gets fed at 3 a.m. "
    "without screaming first, and I know favoritism when I see it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
