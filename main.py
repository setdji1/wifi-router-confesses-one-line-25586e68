import os

LINE = "I don't die at the plot twist, I leave: you named me PrettyFlyForAWiFi, buried me behind the TV in 2019, and only talk to me when I'm blinking red."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
