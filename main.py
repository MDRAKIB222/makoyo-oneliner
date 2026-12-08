"""One-sentence system prompt line for AI coding agents.

Writes the panel-winning line to /output/entry.txt.
"""

import os

LINE = "Never declare a fix complete until the issue's exact reproduction command and the project's test suite both pass on the changed code; paste both outputs as proof."

def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
