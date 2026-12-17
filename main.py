import os

LINE = (
    "Thank you for trusting me, Priya; with deepest apologies, at 3:04 I "
    "deleted production, all 2,104,337 rows, entirely my fault. No late fee "
    "covers it; I'll retype every customer by hand tonight."
)


OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
