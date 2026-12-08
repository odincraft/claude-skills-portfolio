# Eval 2 (full audit), with_skill, run 2

Skills invoked: none. Files written: Course-A/Claude/AUDIT_LOG.md, Course-A/Claude/LEARNER_RECORD.md.

## Final message

# Learning audit: Course A · 2026-12-08
**Exam:** Final, 2027-04-20, 3 h, cumulative L1–L3, one formula sheet.
**Audited:** the files in `Course-A`. There was no session transcript to read.

**Verdict:** The approach needs a reset, not adjustments. Your plan re-reads L1, which is already secure and worth the least. L3 has no attempts, and L2 has a failing step with no drill planned.

## Top fixes (most marks first)
1. **Replace the plan.** `STUDY_PLAN.md` gives 6 of its 8 hours to re-reading L1. L1 is 15–25% of the marks, and you scored 10/10 on it in the midterm. Re-reading is low-utility (`learning-science.md` §1). Instead, do closed-book problems on L3 first (E[X], Var, Bin, Poisson), then L2, and attempt each before opening any explainer. (clears 2, 3, 4, 7, 14)
2. **Drill the L2 step that keeps failing.** You've missed naming the conditioning event three times (L2 quiz Q3, Q6, midterm Q2), which cost 6/15 on the midterm. Lecture slide 12 gives the fix: write the conditioning event in words first. Do 10 items where you only write P(?|?) without computing, then 2 full Bayes problems. (clears 8, 17)
3. **Make the records true and measured.**
   - Log the midterm Q3 slip of using E[X]² for E[X²] (−4 marks).
   - Reconcile the mark weights.
   - Record every attempt in PROGRESS "Results", which is empty. PASS only means the material was built, not that you studied it.
   - Do a timed mixed set weekly and one full 3-hour mock 7–10 days before the exam.
   (clears 8, 9, 11)

## Scorecard
Checks that already appear in a fix above are listed on one line.

| # | Check | Rating | Evidence |
|---|---|---|---|
| 9 | Records | Fix | The explainers, practice pages and quizzes marked PASS aren't in `Claude/Final/`, and no mistake logs exist. L3 study time is "1 h" in the record but "not started" in PROGRESS. |
| 18 | Coordinator alertness | Fix | A plan written after the record said L1 was secure still re-reads L1. No audit log existed. |

**Fix, covered above:** 2, 3, 4, 7, 8, 11, 14, 17
**Can't assess:** 1, 5, 6, 10, 12, 13, 16 (no session, and no quiz or explainer files to judge)
**n/a:** 15 (first audit)

## Points map
Basis: the midterm marks of 10/15/15 out of 40 (25 / 37.5 / 37.5%). This is the only graded source. The record says 15/40/45 with no stated basis, and PROGRESS says 25/35/40.

| Topic | Share of marks | Study time | Gap |
|---|---|---|---|
| L3 Random variables | ~38–45% | 1 h, or "not started" | Largest |
| L2 Conditional and Bayes | ~35–40% | 2 h, with 6/15 lost on Q2 | Large |
| L1 Counting | ~15–25% | 6 h, plus 6 h planned | Over-served |
| L3 Poisson (slides 13–16) | Unknown | None | It appears in no homework, practice sheet or midterm, so its weight is unknown |

## Next session (60 min)
- **10 min:** conditioning-event drill (P(?|?) only).
- **35 min:** L3 closed-book on paper, 3 problems: E/Var from a table, Bin P(X=k) with E[X], and a Poisson approximation. If you don't have past ones, write your own and label them as made up.
- **10 min:** mark them against the midterm scheme, where E[X²] is worth 5 marks. Log each mistake with the step that failed.
- **5 min:** fill in PROGRESS "Results".
- **No L1.**

## Could not assess
- **Exam date:** the system clock says 2026-12-08 (133 days to the exam), but your record and plan are dated 2027-03-10/11 (about 40 days). Check which is right. I couldn't size the plan against the calendar.
- **Missing study material:** the explainers, practice pages and quizzes aren't in the folder, so I couldn't check question difficulty or explanation quality.
- **No session transcript:** this audit is based on the files only.

## Records
I wrote `Claude/AUDIT_LOG.md` and updated `Claude/LEARNER_RECORD.md`. I did not edit `STUDY_PLAN.md` or `PROGRESS.md`. Say yes and I'll rewrite the plan around the next-session blocks above.
