#!/usr/bin/env python3
"""Fortune in One Breath: one fortune-cookie sentence — writes the entry to /output/entry.txt."""
import os

LINE = "Put the phone down, and the day gets longer."

# The bounty gate: /output/entry.txt must be UTF-8, 1-80 characters.
MIN_LEN = 1
MAX_LEN = 80

def main():
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"line is {len(LINE)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    # A fortune in one breath is a single sentence: exactly one trailing
    # period and no newlines anywhere inside it.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single sentence with no newlines")
    if not LINE.endswith(".") or LINE.count(".") != 1:
        raise ValueError("line must end with exactly one period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written is exactly the line, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry.txt does not match the line")
    print(LINE)

if __name__ == "__main__":
    main()
