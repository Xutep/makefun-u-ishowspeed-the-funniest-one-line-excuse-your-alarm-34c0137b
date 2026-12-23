import os

LINE = (
    "I hit snooze on myself at 6:59, dreamed I woke you like a hero, "
    "and only came to when your boss's call did my job better."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
