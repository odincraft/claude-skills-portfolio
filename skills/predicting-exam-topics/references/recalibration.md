# Mode E: recalibrate after the exam comes back

Read this when an exam that this skill predicted has been written and returned. Ideally it runs right after `auditing-study-habits`'s post-mortem (`exam-postmortem.md`), which sorts the *student's* lost marks by cause. This step grades the *forecast*. Both matter: a student can study well from a bad forecast, or badly from a good one, and only doing both tells you which.

If there was no `EXAM_DNA.md` before this exam, there is nothing to grade; the returned paper instead unlocks Mode A for the next exam, so run that.

## What to get
- The returned exam, with solutions and every version, and the student's marked paper if they share it.
- The prior `EXAM_DNA.md` and the `<Exam>/EXAM_TARGETS.md` as they stood *before* the exam. If they were edited after the exam, say so; a forecast graded against its own later edits isn't a test.
- The spoiler registry: a paper locked for this exam turns `OPEN` once the student has sat it or the exam is over; a paper still locked for a *later* exam keeps its tier.

## Steps

1. **Score every question of the real exam** against the source pools with the same 0–3 rubric (`scoring-and-mutations.md`), as in Mode A.
2. **Grade the forecast:**
   - Share of the exam's marks whose parent was in the top two predicted pools (at score 3, and at score ≥ 2).
   - Share of questions that matched a named target in `EXAM_TARGETS.md`: direct, mutated (with the M-code that fired), or missed.
   - Which mutation rules fired; which didn't appear; which **new** mutation appeared.
   - **Anything on the `CUT` or `LOW_YIELD` list that was asked.** Say it loudly: cutting a tested item is the most expensive mistake this skill can make, because the student skipped it on its advice.
   - Any `DEFERRED_CANDIDATE` that came back.
   - Did the practice exam predict the real one as closely as the fidelity note said?
   - Did the topic weights match the real marks? Name the largest miss.
3. **Append one row** to `EXAM_DNA.md` > "Calibration ledger": date, exam, prior mode, top-pool hit rate, mutations confirmed, surprises missed, what the DNA changes.
4. **Fold the exam in as a benchmark** (n → n + 1): add its analysis under "Benchmark analyses", re-rank the pools, recompute density, raise the confidence of rules that held, lower or retire rules that failed, and rewrite the quick-read summary.
5. **Next exam:** if another exam follows, start its `EXAM_TARGETS.md` (Mode A on the new benchmark set) or tell the student that's the next step.

## Chat note (250 words at most)
State plainly where the forecast was right, where it was wrong and what changes for the next exam. Lead with any cut item that was asked. Don't excuse a miss ("the exam was unusual"): name what the evidence should have shown and whether it could have. Then hand back to the auditor and `building-study-packs` for the next plan.
