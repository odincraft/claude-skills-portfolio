#!/usr/bin/env python3
"""Extract a PDF's text with pdftotext, undoing a shifted-font encoding if present.

Usage: python3 pdftext.py FILE.pdf [--first N --last M]
Some lecture PDFs (seen in one real course's lectures) embed fonts whose character codes are
offset, so pdftotext prints "0IGXYVI" for "Lecture". This tries every shift and
keeps the one that produces the most common English words.
"""
import re
import subprocess
import sys

COMMON = set("the and of to in is for that with on as be by this are we from or it an at if not lecture data model".split())


def score(text):
    return sum(w in COMMON for w in re.findall(r"[a-z]+", text.lower()))


def shift(text, k):
    out = []
    for c in text:
        if c in " \n\f\t":
            out.append(c)
            continue
        n = ord(c) + k
        out.append(chr(n) if 32 <= n < 0x110000 else c)
    return "".join(out)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    args = ["pdftotext", "-layout", *sys.argv[2:], sys.argv[1], "-"]
    raw = subprocess.run(args, capture_output=True, text=True, errors="replace").stdout
    # ponytail: one global shift per file; mixed-font PDFs (normal + shifted) would need per-span detection.
    base = score(raw)
    k, s = max(((k, score(shift(raw, k))) for k in range(-40, 41) if k), key=lambda t: t[1])
    best = k if s > max(10, 3 * base) else 0  # only decode when clearly better than the raw text
    if best:
        print(f"[pdftext: decoded shifted font, shift {best:+d}]", file=sys.stderr)
    sys.stdout.write(shift(raw, best) if best else raw)


if __name__ == "__main__":
    main()
