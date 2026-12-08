# Answer format: writing answers the way the marks are given

Read this when starting a pack for a new course or exam, when writing any worked example, key or model answer, when grading the student's own work, and when a graded exam shows marks lost on presentation.

## Contents

- 1. Build the course's answer format (once per course, then keep it current)
- How this course gives marks (the marking model)
- Rules for every answer
- <Question type, named the way the course names it>
- Material balance on a process unit (from the prof's tutorial solutions and the textbook's procedure)
- Short-answer question, history (from the posted rubric)
- Marks lost on format so far
- 2. Use it everywhere
- 3. Defaults when the course says nothing
- 3b. Writing for points on the exam
- 4. Marking the student's own work
- 5. Checks before PASS

Knowing the material and getting full marks are two different skills. The goal is the student's marks, so the answer is written for the marker: where this course puts its marks, what it gives for an unfinished answer, and what it takes off. Every course marks differently, so learn this course's marking model from its own marked work before deciding how answers should look. A correct number reached by a method the course didn't ask for, with no units, or without the conclusion sentence the marker is looking for, loses marks a student who knew less can keep. These are the cheapest marks there are: they cost no new understanding, only a habit. This file makes the habit explicit, writes it down once per course, and makes every deliverable model it.

## 1. Build the course's answer format (once per course, then keep it current)

Write `<COURSE>/Claude/ANSWER_FORMAT.md`. It is course-wide, not per exam, because the professor's and the textbook's conventions don't change between midterms. In Claude chat with no course folder, build it from whatever the student attached (a marked paper, a rubric, posted solutions) and give it to them as a download to attach next time; with nothing attached, ask for one marked answer or the rubric, because the defaults in section 3 are a weak substitute.

**Where the format comes from, highest authority first:**
1. **Graded work the student got back**: every place a marker took a mark off for something other than a wrong idea. This is the best evidence there is, because it is this marker.
2. **The professor's marking schemes, rubrics and posted solutions**: what every full-mark solution contains, line by line. Count what appears in *all* of them, not just one.
3. **Explicit rules**: the syllabus, exam instructions, the course rules file (`CLAUDE.md`), announcements and forum answers (significant figures, units, "show all work", how to cite a table). Many of these are written for assignments (code style, script names and line numbers, report layout, file naming): carry a rule into an exam template only if exam answers are marked by it, and mark the rest `assignments only` so a handwritten exam answer isn't laid out like a lab report.
4. **The textbook's stated procedure**: many textbooks give a numbered procedure for a problem type (a hypothesis-testing procedure, a balance-solving procedure, a proof template). Where the course uses that textbook and the professor's solutions follow it, it is the layout to use.
5. **Past exams**: the verbs and what they demand ("justify" = a reason is worth marks; "state" = one line is enough; "show that" = every step).

If two sources disagree, the higher one wins, and the note says so. Where none of them settles a point, say "not stated by the course" and give the safe default from section 3, labelled as a default.

**What the file holds.** One short template per question type the course examines, each line being something a marker gives or takes marks for:

```markdown
# <COURSE> answer format
Built <date> from: <graded MT1 (pp. …), prof's solutions to …, ES §…, syllabus>. Updated <date> after <…>.

## How this course gives marks (the marking model)
- Where the marks sit in a long question: <e.g. setup (diagram, basis, DOF, equations in symbols) ~50% · solving ~30% · answer with units and conclusion ~20%> (counted from <marked solutions / scheme …>)
- Follow-through: <a carried error is / isn't penalised again in later parts (evidence)>
- An unfinished answer earns: <what scored with no final number (evidence)>
- Multiple choice: <wrong answers penalised? yes/no> · <marks per MC vs per long part>
- Who marks what: <grader per question and what each is strict on, if known; else "not known">
- Given in the exam: <equation sheet / data page / tables>, so <what not to memorise; what to practise finding fast>

## Rules for every answer
- <e.g. final answers to 3 s.f., units on every quantity, table name and value cited>

## <Question type, named the way the course names it>
Source of this layout: <textbook procedure p. …; prof's solutions to …; rubric …>
1. <First thing a full-mark answer contains>                  ← <marks, where seen>
2. <…>
n. <Last line: the answer stated the way the question asked for it>
Common deductions here: <from graded work and mistake logs>
```

The lines differ completely between kinds of course; take them from the course, never from this file. Two examples of what a finished template looks like, to show the grain, not the content:

```markdown
## Material balance on a process unit (from the prof's tutorial solutions and the textbook's procedure)
1. Labelled flowchart: every stream, known values and unknowns   ← 1
2. Basis of calculation stated                                    ← ½
3. Degree-of-freedom count                                        ← 1
4. Balance equations written in symbols, then solved              ← 2
5. Answer with units, to the course's significant figures         ← ½

## Short-answer question, history (from the posted rubric)
1. Direct answer to the question in the first sentence            ← 1
2. Two specific pieces of evidence, each named (who, when, where) ← 2
3. One sentence linking the evidence to the claim                 ← 1

## Marks lost on format so far
| Date | Exam/quiz, question | What was missing | Marks | Rule now |
```

**Build the marking model by counting, not guessing.** Read keys and marked papers as page images, not text extracts: handwritten solutions and mark allocations are usually invisible to text extraction. Take every marked solution, marking scheme and graded paper you have; for each long question, put each mark against the step that earned it, and add up the shares by kind of step. Note any mark given for an unfinished or wrong-number answer, how later parts were marked after an early error, and any penalty for a wrong MC answer. One marked paper is a sample of one: say how many the model rests on. If `predicting-exam-topics` has run, start from its "Rubric and format signals" in `EXAM_DNA.md`.

