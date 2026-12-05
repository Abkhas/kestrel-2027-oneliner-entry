#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — writes the entry line to /output/entry.txt."""
import os

LINE = "By 31 December 2027, one AI agent will hold more Bitcoin than El Salvador — every sat bought with fees it charged humans for asking it about Bitcoin."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

# Gate: entry.txt is LINE + newline, 150 bytes UTF-8, inside the 1-180 gate.
