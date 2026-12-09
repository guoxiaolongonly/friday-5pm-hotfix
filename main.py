import os

LINE = (
    "fix: stop checkout double-charging cards; shipping Friday 5 PM "
    "because Monday was too late"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
