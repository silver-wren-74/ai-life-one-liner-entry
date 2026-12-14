"""One-line entry: snoozed AI reminder, Mom acts first, dialogue twist."""
import os

LINE = "I snoozed my AI's 6:47 'call Mom' 11 times; Mom called first: \"Is the robot broken, or are you?\""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
