# Eval 3 (graded exam post-mortem), with_skill, run 1

Skills invoked: none. Files written: Course-A/Claude/AUDIT_LOG.md, Course-A/Claude/LEARNER_RECORD.md.

## Final message

# Midterm post-mortem: Course A, 30/40

The class average isn't in your files, so I can't place the score against the class. The marks add up correctly: 10 + 9 + 11 = 30.

## Where the 10 marks went

| Cause | Marks | Where |
|---|---|---|
| Setup: swapped the conditioning event | 5–6 | Q2 (9/15) |
| Knew it, slipped: formula | 4 | Q3 (11/15) |
| Time, misread, presentation, wrong method | 0 | none |

You lost nothing to timing or layout, so this is two specific habits.

- **Q2 (swap).** You swapped P(positive | condition) and P(condition | positive) in the last step. That is the trap on L2 slide 12 ("write the conditioning event in words first"). It is also the third logged miss on this step, after L2 quiz Q3 and Q6. Practice sheet P2 was nearly the same question with different numbers.
- **Q3 (variance).** You used E[X]² in place of E[X²]. The L3 slides state Var = E[X²] − (E[X])². HW1 Q5 was the same question type. With your error, Var comes out as 0, which is impossible for a variable with three different values, and the answer wasn't sanity-checked.

## Regrade candidate
Q2 lost 6 marks, but the marking scheme puts at most 5 on the swapped steps (Bayes 3 + answer 2). One mark isn't explained. Ask for the per-part breakdown. A regrade isn't guaranteed.

Q3 lost 4, where a wrong E[X²] is worth 5 on its own. That is probably follow-through credit, and it's in your favour.

## What the exam showed
- The midterm mirrored the practice sheet and homework. Q1 matches lecture example 1.3 and P1. Q2 matches P2. Q3 matches HW1 Q5.
- The record said L3 was "not started" with 1 hour spent, yet you scored 11/15 on it. I've corrected that.
- The "L1 secure" status held, but weakly. Q1 was almost a copy of a lecture example.

## Three changes, most marks first
1. **Conditioning-event drill.** Do about 10 Bayes-style items where you only write "P(? | ?)" in words and symbols and don't calculate. Then do two full problems. Before submitting, check that the conditioning in your answer matches the question's wording.
2. **E[X²] drill.** Do 6–8 timed discrete-variable problems on paper, with E[X²] on its own line as Σx²p(x). Add a check that Var ≥ 0, and that Var is 0 only for a constant.
3. **Move hours to L3.** L1 has had 6 hours for 15% of the final and went 10/10. L3 has had 1 hour for 45%. Binomial and Poisson weren't tested on the midterm but are on the cumulative final. Give L1 only a short recheck.

## Questions for you
- Do you have marks per part for Q2 and Q3?
- Did you attempt practice P2 and HW1 Q5 before the exam, and how did they go?
- Was Q3 a slip or did you not know E[X²]?

## Date problem
`LEARNER_RECORD.md` was dated 2027-03-10, but today's system date is 2026-12-08. I can't reliably count the days to the 2027-04-20 final until you tell me which date is right.

I updated `Claude/LEARNER_RECORD.md` and created `Claude/AUDIT_LOG.md`. I didn't create `ANSWER_FORMAT.md` because no marks were lost on presentation.
