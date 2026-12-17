import os

LINE = "I don't die at the plot twist, I leave: you named me PrettyFlyForAWiFi, buried me behind the TV in 2019, and only talk to me when I'm blinking red."


def validate(line: str) -> str:
    """Return the entry after checking it is a single line within the limit."""
    assert "\n" not in line and "\r" not in line, "entry must be exactly one line"
    assert 0 < len(line) <= 280, "entry must be 1-280 characters"
    # The router's confession: named, buried, and only noticed when blinking red.
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    return line


def main():
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
