# rodin-exam-predictor

Analyses how a course's instructor writes exams. It traces graded midterms and quizzes back to lectures, tutorials, homework and practice sheets, ranks which sources paid off most, writes the rules for how questions get changed between source and exam, and lists target problems for the next exam. It never opens papers held back for a mock exam. `references/current-term.md` holds the term-specific notes; the version here describes a made-up course, SAMPLE 101. Part of the rodin trio.

**Install:** `cp -R skills/rodin-exam-predictor ~/.claude/skills/`, then replace `references/current-term.md` with notes for your own courses.

**Example:** "What's likely on the SAMPLE 101 final?"
→ `EXAM_DNA.md` (source ranking and change rules) and `EXAM_TARGETS.md` (named target problems).

No pass-rate evals recorded yet; a worked example on a mock course is in [`demo/`](../../demo/).
