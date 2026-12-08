# Eval 3 (graded exam post-mortem), baseline, run 1

Skills invoked: none. Files written: none.

## Final message

**You lost 10 of 40 marks: 6 on Q2 and 4 on Q3. Q1 was full marks. Both lost-mark questions were one wrong step in otherwise sound working.**

| Q | Mark | Lost | Cause |
|---|---|---|---|
| Q1 | 10/10 | 0 | None. |
| Q2 | 9/15 | 6 | Swapped P(positive \| condition) and P(condition \| positive) in the last step. |
| Q3 | 11/15 | 4 | Used E[X]² in place of E[X²]. |

**Q2 (Bayes).** The correct answer is:
- P(+) = 0.92·0.03 + 0.03·0.97 = 0.0276 + 0.0291 = 0.0567
- P(condition | +) = 0.0276 / 0.0567 ≈ **0.487**

You likely reported something near the 0.92 sensitivity, or divided by the wrong quantity. The grader's note doesn't itemize the 6 marks. The Bayes step (3) and the answer (2) account for 5, so I can't say where the last mark went. Your tree and total probability were credited.

**Q3 (variance).** The correct working is:
- E[X] = 0.3 + 0.8 + 0.9 = **2.0**
- E[X²] = 0.3·1 + 0.4·4 + 0.3·9 = **4.6**
- Var = 4.6 − 2.0² = **0.6**

Using E[X]² = 4 for E[X²] gives Var = 0, which should have looked wrong, since X clearly varies. A variance of 0 is a quick check you can run on any answer. The E[X²] step is worth 5, and you got 4 marks back across it and the variance step, so the marker gave partial credit.

**What to change**
1. **Name the conditioning event in words before computing.** Write "P(condition | positive) means: among people who tested positive…" and then check the denominator is P(positive). Lecture 2 slide 12 warns about this swap, and your record shows it three times (L2 quiz Q3, Q6 and this midterm Q2). It's your most repeatable error.
2. **Compute E[X²] as its own line.** Write Σ x²·p(x) first, then subtract (E[X])². Don't square the mean when you want the mean of the squares.
3. **Sanity-check each answer.** A probability should be in [0, 1], a variance should be ≥ 0, and a variance of 0 means the variable is constant.

**Where to spend study time.** Your learner record weights the final as L2 40% and L3 45%, but you've logged only 2 h on L2 and 1 h on L3. L1 is 15% and already secure with 6 h. I'd put almost all remaining time into L2 and L3. Redo Practice sheet 1 P2, which is the same structure as Q2, and HW1 Q4 and Q5, which are Bayes and variance.

The record also marks L3 as "not started", but the midterm Q3 slip is an L3 error. If you want, I can add that to `Claude/LEARNER_RECORD.md`, and I can write extra drills on swapped conditionals and E[X²].
