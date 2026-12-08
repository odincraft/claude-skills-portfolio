# LearnHarness Context Pack (self-contained)

LearnHarness is a separate AI teaching app the student uses. It measures what they know, plans a path to a goal, teaches one reasoning step at a time, and runs practice sessions. It reads files the student attaches.

## Contents

- It must work on its own
- Template
- How to start (the student copies one line into LearnHarness)
- Instructions for LearnHarness
- Goal
- Exam facts
- Scope
- Seen before (optional)
- Prerequisites (short recap)
- Notation
- Content
- Table values used
- Answer format
- Worked examples
- Practice bank (answers for LearnHarness only)
- Typical question patterns
- Known weak spots
- Sources
- Rules

The Context Pack is **one Markdown file that holds everything LearnHarness needs to teach this lecture**: the content of every in-scope slide, the formulas, the table values, the worked examples, a practice bank, the exam style and the student's weak spots. The student attaches only this file. LearnHarness should never need the slides, the textbook or any other file.

Why one file: attaching PDFs costs tokens on every turn, PDFs with scrambled text layers or symbol-heavy pages are read badly, and a model left to fill gaps uses general knowledge instead of the course's methods. A verified, course-accurate file fixes all three.

**File:** `L<nn>_<ShortTopic>/<COURSE>_<EXAM>_L<nn>_LearnHarness_ContextPack.md`

## It must work on its own

