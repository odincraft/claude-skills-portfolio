# Eval 3 (graded exam post-mortem), with_skill, run 2

Skills invoked: none. Files written: Course-A/Claude/AUDIT_LOG.md, Course-A/Claude/LEARNER_RECORD.md.

## Final message

# Midterm post-mortem: Course A, 30/40 (75%)

I don't have a class average. The marks add up (10 + 9 + 11 = 30).

## Where the 10 marks went
| Cause | Marks | Question |
|---|---|---|
| Setup: swapped P(positive \| condition) with P(condition \| positive) | 6 (likely) | Q2 |
| Didn't know it: used E[X]² for E[X²] | 4 (likely) | Q3 |
| Presentation or "not the course's method" | 0 visible | |
| Ran out of time or misread | 0 | |

- **Q2:** your tree and total probability were fine (10 of 15 marks sit there). The loss is one step, and it is the third logged miss on it (L2 quiz Q3 and Q6, now midterm Q2). L2 slide 12 warns about exactly this swap, so I'd call it a repeating weak step, not a one-off slip.
- **Q3:** you knew Var = E[X²] − (E[X])², but you took E[X²] as (E[X])². That gives Var = 0 for a variable that isn't constant, which can't happen, and a quick check would have caught it. I can't tell from the paper whether this was a misunderstanding or a slip.

**Regrade candidate:** Q2 lost 6 marks, but the error you describe covers at most 5 (Bayes 3 and answer 2). One mark is unexplained. Ask to see the per-part marks. I can't say a regrade would succeed.

## What the exam showed
All three questions were variants of problems you already had, with new numbers:
- Q1 matches practice P1 and the "try the complement first" line from L1 slide 13.
- Q2 matches practice P2, HW4 and lecture Example 2.1.
- Q3 matches HW5.

So the final will probably also draw heavily on HW and practice problems. HW2, HW3, HW6, practice P3 and P4, and the Poisson approximation haven't appeared yet.

You've spent about 67% of your study time on L1, which is 15% of the final, and about 11% on L3, which is 45%.

## Three changes
1. **Move hours.** Keep L1 as a single mixed-in recheck. Do L3 first, then L2, as timed, closed-book problems on paper.
2. **Drill the failing step.** Do 10 statement-only items: write "want P(?|?)" and "given P(?|?)" in words and don't compute anything. Then do one full Bayes problem.
3. **L3 routine.** Use a table with columns x, p, xp and x²p, and check that Var ≥ 0. Redo midterm Q2 and Q3 on two separate days, since the final is cumulative.

## Questions for you
- What are the per-part marks for Q2 and Q3, and the class average?
- Did you do practice P2 and HW4 before the midterm, and under what conditions?
- Which date is right? The old record said "Updated 2027-03-10", but today is 2026-12-08. That makes the 2027-04-20 final either 133 or 41 days away, and the plan depends on which.

I rewrote `Course-A/Claude/LEARNER_RECORD.md` and created `Course-A/Claude/AUDIT_LOG.md`. There is no `EXAM_DNA.md` yet, so this paper makes an exam-predictor analysis possible for the final.
