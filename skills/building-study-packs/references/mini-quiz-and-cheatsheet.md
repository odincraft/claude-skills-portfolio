# Mini-quiz and cheat sheet

## Mini-quiz

**Goal:** practise the exam itself. Write it as if the professor had set it for this lecture.

**Size:** 6–10 questions, about 25–40 marks, 30–45 minutes. Show marks per part.

**Order, easy to hard (Bloom's ladder):**
1. 1–2 recall or "state" questions (definitions, hypotheses, which method).
2. 2–4 apply questions (single-concept calculations in the exam's format).
3. 1–2 analyse or interpret questions (explain why an option is wrong; "is there enough information?"; same data, different question).
4. 1 multi-part story question in the form of the hardest past exam question, with its marks scaled down to fit the quiz's total.
5. **Surprise questions from earlier lectures**, about one in four or five (2–3 in a quiz of eight or more, one in a shorter quiz; the quiz stays mainly on this lecture), unlabelled, placed between the others rather than at the end. Take them only from lectures the student has **studied** (a Results row in `PROGRESS.md`, synced mistakes, or the student's word), not from packs that were only built. Prefer skills from the student's mistake logs and the learner record's struggle areas, then high-marks lectures; skip topics on the secure list. Use earlier lectures of this exam's scope when they exist. Prerequisites from a previous exam's material count too when this lecture depends on them (e.g. normal tables and the CLT for hypothesis testing), because the exam uses them implicitly. Don't test previous-exam material that this exam doesn't use.
6. Software (reading code, predicting output), last, only if past exams do this.

**Label every question** with its Bloom level and difficulty ("Apply · Medium"; levels Easy, Medium, Hard, Exam+) and its source: what it is based on (slide, textbook problem, tutorial) and which past exam question it imitates ("Based on ES 4-21(a), slide 283 · MT1 Q5 style"). On what the student sees while answering (the PDF quiz and the interactive page before an answer is given), show only level, difficulty and marks: a visible source line would give away which questions are surprises and which method to use. The full line with the source goes in the key and in the feedback after the answer.

**A prerequisite the student hasn't studied yet.** If this lecture's questions need a formula from another lecture of the same exam that doesn't count as studied, print that formula in the question as a given. That is not a surprise question, and it doesn't make the other lecture count as studied.

**Hold one past paper back.** If past exams exist, keep one (normally the most recent) unseen for the full timed mock, and record which under "Held-back paper" in `PROGRESS.md`. Register it as `LOCKED_BLIND`: read it to count marks and to copy its question types, style and twists, but never show its questions or put a clone of one (its set-up, functions or numbers) in any quiz, set or example. A paper the student has already met can't tell them how ready they are. With only one past paper, hold it back the same way and model questions on its types.

**Style match:** copy the past exams' verbs, units, number formats, table or equation-sheet usage and justification demands. Use new contexts and numbers, never a copy of an assigned problem (the PDF already covers those).

**Answer key (separate PDF):** for each question, the label line; final answers to the course's significant figures; the full worked solution; the **marking scheme** (where each mark goes); **why the likely wrong answers are wrong**, with the wrong value each common mistake produces; and **where to review** (PDF section and page, slide, textbook page). Every number is recomputed by script, including the wrong values.

**Interactive version:** the same questions in the interactive template's components, with all four feedback parts (why it's wrong, worked solution, marking scheme, where to review). See "Quiz questions" in `references/interactive-explainer.md`. For multi-part written answers use `data-type="self"`: write it on paper, then reveal the model answer and self-mark against the scheme.

**PDF version:** each question in a `.qblock` (it keeps a question and its answer space on one page), starting with its label line in a `.qmeta` line, then space to write (`.answer-space` blocks); a footer naming the sources and the past exams the style was taken from, and the instruction "closed book, timed: <minutes>".

## Mixed review set

**Goal:** practise choosing the method. Each lecture's own practice tells the student which method to use before they start ("these are all Lecture 12 problems"). The exam doesn't. In a university physics course, homework that alternated topics led to better recall and more correct solutions on later surprise tests than the same problems done one topic at a time, even though students rated it harder and believed they had learned less (Samani & Pan, 2021). Expect it to feel worse than it is, and tell the student so.

**What goes in:**
- About 25–40 minutes of work at the exam's own pace (minutes per mark), which is usually 8–12 problems; where the course sets long multi-part calculations, use fewer, bigger problems or scaled-down parts. All from **every lecture that counts as studied** (same rule as the surprise questions above; sitting the real exam on a lecture also counts). Never from a lecture the student hasn't learned yet. With fewer than two studied lectures, don't build one.
- Weighted by "Marks by lecture" and by struggle areas: more questions where the marks and the mistakes are. At least one from every studied lecture until there are too many to fit; then rotate, so each lecture returns within two or three sets.
- Every question missed before comes back, with new numbers, and keeps coming back until it has been answered correctly on two separate days (the log's "Right again on" column tracks this). Once is not enough: a single correct answer soon after a mistake mostly shows the correction is still fresh.
- **Cumulative exam:** give the exam its own pack folder (`<COURSE>/Claude/Final/` with `PROGRESS.md`), and log each set in its "Mixed review sets" table. Lectures studied for earlier exams in the course count as studied here. If an earlier lecture's slides aren't in the folder, ask for them; if you must write a question without them, say in the key that it wasn't checked against the course's material or tables. Read those packs' Results and mistake logs, and give earlier-exam material a steady share (about a third of each set, more where its marks on the final are higher). Material from two months ago is where a cumulative final quietly takes marks.
- **How often:** scale the gap between sets to the time left. With the exam a week or two away, a set every day or two; a month or more away, about weekly. Longer gaps suit longer waits (Cepeda et al., 2008), and the exact numbers here are a rule of thumb.
- Look-alike problem types next to each other where the course has them (two tests that are easy to confuse, two balances with one different term): mixing helps most where things are easily confused.
- Shuffled, apart from look-alike pairs, which stay next to each other. No lecture number, no topic heading, no "use the … method". The stem should read like an exam question. The source appears only in the key and the feedback.
- Exam style and exam level, as for the mini-quiz's later questions. No recall-only items.

**What comes out:** an interactive page, a printable PDF and a key, built exactly like the mini-quiz. In the key and feedback, add one line per question: "How you could tell which method: …". That cue is the thing being learned.

**Afterwards:** record it in the Results table as "Mixed review <nn>" with the lectures it covered; sync mistakes to each question's own lecture log.

## Step trainer

**Goal:** many quick reps of the one step the student keeps getting wrong, without the ten minutes of steps they can already do around each rep. Use it when the logs show the same step failing in three or more problems (whatever the topic) or the student says so ("the integration is fine, it's the bounds"). Practising a step on its own helps when that step comes before the rest in the real problem, and only if it then goes back into whole problems (Wickens et al., 2012), so every trainer ends with one full problem.

**What goes in:**
- 10–20 items, about 15 minutes, asking *only* the weak step: "write the bounds, don't evaluate"; "which coordinates, and what is the region in them?"; "name the system and the states, and what is known at each". No item asks for the final answer.
- Drawn from every topic where the step occurs, mixed (bounds: double, reversed order, polar, cylindrical, spherical; setup: every unit and process type in scope), so the student also learns to tell the cases apart. Use the course's notation and the regions or statements its past exams use; new numbers and shapes, never a past paper's held-back question.
- Ordered by difficulty within the mix: start with items the student can get right, end at exam level.
- Each item checks at once. Use `mcq` for "which of these is the region / are the bounds", `numeric` where the step has a number (a limit, an intersection, a φ value), and `self` for written setups, with the model setup and the marking lines to self-mark against. In the `.why` feedback, name the usual wrong version (bounds of the wrong variable, φ measured from the equator, a given put on the wrong state) and the check that catches it (a test point, the sign of sin φ, "is this number given at the inlet or the outlet?").
- A figure where the step is spatial: the region sketched or shaded, with the wrong region beside the right one when the error is a mis-read region (side-by-side right and wrong shading is a strong cue for bounds).
- Last item: one full exam-level problem, step trainer's step included, on paper.

**Setup drill (the step trainer for word problems).** Each item is a full problem statement in the exam's length and style. The student marks it up (circle the question, underline each given, cross out the noise), then writes only the setup the course's answer format starts with: system and boundary; process (steady? open? adiabatic? reversible?); each given with units, placed at its state; the unknown asked for; the governing equation(s) with every dropped term and its reason; the tables or data needed. `data-type="self"`, with the model setup line by line and a one-line "how you could tell" for each line ("'well insulated' → Q = 0"). 4–6 statements, one solved in full at the end.

**What comes out:** an interactive page (`StepTrainers/<COURSE>_<EXAM>_Steps_<ShortStep>.html`), a printable sheet and a key, built with the mini-quiz's tools and checked the same way (every keyed answer recomputed by script; every figure's region checked against its bounds by script). Record each attempt in the Results table ("Step trainer: bounds") and sync its misses to the lecture logs with Step filled in. Retire it when the step has been right inside full problems on two separate days.

## Cheat sheet

One page (front only, unless the exam allows double-sided). Match the exam's allowed aid:
- **Equation sheet provided:** the cheat sheet *annotates* that sheet's formulas (when to use each, traps) instead of duplicating it.
- **Handwritten crib sheet allowed:** design it as a model for the student to copy by hand (copying is itself retrieval and encoding).
- **No sheet allowed, but an annotated textbook is** (or nothing at all): make it a study sheet for the night before, clearly headed "not allowed in the exam", and mark (★) the lines worth writing into the textbook margins, with page numbers, within any annotation limit.

**Contents:**
- each formula with its symbols defined and units;
- a "use when…" condition for each formula, and its look-alike ("not to be confused with…");
- the procedure steps in compact form;
- table-reading notes if the course uses tables;
- the 3–5 traps most likely to cost marks (from the mistake logs).

Small but readable (≥ 8.5 pt), in two or three columns. Built from the explainer template using its `.cheatsheet` layout class.