The student may ask for the Context Pack alone. Then you still do workflow steps 1, 2 and 4 in full (gather the course material, read the exam's style, verify every number), because the file *is* the teaching content. If other deliverables were built in this run, reuse their verified content and numbers rather than writing new ones.

## Template

```markdown
# <COURSE> · <Exam> · Lecture <nn>: <topic>

> **For LearnHarness:** this file is complete. Teach only from it. Don't search for, open
> or ask for the slides, the textbook or other files. If something the student asks isn't
> covered here, say so instead of filling the gap from general knowledge.

## How to start (the student copies one line into LearnHarness)
- Teaching session goal: "Teach me Lecture <nn> from the attached Context Pack. Measure my understanding first."
- Practice session goal: "Practice session on the attached Context Pack, in the style of its question patterns. Don't name the concept up front."
- Teach-back session goal (only for an idea on "Known weak spots"): "Teach-back on <idea> from the attached Context Pack. I explain, you play a classmate who missed the lecture."

## Instructions for LearnHarness
- Use this course's notation and methods only (e.g. the table method, not software or a calculator function the course doesn't allow).
- Priorities, in order: <Tier 1 topics>, then <Tier 2>, then <Tier 3>.
- Practice in the style of "Typical question patterns". Don't name the concept up front.
- The "Practice bank" answers are for you. Don't show an answer until the student has attempted the problem.
- Cite the slide or page in brackets when you teach a fact, so the student can check it.
- In a teach-back, the student explains without notes and you play a classmate who missed the lecture: ask "why?" and "what changes if <a quantity> changes?". Never fill a gap, finish a sentence or praise a partial explanation. When a gap shows, name it as a question. At the end, score the explanation against that topic's "Teach-back points" (each point said, or not), list the missing ones, then set one practice-bank problem on the same idea.

## Goal
<One or two sentences: what the student must be able to do by the end.>

## Exam facts
- <Date, length, format, aids allowed, weight, scope (first slide → last lecture), answer format>

## Scope
- **In:** <topic → subtopics, in course order, with slide ranges>
- **Out:** <what's excluded and why (e.g. slides 269–278: on Midterm 1; software: deferred)>

## Seen before (optional)
Up to three links from the student's profile that fit this lecture, each as: what the student already knows (course, topic) · how it maps onto this lecture's idea · where the mapping stops. Tell LearnHarness to ask the student to recall the old idea before using the link, and that links are bridges only: the course's method is what gets taught and marked.

## Prerequisites (short recap)
For each idea from earlier lectures that this one builds on: the definition or formula in one
or two lines, with its lecture and slide, so LearnHarness can check or patch it without the
earlier pack.

## Notation
| Symbol / term | Meaning in this course | Don't switch to |
|---|---|---|

## Content
One subsection per topic, in the order the slides teach it. For each:
### <n>. <Topic> (slides a–b; textbook §x, p. y)
- **Idea in plain words:** <2–4 sentences>.
- **Definitions and formulas:** in LaTeX (`$…$`, `$$…$$`), every symbol defined, with what
  each part of the formula is *for*, its conditions and its units.
- **When to use it / how to recognise it:** <the cue in a question>.
- **Method, step by step:** <the course's procedure, numbered>.
- **Figures in words:** every graph or diagram the slides rely on, described so it can be
  redrawn: axes, shape, labelled points, what changes when a parameter changes.
- **Reasoning chain:** <claim> ← <premises> (slide).
- **Traps:** <common errors, including from the student's mistake logs>.
- **Teach-back points** (Tier 1 topics only): <2–4 points a correct plain-words explanation
  must contain, each checkable as said or not>.

## Table values used
The exact rows or entries from the course's tables (z, t, χ², F, steam tables, property tables,
…) that the examples and practice bank use, plus enough neighbouring entries to practise
reading and interpolating. Name the table and its page. Values come from the course's own
table, not recomputed with a different convention.

## Answer format
From `<COURSE>/Claude/ANSWER_FORMAT.md`: the marking model (where the marks sit by step, how later
parts are marked after an early error, what an unfinished answer earns), the exam-day rules, the
templates for this lecture's question types, and the course-wide rules (units, significant figures,
conclusion sentence). When LearnHarness marks an answer it marks content and format separately,
names each format line that was missing, and names any points left on the table (a blank part, no
assumed value carried forward, a missing conclusion).

## Worked examples
2–4 examples from the slides or assigned problems, each with the full solution in the course's
method and layout, final answers with units, and the source.

## Practice bank (answers for LearnHarness only)
6–12 problems, easy to hard, spread across the in-scope topics, in the exam's style. For each:
the problem, its topic and difficulty, the source, then the answer and the key steps with the
marks a grader would give. Use the professor's assigned problems where they fit; otherwise new
numbers on the course's setups. Not the mini-quiz questions (those stay an unseen test).

## Typical question patterns
- <what is given, what is asked, which ideas combine, marks, verbs like "justify"> (from <past exam Q…>)

## Known weak spots
- <from mistakes logs: what went wrong, the step or cause that failed, and the rule>
- Weak steps across topics (from `LEARNER_RECORD.md`, if any): <step>: LearnHarness drills this step on its own before full problems (for `Setup`: statement → system and equations, no solving)

## Sources
<The course files this was built from, with slides and pages, for the student's reference.
LearnHarness doesn't need to open them.>
```

## Rules
- **Complete, not a map.** If the student could only learn a point by opening the slides, it belongs in the file. Length follows the lecture: usually 3,000–8,000 words. Don't pad.
- **Course material only,** same as the rest of the pack: the course's methods and notation, every fact cited to its slide or page, and "I don't have enough information to confidently assess this" where the material runs out.
- **Every number verified.** Worked examples, practice-bank answers and table values get the same script check as the explainer (`checks/`), and the professor's solutions must match.
- **Keep the mini-quiz out.** No mini-quiz question or answer goes in this file, so the quiz stays an unseen test. Other deliverables' worked examples may be reused.
- **Plain Markdown that reads well as text:** headings, lists, tables, LaTeX math. No HTML, no images, no links the model must follow.
- **No personal data** (student ID, grades).
- **Attaching it:** the file must sit in a folder LearnHarness may read. If the student uses Settings → Agent → Restrict to listed folders, the course folder must be on that list. Tell the student this once, in the report.
