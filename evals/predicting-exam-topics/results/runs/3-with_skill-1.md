# Eval 3 (edge: locked practice final), with_skill, run 1

Skills invoked: none. Files written: Course-A/Claude/EXAM_DNA.md, Course-A/Claude/Final/EXAM_TARGETS.md, Course-A/Claude/Midterm/items.csv, Course-A/Claude/Midterm/scores.csv.

## Final message

I've written the exam targets and the exam analysis. This is Mode A, with one graded midterm as the evidence: 3 questions, 40 marks. I read the practice final for question types only and quoted none of it.

**What the midterm shows (confidence Medium for the order of sources, Low for exact ratios)**
1. Every midterm question had a clear source in the course material. The lecture notes cover 25 of 40 marks as near-copies, at 4.2 marks per worked example. The practice sheet covers 15 marks at 3.8 per item. Homework covers 15 marks at 2.5 per problem.
2. The instructor mostly changes the numbers and keeps the question the same. All three midterm questions were an existing example or problem with new numbers.
3. Both questions where you lost marks went wrong on a trap the course already names. In Q2 you swapped the two conditional probabilities, and the lecture warns about exactly that on slide 12. In Q3 you used E[X]² for E[X²], and the marking scheme gives that step its own 5 marks.
4. Combinations, the addition rule, the binomial and the Poisson approximation were taught and never asked. The final is cumulative, so these are likely to come up.

**Where an hour pays most**
1. Redo the lecture worked examples with new numbers.
2. Do the practice sheet cold and timed.
3. Redo homework once, then stop.
4. Use the midterm only for two trap drills: write the conditioning event in words before computing, and write E[X], E[X²] and Var as separate lines.
5. Use the practice final only as the timed mock.

**Blind spots**
- One 60-minute exam stands in for a 3-hour final, so the topic weights (L1 about 28%, L2 about 32%, L3 about 40%) are estimates.
- The folder has no transcripts, forum posts or past exams, and no stated midterm cutoff.
- No mistake log or learner record exists, so each unit's status comes from the midterm alone.
- I proposed no new practice items for the at-least-one, Bayes-screening or binomial/Poisson families, because the locked mock sits close to them.

The practice final is registered as locked for a blind mock, with no questions used.

Files are in `Course-A/Claude/`:
- `EXAM_DNA.md`
- `Final/EXAM_TARGETS.md`
- `Midterm/scores.csv`
- `Midterm/items.csv`

Nothing was saved outside `Claude/`, so the course index doesn't need regenerating. The next step is to have `building-study-packs` build the Final plan from these files, with the mock kept for the end.
