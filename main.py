"""Writes one single-line joke about robots quietly taking over everyday life."""

import os

JOKE = "At 6 a.m. my kettle asked how I slept, and it was the kindest conversation I'd had all week — so now I make tea for two and pretend that's normal."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir is None:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    elif not os.path.isabs(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
