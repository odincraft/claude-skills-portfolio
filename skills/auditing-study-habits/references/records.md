# Records the auditor keeps

The auditor owns two files in `<COURSE>/Claude/` (`AUDIT_LOG.md`, `LEARNER_RECORD.md`), plus `TERM_TRIAGE.md` in the term folder when asked. It may also append a row to a mistake log that already exists (an unsaved mistake is the one gap that can't wait) and a format-loss row to `<COURSE>/Claude/ANSWER_FORMAT.md`, creating a stub with that table after an exam post-mortem if none exists yet, for `building-study-packs` to fill in. It reads everything else and edits none of it: study packs, plans, progress files, `EXAM_DNA.md`, `EXAM_TARGETS.md` and the student's own files change only when the student says yes (list what should change and let them, or the teaching work, do it).

## Contents
- What already exists, and how the auditor fits with it
- `AUDIT_LOG.md`
- `LEARNER_RECORD.md`
- Without a course folder
- Standing coordinator instruction

## What already exists

The student's courses use numbered subfolders and a `Claude/` folder per course. The building-study-packs skill writes study packs to `<COURSE>/Claude/<Exam>/` with `PROGRESS.md`, `INDEX.md` (catalogue) and a `mistakes_log.md` per lecture. In `PROGRESS.md`, three tables matter to the audit: the status table (PASS means a deliverable was *built and checked*, not studied), "Marks by lecture" (a ready-made basis for the points map; check it against the past exams once) and "Results" (what the student attempted, the score, and whether it was closed-book and timed). A lecture with every deliverable PASS and no Results row counts as not yet studied. Older `PROGRESS.md` files may lack the last two tables. Older work may have mistake logs under other names. Other courses and later terms may be laid out differently.

If `predicting-exam-topics` has run, `<COURSE>/Claude/EXAM_DNA.md` (how this instructor builds exams; read its quick-read summary first) and `<COURSE>/Claude/<Exam>/EXAM_TARGETS.md` (topic weights, named targets, cut list, spoiler registry) are the strongest basis for the points map when they were built from a graded same-term or same-instructor exam (Mode A or B). Read them; never edit them.

The auditor also writes `TERM_TRIAGE.md` in the term folder when asked where time should go across courses (`term-triage.md`).

One more file sits above the course level: `LEARNER_PROFILE.md`, in the folder that holds the term folders. It lists courses taken, how solid each is, interests, and links that helped or didn't. It is the student's file, set up by building-study-packs; read it for the analogies and links part of an audit, and propose additions (a link that worked, a course to add) instead of writing them.

So: search for these, read whatever is there, and don't create a second copy of anything. `LEARNER_RECORD.md` is a course-wide summary that *points to* the detailed mistake logs; it does not replace them.

## AUDIT_LOG.md

Newest entry first. Each full audit appends the report from SKILL.md step 4 as it was shown to the student, under a dated heading. Coordinator notes go in as they happen, one line each under that day's heading:

```markdown
## 2026-11-25 · coordinator notes
- Stepped in: third explanation of fugacity (4 marks) with flash problems untouched (38 marks). Switched to past-paper Q3.
- Overruled by student: wanted to finish the residual-property derivation. Recorded; not raised again.
```

Check 15 reads the previous entry, so keep the "Top fixes" wording specific enough to verify next time.

## LEARNER_RECORD.md

One per course. Keep it under about two pages: it is read at the start of every session, and a long one won't be.

```markdown
# <COURSE> learner record
Updated <YYYY-MM-DD>. Exam: <name, date, weight>.

## Removed checks
<Numbers of any auditor checks the student asked to drop, with the date. "None" if none.>

## Course profile
<What the exam rewards, allowed aids, the content kinds in this course (from subject-profiles.md). Two or three lines.>

## Points map
| Topic | Share of marks | Basis | Study time so far | Status |
|---|---|---|---|---|
| <topic> | <~30%> | <past midterms 2024, 2025 / syllabus weight / estimate from assigned problems> | <none / 1 of 3 sessions> | weak / in progress / recheck / secure / parked |

## Struggle areas
| Topic or skill | Step that fails | Marks at stake | Evidence | First seen | Last tested | Method now | Result |
|---|---|---|---|---|---|---|---|

## Weak steps across topics
<A step that has failed in three or more problems, whatever the topic: the step, the topics it showed up in, the count, the drill in use. "None" if none.>

## Recheck list
| Topic | Done right unaided on | Recheck on (another day) |
|---|---|---|

## Recurring questions
| Question the student keeps asking | Times | Short answer | Where it's explained |
|---|---|---|---|

## Secure - don't spend practice time here
| Topic | Evidence (unaided, exam-level, date) |
|---|---|

## Graded exams
| Date | Exam | Score (class average) | Marks lost by cause | What it showed | Changes made |
|---|---|---|---|---|---|

## Held-back paper
<Each paper kept back, with its tier: `LOCKED_BLIND` (unseen, for the full timed mock; give the mock date), `LOCKED_UNIT_CLOSER` (cold closers only) or `OPEN`. List every locked question shown so far as `USED` with the date, e.g. "PF MC10 [USED 2026-12-02]". Copy the tiers from `EXAM_TARGETS.md` when it exists.>

## Student decisions
<One line each: where the student overruled the auditor or set a preference, with the date.>

## For the session-end check
<Findings and plan changes a coordinator check held back mid-session. Clear each one when it has been raised.>

## Mistake logs
<Paths to every mistake log found for this course.>
```

Rules:
- A topic is **secure** only on evidence of unaided, exam-level success on at least two separate days. "It made sense" or a correct answer straight after the explanation does not count (`learning-science.md` §7). This list is what stops practice time going to known material.
- A struggle area leaves the table only when it meets the secure rule. Until then it reappears in practice in proportion to its marks. A struggle on a topic worth about 5% of the marks or less is **parked** after two focused attempts (status "parked", with one line on where it stopped) unless the student chooses to keep it; it comes back only once the bigger topics are moving, or as a single mixed-in question.
- Every struggle row names the **step** that fails, not just the topic (`method-selection.md` > "Diagnose the step"). When a step reaches three entries across any topics, add it to "Weak steps across topics" and switch to a step drill.
- A topic done right unaided at exam level two or three times in one session goes on the **recheck list** for another day and the session moves on; a correct recheck on that later day makes it secure.
- A question becomes **recurring** the second time it is asked in a different session.
- Update at session end, and immediately when a mistake happens that isn't in any log. Always change the "Updated" date when you update, because the next session's first check compares it with the newest files in the folder. If notes from another chat or app (handoffs, session notes, ledgers) are newer than this file, merge them in before anything else.
- A mistake goes in the mistake log for its lecture if one exists; otherwise in the struggle-areas table here. A confusion the student reports themselves ("I always mix up X and Y") or a mistake made outside the session counts the same as a wrong answer.

## Without a course folder

In Claude chat, or for learning outside a course:

- Audit first with what the student has told you, then ask. Under "Could not assess", ask the student to attach what would firm it up: syllabus, a past exam, the current plan, and `LEARNER_RECORD.md` and `AUDIT_LOG.md` from last time if they exist (and `EXAM_DNA.md` / `EXAM_TARGETS.md` if the predictor has run; read locked papers for marks and types only, never quoting them, and leave a sealed one unread). Audit what you have and list the rest under "Could not assess".
- Write the updated `AUDIT_LOG.md` entry and `LEARNER_RECORD.md` as files the student can download, and tell them where each belongs (`<COURSE>/Claude/` in their course folder, or anywhere they will find it again if there is no course folder) so the next session, in either app, can pick them up.
- Check 9 becomes: did last session's records make it into the folder? Ask. On a first audit with no records yet, rate it n/a and hand over the two files.
- Check 13 needs the earlier explanations in view. If they were in other chats, rate it Can't assess and ask for one worked answer to recheck.

## Standing coordinator instruction

To run coordinator checks in every session of a project, the student adds this to the project's instructions or the course's `CLAUDE.md`:

```markdown
## Learning oversight
During any study, tutoring or exam-prep work in this project, use the auditing-study-habits skill as coordinator: run its silent four-question pulse (marks, failing step, method, record) before every problem set, marked answer or explanation; check at the start of the session (records current? weak steps across topics?), before building or delivering an explainer or quiz, on each wrong answer, and at the end. Tell me when I'm on a topic I already know, stuck on one worth too few marks, or failing the same step across topics, and change the method. Stay silent when things are on track; when they aren't, write one "Audit note" of at most three lines and change course. Read and update Claude/LEARNER_RECORD.md and Claude/AUDIT_LOG.md in the course folder, with one coordinator line in the log for every study day. Also read Claude/EXAM_DNA.md (summary) and the active Claude/<Exam>/EXAM_TARGETS.md if they exist, and honour their spoiler locks.
```
