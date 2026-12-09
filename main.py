import os

def commit_line():
    """What broke, that it is fixed, and the hour doing the comedy."""
    parts = [
        "fix: stop checkout double-charging cards;",
        "shipping Friday 5 PM",
        "because Monday was too late",
    ]
    return " ".join(parts)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(commit_line())


if __name__ == "__main__":
    main()
