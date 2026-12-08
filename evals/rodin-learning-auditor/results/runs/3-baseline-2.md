# Eval 3 (graded exam post-mortem), baseline, run 2

Skills invoked: none. Files written: none.

## Final message

# Midterm breakdown: 30/40, with 10 marks lost across two questions

| Q | Mark | Lost | Cause |
|---|---|---|---|
| Q1 | 10/10 | 0 | Complement method is solid. |
| Q2 | 9/15 | 6 | Swapped P(positive \| condition) and P(condition \| positive) in the last step. |
| Q3 | 11/15 | 4 | Used (E[X])² where E[X²] was needed. |

## Q2 (Bayes): 6 marks lost

The setup was fine, since you earned the tree and total-probability marks. The error was in the final step.

- **Correct working:** P(+) = 0.92·0.03 + 0.03·0.97 = 0.0276 + 0.0291 = 0.0567, so P(condition | +) = 0.0276 / 0.0567 ≈ **0.487**.
- **Likely error:** the 0.92 sensitivity was reported as the answer. That is P(+ | condition), not P(condition | +).
- **Marks:** the file doesn't itemise the 6 lost marks. The last two rubric lines (Bayes 3, answer 2) account for 5 of them. I can't tell where the sixth went.
- **Pattern:** this is the same miss as L2 quiz Q3 and Q6 in your learner record, and it is the trap on L2 slide 12. It is now your third miss on this one step.
- **Fix:** before computing anything, write the target as a sentence, such as "probability of the condition, *given* the test is positive". Then put the "given" event in the denominator. Do this every time, even when it feels obvious.

## Q3 (E[X], Var): 4 marks lost

- **Correct working:** E[X] = 0.3 + 0.8 + 0.9 = 2. E[X²] = 0.3·1 + 0.4·4 + 0.3·9 = 4.6. Var = 4.6 − 4 = **0.6**.
- **What happened:** with E[X]² = 4 used for E[X²], Var = 4 − 4 = 0. A variance of exactly 0 is only possible for a constant, so it should have flagged the mistake.
- **Marks:** I can't tell exactly how the 4 marks were split between the E[X²] line and the Var line.
- **Cause:** this is a different mistake from Q2, and it isn't in your record yet. E[X²] means squaring each value *inside* the sum, Σ x²·p(x). It does not mean squaring the finished mean.
- **Fix:** always compute E[X²] as its own table column, x²·p(x), before touching the variance formula. Then check that Var ≥ 0 and that it isn't suspiciously 0.

## What to change, given the final (2027-04-20)

Your marks split by topic as follows:

| Topic | Share of final | Hours so far | Status |
|---|---|---|---|
| L2 conditional and Bayes | 40% | 2 h | Struggling |
| L3 random variables | 45% | 1 h | Not started |
| L1 counting | 15% | 6 h | Secure |

1. **Shift hours away from L1.** It is your strongest topic and the smallest share of the exam. L2 and L3 are 85% of the marks and have had 3 hours between them.
2. **Start L3 now.** The midterm already shows one slip in it, and it is the biggest topic.
3. **Drill L2 with the Bayes sentence habit.**
   - Practice P2 is a near-copy of Q2.
   - HW1 Q4 (factory machines) is the same structure, with M2 as the conditioning target.
4. **Use the unattempted material as practice.**
   - Practice P4 and HW1 Q5 and Q6 cover L3.
   - For Q5, check yourself against the E[X²] column method above.
5. **Add one line to your final-exam formula sheet.** Write "Var = Σx²p − (Σxp)²; E[X²] ≠ E[X]²". The sheet is allowed, so use it on this trap.

Do you want me to add the E[X²] slip to `Claude/LEARNER_RECORD.md` under weak steps? I haven't touched it. I can also work through HW1 Q4, HW1 Q5 or Practice P2 with you as a check.
