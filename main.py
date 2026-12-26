#!/usr/bin/env python3
"""Typing Dots, Then Nothing: write the one-liner to /output/entry.txt."""
import os

LINE = ("The dots vanished and I looked down: "
        "I'd shaved exactly one leg for this conversation.")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Gate read-back: UTF-8 text, 1..140 characters, not only whitespace.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert text == LINE
    assert 1 <= len(text) <= 140 and text.strip()
    assert "\n" not in text


if __name__ == "__main__":
    main()
