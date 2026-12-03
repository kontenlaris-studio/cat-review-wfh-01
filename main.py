#!/usr/bin/env python3
"""Write one one-star review of a work-from-home setup, in a house cat's
voice, to /output/entry.txt. Stdlib only.

The brief asks for roughly 20 words; the review below is 26 words, kept
short on purpose so the triple-warm setup lands before the punch.
"""
import os

LINE = 'One star. The laptop is warm, the chair is warm, the human is warm, and I am still not allowed on any of them during "meetings".'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote /output/entry.txt ({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
