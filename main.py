"""Funniest Error Message: the dryer returns socks, never pairs."""

import os

LINE = "Error 0xSOCK-404: the dryer returned 13 socks, zero pairs, and no forwarding address for the missing ones."


def emit(line):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


def main():
    emit(LINE)


if __name__ == "__main__":
    main()
