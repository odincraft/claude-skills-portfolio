# Exam study plan

Read this when `predicting-exam-topics` has just written `<Exam>/EXAM_TARGETS.md`, or when the student asks to build, update or re-plan the days left before an exam. The plan says what to do on each day; the packs are what they do it with. The plan is only worth having if the student can actually follow it, so it is built from the hours they really study, not the hours they wish they had.

## 1. Read first

- `<Exam>/EXAM_TARGETS.md`: topic weights, source priority stack, named target problems, cut list, deferred candidates, spoiler registry, and any dated addenda (the newest addendum changes what's above it).
- The quick-read summary of `EXAM_DNA.md`: confidence band and mutation rules.
- `LEARNER_RECORD.md`: struggle areas, weak steps across topics, recheck list, secure topics, the student's decisions, held-back paper.
- `PROGRESS.md`: what's built, the Results table (what has actually been studied), Marks by lecture.
- The exam date and time, and every other exam in the same period (a plan for one course can't take hours another course needs). With several exams close together, use the auditor's term triage (`TERM_TRIAGE.md`) for the split of hours between courses; if there is none, say the split is an estimate and offer the triage.
- The course's **existing plan file**, if there is one (a roadmap page, a "revised plan" note, a calendar the student made). There is only ever one plan per exam.

With no `EXAM_TARGETS.md`, plan from the learner record's points map and "Marks by lecture", and say the weights are estimates.

## 2. Hours

Ask how many hours the student can study on each day left, in the one step 0.5 message. If they don't say, take the median length of their recent sessions (from `AUDIT_LOG.md` coordinator lines, `PROGRESS.md` Results and handoff notes) and plan no more than that. With no logs at all, plan 2 h on free days and less on days with another exam, label it a default, and ask. A full mock is the one block allowed to run longer: it takes the exam's real length, on a day with room for it. A plan of 4 h a day for a student whose logs show 2 h sessions fails on day one, and a plan that has failed stops being used. Leave about a fifth of each day unplanned for overrun, and keep the evening before the exam light: one short recall pass and the night-before sheet.

## 3. Where the plan lives

Update the existing plan file in its own format if there is one; otherwise create `<COURSE>/Claude/<Exam>/STUDY_PLAN.md` from the template below. If `PROGRESS.md` has to be created for a plan-only run, leave its pack status table empty rather than filling it with `skipped`. Never write a second plan next to an existing one: two plans means neither is followed.

## 4. Freeze today

When a plan is already in use, **leave today's block exactly as it is** and change only future days, unless the student asks to change today. A student halfway through today's work shouldn't come back to find it rewritten. Every change gets one dated line in "Changes" (what moved, why, and from which source: `EXAM_TARGETS.md` addendum, a mock result, the auditor), which is also what the auditor's check 7 looks for.

## 5. Filling each future day

1. **Order by marks × gap:** units with the most marks and the weakest status go first. With no learner record, take the gap from the mistake logs, quiz and mock scores and `PROGRESS.md` Results; with none of those either, ask the student in the step 0.5 message to rate each unit strong / shaky / not started, and until they answer order by marks alone and say so. A secure unit gets recall only; a weak unit worth little goes to the parking lot after two focused attempts (`method-selection.md`, "Signals").
2. **Name the work.** Every block names target problems by their ID in `EXAM_TARGETS.md` (`L29 p1`, `PM Q4 → M-invert`), from the highest-yield pools first, never "review chapter 15". Practise the named mutation, not only the textbook version.
3. **Weak steps get their own block.** A step on the learner record's "Weak steps across topics" list gets a step trainer early (it pays across several units), then mixed items later.
4. **Space and mix.** Bring each weak or earlier unit back on at least two later days, mixed with other units. On a cumulative exam, put earlier units in the first days, not the last night.
5. **Mocks.** Put a full timed mock at least two days before the exam (so its mistakes can still be worked on), using a `LOCKED_BLIND` paper if there is one, and mark the day after it for its mistakes. Sit it at the exam's time of day where the hours allow (an evening exam gets an evening mock). Count days by start time: the morning of an evening exam is for the night-before sheet and light recall, not a mock or new material. Unit closers (`LOCKED_UNIT_CLOSER`) go at the end of their unit's last block; log each one `USED` when it is shown.
6. **Parking lot.** List what is cut (`CUT`, with citation), what is skipped unless time is left (`LOW_YIELD`, parked topics), and the `DEFERRED_CANDIDATE`s that get one quick pass.

## 6. Auditor check, then finalise

Before calling the plan final, run it past `auditing-study-habits`'s checks (or do them yourself if the auditor isn't installed): hours realistic (check 7); time follows marks and the top source pools (check 2); spacing to the exam date (check 14); a mock early enough to act on (check 11). Put any note at the top of the plan message and fix what it finds.

## 7. Template: `STUDY_PLAN.md`

```markdown
# <COURSE> <Exam> study plan

Exam: <weekday YYYY-MM-DD, time> · Hours per day: <from the student / from logs: median X h> · Built from: EXAM_TARGETS.md (<mode>, <confidence>), LEARNER_RECORD.md (updated <date>)

| Day | Hours | Block | Named work (IDs) | Why |
|---|---|---|---|---|
| <Fri 12-05> | 2 | Step trainer: bounds | 15 bounds-only items, then L29 p1 timed | weak step across 5 topics, ~30% of marks |
| … | | | | |

## Mocks and closers
- <date>: full mock on <file> (LOCKED_BLIND), timed, closed book; <next date>: its mistakes
- Unit closers: <unit> → <closer ID> (LOCKED_UNIT_CLOSER)

## Parking lot
- Cut: <item> (<citation>)
- Only if time is left: <item>
- One quick pass: <deferred candidate>

## Changes (newest first)
- <YYYY-MM-DD>: <what moved> because <why> (source: <…>). Today left as it was.
```

## 8. Final review packs (when the student asks)

Once every lecture is PASS, or as soon as the exam is a week away, whichever comes first, offer an exam-wide set: a timed full-length mock exam in the exam's real format (the held-back past paper if there is one, taken under real conditions), mixed across all lectures and weighted like the exam, with a key; a combined cheat sheet; and a "night before" sheet built from all mistake logs.
