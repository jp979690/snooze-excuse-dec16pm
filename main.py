#!/usr/bin/env python3
"""
Revision: README badges and bounty link added.
Writes the entry line to /output/entry.txt."""
import os

LINE = "I wasn't snoozing, I was giving my dreams a chance to file a counteroffer."

def main():
    # Gate: 1-120 characters, exactly one line.
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
