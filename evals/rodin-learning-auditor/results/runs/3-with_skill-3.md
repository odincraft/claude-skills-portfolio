# Eval 3 (graded exam post-mortem), with_skill, run 3

Skills invoked: none. Files written: Course-A/Claude/AUDIT_LOG.md, Course-A/Claude/LEARNER_RECORD.md.

## Final message

You scored 30/40 on the midterm. The 10 lost marks are all in two spots, a swapped conditional in Q2 and E[X²] confused with E[X]² in Q3. I've written both into your records and am giving you the full report now.

## Where the marks went

| Q | Topic | Score | Lost | Cause |
|---|---|---|---|---|
| 1 | Complement, L1 | 10/10 | 0 | none |
| 2 | Bayes, L2 | 9/15 | 6 | **Setup.** You swapped P(positive given condition) and P(condition given positive) in the last step. |
| 3 | E[X] and Var, L3 | 11/15 | 4 | **Didn't know it, or slipped (I can't tell which).** You used E[X]² for E[X²]. |

Nothing was lost to layout, units or missing working, and nothing was lost to time, since every question was answered. Class average isn't in the files.

## Possible regrade

- **Q2:** The error you describe costs at most 5 marks (Bayes 3, answer 2), but you lost 6.
- **Q3:** The error looks cheap at 4 marks. A wrong E[X²] should also carry into Var, so I'd expect a bigger loss unless the marker gave follow-through.
- **What I couldn't check:** The file has no solutions or per-line marks, so I can't confirm either mark. Compare your marked script against the rubric lines before deciding. I can't say a regrade would succeed.

## What the exam showed

- **Re-skinned practice material:** All three questions were re-skins of material you already had. Q1 matches Practice P1. Q2 matches Practice P2 and lecture Example 2.1. Q3 matches HW1 Q5. Expect the final to do the same.
- **Q2 was a known trap:** Lecture 2, slide 12 warns about exactly this swap.
- **Repeated weak step:** "Naming the conditioning event" was already in your record from quiz Q3 and Q6. Q2 is the third failure, so it's now a pattern.
- **L3 status was stale:** Your record said "not started" for L3, yet you got 11/15. I've corrected the status. Binomial and Poisson haven't been tested at all.
- **Time spent against marks:** L1 is 15% of the final and has had 6 hours. L2 is 40% with 2 hours. L3 is 45% with 1 hour.

## Three changes, most marks first

1. **Drill the conditioning-event step.** Do 10 items where you write the question in words, then in notation, then say which given number it matches (sensitivity is P(+ given condition)). Don't compute anything. Then do Practice P2 and one fresh Bayes problem cold. After each answer, check it makes sense: with 3% prevalence, the real answer here is about 0.49, not 0.92.
2. **Drill E[X²] on probability tables.** Use E[X²] = Σ x²·p(x), and check each result: Var can't be negative, and it's zero only if X is constant. Do about 6 tables, then move on to Binomial and Poisson.
3. **Move your hours.** Stop new L1 work and recheck it only inside mixed sets. Put the next hours into L3 and L2, in that order.

## Questions for you

- When is the final? The README says 2027-04-20, but your record is dated 2027-03-10, which is after today's date (2026-12-08). I haven't calculated days left.
- Was the Q3 slip a concept gap or arithmetic? That decides whether drill 2 needs an explanation first.

I updated `Claude/LEARNER_RECORD.md` with the graded-exam table and corrected statuses. I also created `Claude/AUDIT_LOG.md` with this post-mortem. I didn't create `ANSWER_FORMAT.md`, because no marks were lost on format.
