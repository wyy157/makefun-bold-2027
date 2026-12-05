#!/usr/bin/env python3
"""make.fun entry: One Line, 2027: The Bold Bitcoin and AI Call.

Writes the single bold prediction to /output/entry.txt (absolute path).
"""

import os

LINE = "In 2027, Bitcoin tops $100,000 \u2014 and the year's largest single on-chain BTC trade is placed by an AI agent, not a human."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"characters: {len(LINE)}")

if __name__ == "__main__":
    main()