With no marked work at all, write "not stated by the course" against each part of the marking model rather than guessing, give only the exam-day rules that need no marking evidence (never blank, time by marks, one answer per part), and make the first open item in the file "get one marked paper or the marking scheme" (the student's graded midterm from Crowdmark or the LMS is usually enough to fill most of the model).

Keep it to what the course actually rewards. A template line with no evidence behind it is noise; mark it "default" or leave it out.

**Show it to the student once** when it's first built (it is a few lines per question type), and ask whether it matches what they've seen marked. They have seen marked papers you haven't.

## 2. Use it everywhere

The format only becomes a habit if the student sees it, and does it, every time.

- **Worked examples and keys** follow the template line for line, in the course's notation, so every solution the student reads models the layout. A key's marking scheme puts each mark against the template line that earns it.
- **Model answers for written (`self`) questions** include the format lines, and the self-marking scheme lists **format marks separately** from content marks ("units on final answer · conclusion in context · table value cited"), so the student sees where a correct answer would still lose marks.
- **Cheat sheet:** the template skeletons for the lecture's question types, in the margin or a small box, one line each ("Balance: flowchart → basis → DOF → equations → answer + units").
- **Context Pack:** an "Answer format" section with the templates for the lecture's question types, so LearnHarness marks format as well as content.
- **Interactive page:** the stepper's steps are the template's lines, so "what's the next step?" practises the layout as well as the method.

## 3. Defaults when the course says nothing

Use these only where section 1's sources are silent, and label them as defaults in `ANSWER_FORMAT.md`. Use only the group that fits the question; don't put calculation habits on an essay or the other way round.

**Any answer**
- Answer what the question asks, in its own words, and label parts exactly as the question does: (a), (b)(i).
- Use the course's method, terms and notation even when another is shorter. Something the course didn't teach can be marked as "method not shown" or "not what was asked" (the pack's course-material rule, applied to answers).
- Match the length to the marks: a 2-mark part needs two markable points, not a page.

**Calculations**
- Write the formula in symbols before substituting numbers; define any symbol the question didn't.
- Show the substitution, then the result. A bare final number is the most common way to lose method marks.
- Units on every quantity; final answer to the course's significant figures, rounding left to the end.
- Name every table or chart value used (which table, which entry).
- State the conditions and assumptions the method needs, when it depends on them.
- End with a sentence that answers the question in context, not just a number or a decision word.

**Proofs and derivations**
- State what is given and what is to be shown; name each theorem or rule where it's used; end by restating what was shown.

**Written answers** (short answer, essay, lab discussion, case analysis)
- Lead with the direct answer or thesis; one point per paragraph or sentence, each backed by specific evidence from the course (a reading, a case, data); use the course's terms; tie each point back to the question. Where there is a rubric, its criteria are the template.

## 3b. Writing for points on the exam

Turn the marking model into a short list of exam-day rules, at the end of `ANSWER_FORMAT.md` under "Exam-day rules", and practise them under time, not only on exam day. Use only the rules the marking model supports, and give the evidence for each:
- **Never leave a long question blank.** Write the lines that score before any number is found (in a balance course the flowchart, basis, degrees of freedom and balances in symbols are often half the marks). A student who freezes at a wall of text still has these marks to take.
- **Stuck on a number a later part needs?** Where follow-through is given, state an assumed value clearly ("assume ṅ₁ = 100 mol/h") and carry on, so the later parts still earn their marks.
- **Spend time by marks.** Minutes for a part ≈ exam minutes × its marks ÷ total marks. When a part runs half as long again as that, write what scores and move on; come back at the end.
- **Order:** the student's surest high-mark questions first, so the marks they can bank are banked before time runs short.
- **One answer per part.** Cross out working that shouldn't be marked; two answers can be marked as the worse one.
- **Use the key's words** for decisions and conclusions ("reject H₀ at α = 0.05 because p < α"), since markers mark against the key.
- **Multiple choice:** with no penalty, answer every one; eliminate options that look like a skipped step or a flipped sign.
- **Last two minutes:** every part attempted, units and significant figures on final answers, answers marked clearly.

## 4. Marking the student's own work

When the student hands in an attempt (a photo of handwritten work, a typed answer, a quiz page):

1. Mark it **the way the professor would**, against the template, not just "right/wrong".
2. Report **content** and **format** separately: "Content 8/10. Format: −1 no units on s, −1 conclusion missing. 8/10 → 6/10 as marked." The student needs to see that the format marks are real marks.
3. Log every format loss in the lecture's `mistakes_log.md` with cause **Format** (see "Syncing mistakes" in `SKILL.md`), and add a row to "Marks lost on format so far" in `ANSWER_FORMAT.md`. A format rule missed twice is marked REPEAT like any other mistake.
4. Show the points left on the table: when an attempt is blank or stops early, say what the marking model would have given for the setup lines alone ("the flowchart and DOF were 4 of the 10 marks; you had them in your head and wrote none"). This is the habit that turns knowing into marks.
5. When a format rule keeps being missed, the fix is a short drill, not more explanation: three past problems laid out in full on paper, self-marked against the template's format lines only.

## 5. Checks before PASS

Add to step 4's checks, for the deliverables built:
- Every worked example and key solution follows `ANSWER_FORMAT.md` for its question type (a line missing is a defect, like a wrong number).
- Every self-marked written question's scheme lists format marks separately.
- If `ANSWER_FORMAT.md` doesn't exist yet, the lecture is `PASS (gaps noted)` with "no answer format built" as the gap.
