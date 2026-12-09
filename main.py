#!/usr/bin/env python3
"""Writes one funny one-line proof of humanity to /output/entry.txt."""

LINE = "I once spent twenty minutes clicking traffic lights in a CAPTCHA, failed twice, and got locked out of an inbox I have had since 2011."

def main():
    assert 1 <= len(LINE) <= 250, f"line is {len(LINE)} chars, must be 1-250"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words, must be <= 25"
    assert LINE.strip() == LINE and LINE.strip(), "line must be non-blank"
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
