#!/usr/bin/env python3
"""Draw docs/results-chart-{light,dark}.svg from the saved results files only.

Left: pass rate with vs without each skill (evals/<skill>/results.md, 3 runs).
Right: before vs after a change: routing triggering before the description
rewrite (results.md at commit a49e7dd) and now, and the study skills' old vs
new version (evals/study-skills/results.md, single runs).
"""
import re
import subprocess
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = Path(__file__).resolve().parent.parent
SKILLS = ["checking-assignments", "routing-tasks-to-models", "building-study-packs",
          "predicting-exam-topics", "auditing-study-habits"]
ROUTING_BEFORE = "a49e7dd"  # last commit before the routing description rewrite


def rate(md, key):
    return int(re.search(rf"{key}: pass rate (\d+)", md).group(1))


def trigger(md):
    return int(re.search(r"should trigger: .*mean (\d+)%", md).group(1))


def data():
    pairs = []
    for s in SKILLS:
        md = (REPO / "evals" / s / "results.md").read_text()
        pairs.append((s, rate(md, "with_skill"), rate(md, "baseline")))
    old = subprocess.run(["git", "-C", str(REPO), "show", f"{ROUTING_BEFORE}:evals/routing-tasks-to-models/results.md"],
                         capture_output=True, text=True, check=True).stdout
    now = (REPO / "evals" / "routing-tasks-to-models" / "results.md").read_text()
    changes = [("Routing: description rewrite\n(triggering, 3 runs)", trigger(now), trigger(old))]  # (after, before)
    study = (REPO / "evals" / "study-skills" / "results.md").read_text()
    for it, label in (("1", "Study skills: rule changes, round 1\n(1 run)"), ("4", "Study skills: rule changes, round 2\n(1 run)")):
        row = next(l for l in study.splitlines() if l.startswith(f"| {it} |"))
        o, n = re.findall(r"\| (\d+)/(\d+) ", row)[:2]
        changes.append((label, round(100 * int(n[0]) / int(n[1])), round(100 * int(o[0]) / int(o[1]))))
    return pairs, changes


THEMES = {
    "light": dict(bg="#ffffff", text="#191919", muted="#666666", grid="#e7e7e7", main="#257de0", base="#b4b4b4"),
    "dark": dict(bg="#191919", text="#efefef", muted="#9c9c9c", grid="#303030", main="#338ced", base="#5c5c5c"),
}


def panel(ax, rows, labels, t, title):
    y = range(len(rows))
    h = 0.36
    for i, (_, a, b) in enumerate(rows):
        ax.barh(i - h / 2 - 0.02, a, h, color=t["main"])
        ax.barh(i + h / 2 + 0.02, b, h, color=t["base"])
        ax.text(a + 1.5, i - h / 2 - 0.02, f"{a}%", va="center", fontsize=9, color=t["text"])
        ax.text(b + 1.5, i + h / 2 + 0.02, f"{b}%", va="center", fontsize=9, color=t["muted"])
    ax.set_yticks(list(y), [r[0] for r in rows], fontsize=9, color=t["text"])
    ax.invert_yaxis()
    ax.set_xlim(0, 112)
    ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"], fontsize=8, color=t["muted"])
    ax.grid(axis="x", color=t["grid"], linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    ax.set_title(title, loc="left", fontsize=11, color=t["text"], pad=28)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=t["main"], label=labels[0]), Patch(color=t["base"], label=labels[1])],
              loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False, fontsize=8, labelcolor=t["text"])


PREVIEW = None


def main():
    pairs, changes = data()
    for mode, t in THEMES.items():
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"wspace": 0.75})
        fig.patch.set_facecolor(t["bg"])
        for ax in (a1, a2):
            ax.set_facecolor(t["bg"])
        panel(a1, pairs, ("With the skill", "Without the skill"), t, "Checks passed, mean of 3 runs")
        panel(a2, changes, ("After the change", "Before the change"), t, "Before and after fixing a weak result")
        fig.savefig(REPO / "docs" / f"results-chart-{mode}.svg", bbox_inches="tight", facecolor=t["bg"])
        if mode == "light" and PREVIEW:
            fig.savefig(PREVIEW, dpi=110, bbox_inches="tight", facecolor=t["bg"])
        plt.close(fig)
    for r in pairs + changes:
        print(r)


if __name__ == "__main__":
    main()
