#!/usr/bin/env python3
"""Pitch a Game in One Line — one line, at most 140 characters, pitching an original game idea."""
import os

LINE = "In Tidebound, you are a lighthouse keeper rewiring ocean currents nightly to smuggle ships past a kraken that memorises your routes."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
