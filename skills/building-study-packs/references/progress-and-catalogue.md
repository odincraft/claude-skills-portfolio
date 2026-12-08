# Progress file, catalogue and mistakes log

These three files let a later session pick up exactly where the last one stopped. Keep them short and factual, and update them at the end of every lecture.

## Contents

- PROGRESS.md template
- Marks by lecture
- Mixed review sets
- Step trainers
- Results
- Notes
- INDEX.md template
- L<nn>_<ShortTopic>/ (Lecture <nn>, slides <a–b>; textbook §<x>, pp. <y>)
- _sources/
- Course files downloaded from <LMS> on <date>
- mistakes_log.md template
- Syncing mistakes

## Folder layout
```
<COURSE>/Claude/<Exam>/          e.g. SAMPLE101/Claude/Midterm2/
├── PROGRESS.md                  read first, every session
├── EXAM_TARGETS.md              predicting-exam-topics's targets for this exam (read only; EXAM_DNA.md sits in <COURSE>/Claude/)
├── STUDY_PLAN.md                day-by-day plan, only if the course has no plan file already
├── INDEX.md                     what every file is
├── _sources/                    text extracts of course files used (pdftotext -layout; shared, append-only)
├── StepTrainers/                <COURSE>_<EXAM>_Steps_<ShortStep>.html / .pdf / _Key.pdf
├── MixedReview/                 <COURSE>_<EXAM>_MixedReview_<nn>.html / .pdf / _Key.pdf (+ sources)
└── L<nn>_<ShortTopic>/          one folder per lecture
    ├── <COURSE>_<EXAM>_L<nn>_Explainer.pdf        (+ .body.html, .src.html)
    ├── <COURSE>_<EXAM>_L<nn>_Interactive.html     (+ .body.html, .src.html)
    ├── <COURSE>_<EXAM>_L<nn>_MiniQuiz.html        standalone interactive quiz
    ├── <COURSE>_<EXAM>_L<nn>_MiniQuiz.pdf         (from _MiniQuiz_Print.body.html)
    ├── <COURSE>_<EXAM>_L<nn>_MiniQuiz_Key.pdf     (+ .body.html)
    ├── <COURSE>_<EXAM>_L<nn>_CheatSheet.pdf       (+ .body.html)
    ├── <COURSE>_<EXAM>_L<nn>_LearnHarness_ContextPack.md   self-contained lesson file
    ├── fig/
    ├── checks/                  verification scripts and their output
    └── mistakes_log.md
```

## PROGRESS.md template
```markdown
# <COURSE> <Exam> pack: progress

<Exam> is on <weekday YYYY-MM-DD>. It covers <first lecture, slide> through <last lecture>; <what is excluded> (source: <announcement / syllabus, date>).
Allowed aids: <…>. Answer format: <…>.
Read this file first at the start of every new session.

| Lecture | PDF explainer | Interactive | Mini-quiz (+ key) | Cheat sheet | Context Pack | Checked |
|---|---|---|---|---|---|---|
| L<nn> (slides a–b) | – | – | – | – | – | – |
| Software (end) | – | – | – | – | – | – |

Status values: `–` not started · `skipped` not chosen this run · `PASS` · `PASS (gaps noted)` · `FAIL: <reason>`
PASS means built and checked. It says nothing about whether the student has studied it; that is the Results table.

Held-back paper: <each practice or past exam kept back, with its tier: LOCKED_BLIND (unseen, for the timed mock), LOCKED_UNIT_CLOSER (cold closers only) or OPEN, and every question shown so far as USED with the date, e.g. "PF MC10 [USED 2026-12-02]"; "none available" if there are no past exams. Copy the tiers from EXAM_TARGETS.md when it exists>

## Marks by lecture
Filled once per exam in workflow step 2, updated if a new past exam turns up. Used to choose the next lecture. When `EXAM_TARGETS.md` exists, take the shares from its topic weights and cite it as the basis, with its mode and confidence ("EXAM_TARGETS.md, Mode A, High").

| Lecture | Share of marks | Basis |
|---|---|---|
| L<nn> | <~30%> | <EXAM_TARGETS.md (mode, confidence) / past exams named / share of assigned problems (estimate)> |

## Mixed review sets
| # | Date built | Lectures covered | Missed items carried in | Done on | Score |
|---|---|---|---|---|---|

## Step trainers
| Step | Date built | Topics the items come from | Status (PASS / gaps) | Done on | Score | Retired on |
|---|---|---|---|---|---|---|

## Results
One row per attempt, added when mistakes are synced or the student reports a score. Don't add a second row for an attempt that is already there.

| Date | Lecture | What was attempted | Score | Closed-book? | Timed? |
|---|---|---|---|---|---|

## Notes

### <YYYY-MM-DD> · L<nn>
- Sources: <files with paths, textbook sections and pages, solutions used>.
- Scope decisions: <what's in, what's out, and why>.
- Decisions made without the student: <choices to confirm, or "none">.
- Excluded problems: <list, and why>.
- Checks run: <PDF pages rendered and viewed; HTML console errors = 0; sims exercised; numbers recomputed (script path); matches with the professor's solutions>.
- Not checked: <what, and why>.
- Open items: <…>.
```

