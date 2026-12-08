#!/usr/bin/env python3
"""Extract a PDF's text with pdftotext, undoing a shifted-font encoding if present.

Usage: python3 pdftext.py FILE.pdf [-f N -l M]
  -f/-l are pdftotext's own first/last page flags and are passed straight through.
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

    def pdftotext(*flags):
        args = ["pdftotext", "-layout", *flags, sys.argv[1], "-"]
        r = subprocess.run(args, capture_output=True, text=True, errors="replace")
        if r.returncode:  # missing file, bad page range, damaged PDF: say so instead of printing nothing
            sys.exit(f"[pdftext: pdftotext failed ({r.returncode}): {r.stderr.strip()}]")
        return r.stdout

    raw = pdftotext(*sys.argv[2:])
    # The encoding belongs to the file, so detect it on the requested pages plus pages 1-10:
    # a single title page has too few words to decide on.
    # Known limit (ponytail): one global shift per file; mixed-font PDFs are only flagged below, not decoded per span.
    sample = raw + pdftotext("-f", "1", "-l", "10") if len(sys.argv) > 2 else raw
    base = score(sample)
    k, s = max(((k, score(shift(sample, k))) for k in range(-40, 41) if k), key=lambda t: t[1])
    floor = 5 if len(re.findall(r"[A-Za-z]{2,}", sample)) < 80 else 10  # short files have few words to hit
    best = k if s > max(floor, 3 * base) else 0  # only decode when clearly better than the raw text
    if best:
        print(f"[pdftext: decoded shifted font, shift {best:+d}]", file=sys.stderr)
    out = shift(raw, best) if best else raw
    words = re.findall(r"[A-Za-z]{2,}", out)
    if len(words) < 20 or score(out) < 0.03 * len(words):
        # Scanned pages give no text; handwriting gives letter salad. Either way the text can't be trusted.
        print("[pdftext: little readable text; pages may be scanned or handwritten. Render them with "
              "pdftoppm -r 200 -png and read the images]", file=sys.stderr)
    else:
        # A wordy page that still reads as nonsense: a second font encoding, or a garbled text layer.
        first = int(sys.argv[sys.argv.index("-f") + 1]) if "-f" in sys.argv[2:-1] else 1
        bad = [first + i for i, pg in enumerate(out.split("\f"))
               if len(w := re.findall(r"[A-Za-z]{2,}", pg)) >= 30 and score(pg) < 0.02 * len(w)]
        if bad:
            print(f"[pdftext: pages {bad} still look garbled (mixed fonts or a bad text layer); "
                  "render those pages and read the images]", file=sys.stderr)
    sys.stdout.write(out)

if __name__ == "__main__":
    main()
