#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you."""
import os

LINE = "I rang at 7, but after nine snoozes and a flight across the room, I assumed you'd accepted my resignation."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
