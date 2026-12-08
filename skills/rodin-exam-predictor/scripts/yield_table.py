#!/usr/bin/env python3
"""Source yield table for EXAM_DNA.md, computed from the step 2 score matrix.

Usage:
  python3 yield_table.py scores.csv [--items items.csv]
  python3 yield_table.py --selftest

scores.csv columns (header required): part,marks,pool,score[,decisive]
  part      exam question or sub-part, e.g. Q3b
  marks     marks the part is worth (number)
  pool      source pool name, e.g. Lectures, Homework, Practice exam
  score     0, 1, 2, 3, or n/a (pool file missing; left out of every total)
  decisive  * if this pool is the part's decisive parent, else empty
items.csv columns: pool,items  (items the pool offered before the exam; add ~ to mark an estimate, e.g. ~60)

Prints a Markdown table: coverage at score 3 and at score >= 2 (marks), items,
density (score-3 marks per item) and decisive-parent wins, sorted by density.
Exit code 2 on bad input, with the row number and the problem.
"""
import csv
import sys
from collections import defaultdict

VALID = {"0", "1", "2", "3", "n/a"}


def fail(msg):
    print(f"yield_table: {msg}", file=sys.stderr)
    sys.exit(2)


def read_scores(rows):
    seen, out = set(), []
    for n, r in enumerate(rows, start=2):  # row 1 is the header
        try:
            part, pool, score = r["part"].strip(), r["pool"].strip(), r["score"].strip().lower()
            marks = float(r["marks"])
        except (KeyError, ValueError, AttributeError):
            fail(f"row {n}: need part, marks (number), pool, score; got {dict(r)}")
        if score not in VALID:
            fail(f"row {n}: score '{score}' must be one of 0, 1, 2, 3, n/a")
        if (part, pool) in seen:
            fail(f"row {n}: {part} scored twice against {pool}")
        seen.add((part, pool))
        out.append((part, marks, pool, score, (r.get("decisive") or "").strip() == "*"))
    if not out:
        fail("no score rows")
    return out


def read_items(rows):
    items = {}
    for n, r in enumerate(rows, start=2):
        raw = (r.get("items") or "").strip()
        est = raw.startswith("~")
        try:
            val = float(raw.lstrip("~"))
        except ValueError:
            fail(f"items row {n}: items '{raw}' is not a number")
        if val <= 0:
            fail(f"items row {n}: items must be above 0")
        items[r["pool"].strip()] = (val, est)
    return items


def table(scores, items):
    cov3, cov2, wins, pools = defaultdict(float), defaultdict(float), defaultdict(int), []
    for part, marks, pool, score, decisive in scores:
        if pool not in pools:
            pools.append(pool)
        if score == "n/a":
            continue
        if score == "3":
            cov3[pool] += marks
        if score in ("2", "3"):
            cov2[pool] += marks
        if decisive:
            wins[pool] += 1
    total = sum({p: m for p, m, *_ in scores}.values())
    rows = []
    for pool in pools:
        n = items.get(pool)
        dens = cov3[pool] / n[0] if n else None
        rows.append((pool, cov3[pool], cov2[pool], n, dens, wins[pool]))
    rows.sort(key=lambda r: (r[4] is None, -(r[4] or 0), -r[1]))
    fmt = lambda x: f"{x:g}"
    out = [f"Exam total: {fmt(total)} marks over {len({p for p, *_ in scores})} parts.", "",
           "| Pool | Coverage at 3 (marks) | Coverage at 2 or 3 (marks) | Items | Density (marks per item) | Decisive wins |",
           "|---|---|---|---|---|---|"]
    for pool, c3, c2, n, d, w in rows:
        items_s = "not given" if not n else ("~" if n[1] else "") + fmt(n[0])
        dens_s = "n/a" if d is None else ("~" if n[1] else "") + f"{d:.2f}"
        out.append(f"| {pool} | {fmt(c3)} ({c3 / total:.0%}) | {fmt(c2)} ({c2 / total:.0%}) | {items_s} | {dens_s} | {w} |")
    return "\n".join(out)


def selftest():
    s = read_scores([
        {"part": "Q1", "marks": "10", "pool": "Practice", "score": "3", "decisive": "*"},
        {"part": "Q1", "marks": "10", "pool": "Homework", "score": "3"},
        {"part": "Q2", "marks": "15", "pool": "Practice", "score": "2"},
        {"part": "Q2", "marks": "15", "pool": "Homework", "score": "3", "decisive": "*"},
        {"part": "Q3", "marks": "5", "pool": "Practice", "score": "n/a"},
        {"part": "Q3", "marks": "5", "pool": "Homework", "score": "1"},
    ])
    t = table(s, read_items([{"pool": "Practice", "items": "6"}, {"pool": "Homework", "items": "~60"}]))
    assert "Exam total: 30 marks over 3 parts." in t, t
    assert "| Practice | 10 (33%) | 25 (83%) | 6 | 1.67 | 1 |" in t, t
    assert "| Homework | 25 (83%) | 25 (83%) | ~60 | ~0.42 | 1 |" in t, t
    assert t.index("| Practice") < t.index("| Homework"), "sorted by density"
    print("selftest OK")


def main():
    args = sys.argv[1:]
    if args == ["--selftest"]:
        return selftest()
    if not args:
        fail("usage: yield_table.py scores.csv [--items items.csv]")
    items = {}
    if "--items" in args:
        i = args.index("--items")
        with open(args[i + 1], newline="") as f:
            items = read_items(csv.DictReader(f))
        args = args[:i] + args[i + 2:]
    try:
        with open(args[0], newline="") as f:
            scores = read_scores(csv.DictReader(f))
    except FileNotFoundError:
        fail(f"file not found: {args[0]}")
    print(table(scores, items))


if __name__ == "__main__":
    main()
