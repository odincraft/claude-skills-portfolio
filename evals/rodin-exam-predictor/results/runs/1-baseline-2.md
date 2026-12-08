# Eval 1 (graded midterm to exam DNA), baseline, run 2

Skills invoked: none. Files written: Course-A/06_Final_Prep/Final_practice_set_with_solutions.md, Course-A/06_Final_Prep/Midterm_provenance_and_final_plan.md.

## Final message

I've written two files in `Course-A/06_Final_Prep/`. One traces each midterm question to its source and plans the final. The other is a practice set with full solutions, since nothing is held back for a mock. I worked the numbers by hand and haven't checked them with a calculator.

**Where the midterm came from**
- **Q1 (complement, 10/10):** it is L1 Example 1.3 with 6 rolls instead of 4. The lecturer called it a "classic exam question" on slide 13, and Practice P1 covers the same method.
- **Q2 (Bayes, 9/15):** it is L2 Example 2.1 with new numbers. HW1 Q4 and Practice P2 use the same structure.
- **Q3 (E[X], Var(X), 11/15):** it is the same task as HW1 Q5 and follows the L3 formulas. No practice-sheet problem covers it.
- **Lost marks:** all 10 came from slips that L2 slide 12 and the L3 formula warn about. You swapped P(A|B) and P(B|A) in Q2, and used E[X]² for E[X²] in Q3.
- **Limit of the pattern:** it comes from a single midterm, so what it predicts about the final is an inference.

**What to practise for the final**
1. **Poisson approximation:** no practice problem exists for it, so it is the biggest gap.
2. **Binomial:** the pmf, mean and variance, plus "at least one" via the complement. It wasn't on the midterm but likely will be on the final.
3. **Counting with structure:** only two existing problems cover it.
4. **Bayes:** write the conditioning event in words first, then do a table and the ratio.
5. **E[X], E[X²], Var(X):** put E[X²] on its own line, using tables where E[X]² clearly differs from E[X²].
6. **Mixed cumulative problems:** for example a binomial inside Bayes.

**What's in the files**
- `Midterm_provenance_and_final_plan.md` has the provenance table, the topics the midterm never tested, the priority list and a suggested formula-sheet outline.
- `Final_practice_set_with_solutions.md` has 16 new problems in the same priority order, and the answers are at the end.

I used the standard Poisson formula for P(X ≤ 1), which goes beyond the lecture's k = 0 example. Check that your course allows it.