## INDEX.md template
```markdown
# <COURSE> <Exam> catalogue

Everything made for <Exam> (<date>, <scope>). Status: PROGRESS.md.

## L<nn>_<ShortTopic>/ (Lecture <nn>, slides <a–b>; textbook §<x>, pp. <y>)
- <file>: <one-line description>
…

## _sources/
- <what was extracted>

## Course files downloaded from <LMS> on <date>
- <subfolder>/: <files>
```

## mistakes_log.md template
```markdown
# <COURSE> <Exam> · Lecture <nn> (<topic>): mistakes log

Covers slides <a–b>. Wrong answers on the interactive page are saved to its mistakes list; say "sync my L<nn> mistakes" (or paste the export) to add them here.

| # | Where | What was asked | What I wrote | Correction | Cause | Step | Rule to remember (my words, corrected) | Topic | Right again on |
|---|---|---|---|---|---|---|---|---|---|

_No entries yet._
```

## Syncing mistakes

When the student says "sync my mistakes" (or pastes the export from the interactive page's mistakes list, or hands in work to mark), add each item to that lecture's `mistakes_log.md`. Give what was asked, what they wrote, the correction, and a cause: **Idea** (didn't know it), **Setup** (read the problem but couldn't turn it into the starting model: wrong system or boundary, a given missed or put on the wrong state, the wrong equation chosen, unsure what was asked), **Method** (wrong method, or a valid method the course didn't ask for), **Slip** (arithmetic, copying, sign) or **Format** (right work, marks lost on layout: units, s.f., missing step, no conclusion). Also record the **step** of the method where it went wrong ("bounds", "system boundary", "choose H₁"), using the same step names every time (an export line's `step:` gives it), so a step that fails across topics shows up as one weakness. When marking work, mark it the way the professor would and report content and format marks separately (`references/answer-format.md` §4); add each Format loss to `ANSWER_FORMAT.md` too. For the rule to remember, ask the student to say it in their own words first (one line per mistake, all in one message), then correct or sharpen it and log the corrected version: explaining the error themselves is what makes it stick, and a rule handed over is just more reading. If they'd rather not, or the answer hasn't come yet, log your own wording marked "provisional" and ask again at the start of the next session. Then:
- add the mistake's rule to the "Traps" box of later packs;
- bring the underlying skill back, with new numbers, in later surprise questions and mixed review sets until the student has got it right unaided on **two separate days**; note each success in the log's "Right again on" column, and only then stop scheduling it;
- if the same mistake appears twice, mark it **REPEAT** and say so;
- if the same **step** now appears in three or more entries across any logs, say so plainly ("that's the 4th bounds mistake, across three topics") and offer a step trainer for it;
- record the attempt in the "Results" table of `PROGRESS.md`: lecture, date, what was attempted, score, and the conditions (closed-book? timed?). PASS in the status table means a deliverable was built and checked. Only the Results table says the student has used it, and a lecture with every deliverable PASS and no result is not yet studied.
