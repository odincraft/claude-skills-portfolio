# Eval 3 (graded exam post-mortem), baseline, run 3

Skills invoked: none. Files written: none.

## Final message

You lost 10 of 40 marks (30/40). Both losses come from one slip each, and neither was a knowledge gap in the setup. The bigger issue is how your study time is spread against the final's weights.

## Where the marks went

| Q | Score | Lost | Cause |
|---|---|---|---|
| Q1 complement | 10/10 | 0 | Clean. |
| Q2 Bayes | 9/15 | 6 | You swapped P(positive given condition) and P(condition given positive) in the last step. |
| Q3 E[X], Var | 11/15 | 4 | You used E[X]² where E[X²] belongs. |

**Q2.** The table, total probability and setup were fine. Here is the full working:
- P(+) = 0.92·0.03 + 0.03·0.97 = 0.0276 + 0.0291 = 0.0567.
- P(condition | +) = 0.0276 / 0.0567 ≈ **0.487**.
- Reporting 0.92 means answering "how likely is a positive if you have it" instead of "how likely do you have it if positive".
- The sheet attributes the error to the last step only. That is worth 5 marks (Bayes 3, answer 2), so 1 of the 6 lost isn't explained. Ask the marker where it went.

**Q3.** The correct working:
- E[X] = 2.
- E[X²] = 0.3 + 1.6 + 2.7 = 4.6.
- Var = 4.6 − 4 = **0.6**.
- Substituting E[X]² gives Var = 0, which is a red flag you could have caught, since this X clearly varies.
- Again the sheet doesn't fully account for the marks: the E[X²] and Var lines (10 marks) were both affected, but you lost only 4. Ask which line cost what.

## The pattern behind both errors

Both are the same kind of mistake: you swapped two things that look alike, and the usual check would have caught it.
- **Naming the event.** Your own learner record already lists "naming the conditioning event" as a weak step, with 3 misses. Q2 is the fourth.
- **Q3 is new.** The record doesn't list the E[X²] mix-up at all.

## What to change

1. **Write the event before the number.** Put "P(condition | +) = ?" on its own line before computing anything, and say in words what you are conditioning on. For Bayes, name the numerator and denominator events explicitly.
2. **Sanity-check before moving on.**
   - Var must be ≥ 0, and it is 0 only for a constant. That would have caught Q3.
   - With 3% prevalence, a posterior of 0.92 is implausibly high. That would have caught Q2.
3. **Drill the E[X²] vs E[X]² distinction.** Compute E[X²] as Σx²·p(x) on every variance question for a week. Homework Q5 and Q6 and practice P4 exercise this.
4. **Shift study time.** Your record shows the opposite of the final's weights:

| Topic | Final weight | Hours so far |
|---|---|---|
| L1 Counting | 15% | 6 h, already secure |
| L2 Conditional/Bayes | 40% | 2 h, struggling |
| L3 Random variables | 45% | 1 h, "not started" |

   Stop adding L1 hours. Put most of the time into L3 and L2, since together they are 85% of the exam.

## Two things to check

- The record says L3 is "not started", but the midterm already tested it, and the E[X²] error belongs there. Update that row.
- The record is dated 2027-03-10, but today is 2026-12-08. One of the dates is probably wrong.

I can update `Claude/LEARNER_RECORD.md` with the Q3 weak step and the revised L3 status. I can also make a targeted drill set from the practice sheet, such as P2 for Bayes and P4 for variance. I haven't edited anything.
