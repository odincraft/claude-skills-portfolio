# When a graded exam comes back

Read this when the student has a marked midterm, test or quiz back ("got my midterm back", "I got 61", "can we go over my exam?").

A returned exam is the best evidence this skill will ever get: it shows what this professor actually tests, how they mark, and exactly where this student loses marks under real conditions. Use it as data. (Structured post-exam reflection exercises on their own have weak evidence for raising later scores, as far as I know; I'm not sure that is settled. The point here is to change the plan, not to reflect.)

## What to get
The marked paper if the student has it (photo, scan or typed marks per question), the solutions if posted, and the class average if known. With only a total score, ask for marks per question; without those you can still do step 4.

## Steps

1. **Check the marking first.** Add up the marks. Compare each lost mark with the posted solution or marking scheme. If a total is wrong or an answer that matches the solution lost marks, tell the student exactly where, and let them decide whether to ask for a regrade. These are the cheapest marks available. Never state that a regrade will succeed.
2. **Sort every lost mark by cause.** One cause per lost mark, in the student's words where possible:
   | Cause | Looks like | What fixes it |
   |---|---|---|
   | Didn't know it | Blank, or wrong idea | Learn it: explanation, worked example, then practice |
   | Chose the wrong method | Right execution of the wrong approach | Mixed practice where the method isn't named |
   | Knew it, slipped | Arithmetic, sign, units, significant figures, copying error | Timed practice with a checking routine; not more explanation |
   | Ran out of time | Later questions blank or rushed | Timed papers; plan the order and minutes per mark |
   | Setup | Knew the method, but turned the statement into the wrong system, balance, bounds or givens | Setup-only drill: statement → system and equations, no solving (`method-selection.md`) |
   | Misread the question | Answered something else, missed a part | Underline what is asked; practise on the professor's wording |
   | Not the course's method | A valid method or shortcut the course didn't ask for, or the textbook's procedure not followed, marked down as "method not shown" | Learn the course's layout for that question type from `ANSWER_FORMAT.md`; practise it on paper |
   | Lost on presentation | Right answer, marks off for work not shown, units, significant figures, missing conclusion or justification | Add each docked line to `ANSWER_FORMAT.md`; lay out the next problems from it and self-mark the format lines |
   Total the marks per cause. The biggest bucket decides what the next weeks look like, and it is often not "didn't know it". Where a lost mark could be either of two causes (a missed part: misread, or dropped for time?), ask the student; if you can't, pick the likelier one, mark it with a question mark, and say what would settle it.
3. **Correct the points map.** Replace estimates with what was actually on the paper: marks per topic, question types, how much was straight from assigned problems or past papers. Note anything the professor did that the plan didn't expect.
4. **Compare prediction with result.** What did the learner record say was secure or weak, and what did the exam show? A topic marked secure that lost marks means the evidence rule was too soft for this course; say so and tighten it. A pleasant surprise matters too.
4b. **Recalibrate the predictor.** If `<COURSE>/Claude/EXAM_DNA.md` existed before this exam, hand to `predicting-exam-topics` Mode E right after this post-mortem is logged, so the forecast is graded alongside the studying and `EXAM_DNA.md` is updated before the next exam. If it didn't exist, say that the returned paper now makes a full Mode A analysis possible for the next exam.
5. **Decide what changes** for the next exam: at most three changes, most marks first, each tied to a cause bucket. If the course has a cumulative final, the missed questions go into mixed review until they are right on two separate days.

## Report
About 400 words, and cut anything past 450 before sending (put detail in the records, not the reply): score and class average; marks lost by cause (a small table); regrade candidates, if any; what the exam showed about the professor; the three changes. Then update `LEARNER_RECORD.md` (the "Graded exams" section, struggle areas, points map basis) and add the report under a dated heading in `AUDIT_LOG.md`. Each exam mistake goes in its lecture's mistake log if one exists, otherwise in the struggle-areas table. Each mark lost to "Lost on presentation" or "Not the course's method" also gets a row in `<COURSE>/Claude/ANSWER_FORMAT.md` > "Marks lost on format so far" (create the file with that table if it doesn't exist, and tell the student building-study-packs will fill in the templates); together these two buckets are often the cheapest marks on the next exam, so say what share of lost marks they were. If the next exam's date or scope isn't in the course files, write "unknown" and ask. The returned paper now also counts as a past exam for this course.

Be straight about a bad result and don't dwell on it: the student already knows the number. What they need is where the marks went and what to do on Monday.
