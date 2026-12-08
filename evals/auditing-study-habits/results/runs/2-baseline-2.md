# Eval 2 (full audit), baseline, run 2

Skills invoked: none. Files written: none.

## Final message

# Audit of your Course A final prep

Your prep is weighted toward the topics that earn the fewest marks. I only read the files and changed nothing.

## 1. Study time doesn't match where the marks are

| Topic | Marks (per learner record) | Hours so far | Status |
|---|---|---|---|
| L1 Counting | 15% | 6 h (67% of your time) | secure |
| L2 Conditional/Bayes | 40% | 2 h | struggling |
| L3 Random variables | 45% | 1 h | "not started" |

The study plan makes this worse. It has 8 hours in total, and 6 of them are re-reading L1 (the explainer and the practice page). Only 2 hours go to L3, and L2 gets nothing. Re-reading is also passive, and the only evidence for L1 is 3 correct answers in a row on 2027-03-09.

## 2. The two tracking files contradict each other

- **L2 status:** `PROGRESS.md` marks L2 PASS on every stage, including the mini-quiz. `LEARNER_RECORD.md` says L2 is a struggle, with 3 misses on naming the conditioning event (quiz Q3, Q6 and midterm Q2). The midterm backs up the struggle: you swapped P(positive | condition) and P(condition | positive), which is the exact trap flagged on slide 12 of L2.
- **Mark weights:** `PROGRESS.md` says L1 25%, L2 35%, L3 40%, "from the midterm and the syllabus". The learner record says 15/40/45. Nothing in the course folder confirms either set. The midterm split is 10/15/15 of 40, so it can't be the source of the 25/35/40 split. Check the real syllabus. Either way, L2 and L3 together are at least 75% of the final.
- **L3 "not started":** The record says 1 hour of study but "not started". L3 material has also already been tested. HW1 Q5 and Q6 cover expectation and variance, and midterm Q3 did too.

## 3. A weak step is missing from the record

Midterm Q3 lost marks because you used E[X]² in place of E[X²] when computing the variance. For that question, E[X] = 2, E[X²] = 4.6 and Var = 0.6. This is a repeatable L3 error, but the "Weak steps" section only lists the L2 conditioning-event problem. The error will matter on the final, since L3 is the largest share.

## 4. The "PASS" statuses have no evidence

- The Results table is empty. There are no scores, dates or exam conditions recorded for any lecture.
- No solutions or attempts are saved for Practice sheet 1 or HW1. HW1 has no grades.
- The only timed exam-style work is the 60-minute midterm. The final is 3 hours and covers all three lectures.

## 5. The plan is too short and unfinished

- It covers 3 days (2027-03-11 to 03-13) against an exam on 2027-04-20, which is about 6 weeks after the record's last update.
- The Cheat sheet and Context Pack columns are blank for every lecture, and you're allowed one formula sheet. Nothing in the files shows one being built.
- The records are dated 2027, but today's date in this session is 2026-12-08. I can't tell how many days you really have left, so check that.

## 6. Small things

- The lecture examples I checked are arithmetically correct: 4/13, 0.518, 0.162, 0.117 and 0.135.
- L3 gives the Poisson approximation (λ = np) but never states the Poisson pmf. Put P(X=k) = e^(−λ)·λ^k / k! on your formula sheet.
- Midterm Q2 is 9/15. The marking scheme gives only 5 marks for the final Bayes step and answer, so a 5-mark loss would leave 10, not 9. The total of 30/40 does add up.

## What I'd do next

1. Replace the L1 re-reads with L3 work. Cover E[X²] versus E[X]², then binomial and Poisson problems, then HW1 Q5 and Q6.
2. Give L2 timed Bayes problems. Start each one by writing "given ___" in words. Use midterm Q2, HW1 Q4 and Practice P2.
3. Record real scores in the Results table. Downgrade L2 from PASS until it has a clean result.
4. Add the E[X²] error to the weak steps.
5. Build the formula sheet: Bayes and total probability, Var = E[X²] − (E[X])², the binomial formulas, and the Poisson pmf.
6. Do a full 3-hour cumulative mock exam about a week before 04-20.

I can rewrite `STUDY_PLAN.md` and fix the record and progress files along these lines if you'd like. I'd also need you to confirm the true mark weights first.
