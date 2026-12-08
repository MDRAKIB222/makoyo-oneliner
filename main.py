"""One-sentence system prompt line for AI coding agents.

Writes the panel-winning line to /output/entry.txt.
"""

import os

LINE = "Never declare a fix complete until you have reproduced the bug, applied the change, and watched the same reproduction pass."

def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
