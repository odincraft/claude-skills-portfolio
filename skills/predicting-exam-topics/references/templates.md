# Templates

Copy-ready layouts for the predictor's two files and the chat briefing. Keep the headings exactly, because `building-study-packs` and `auditing-study-habits` look for them. Leave a section in with "None" rather than deleting it, so a later run can tell "checked, nothing found" from "never checked".

## Contents
1. `<COURSE>/Claude/EXAM_DNA.md`
2. `<COURSE>/Claude/<Exam>/EXAM_TARGETS.md`
3. Chat briefing

---

## 1. `<COURSE>/Claude/EXAM_DNA.md`

One per course. It describes how this course's instructor builds exams, and grows with each exam (Mode E). The quick-read summary is what the other skills read every session, so keep it to 15 lines or fewer and keep it current; everything below it is detail for when a finding has to be cited.

```markdown
# <COURSE> exam DNA

## Quick-read summary
Updated: <YYYY-MM-DD> | Mode: <A/B/C> | Benchmark n: <X exam(s), Y parts, Z marks> | Confidence: <High/Medium/Low>
Instructors: <names; same script? yes/no/unknown> | Authorship: <stated / graded-only / unknown>
Top pools: 1. <pool>: <score-3 marks>/<total> (<density> marks/item); 2. <…>; 3. <…> | MC vs long: <one line, or "same">
Mutations: M1 <one line> · M2 <…> · M3 <…> · M4 <…> · M5 <…>
Format signals for ANSWER_FORMAT.md: <1> · <2> · <3>
Weakest pool: <pool> (<score-3 marks>/<total>): use for spare problems only
Spoiler locks and targets: see <Exam>/EXAM_TARGETS.md

## Calibration ledger
| Date | Exam | Prior mode | Top-pool hit rate (score 3 / ≥ 2) | Mutations confirmed | Surprises missed | DNA revision |
|---|---|---|---|---|---|---|

## Benchmark analyses (newest first)

### <Exam name, date> (Mode <A/B>)
**Files:** <short names → full paths, once, so the rest can use short names>
**Verified cutoff:** <what was in scope, with the in-course evidence: lecture page, transcript, due dates, LMS posting dates>. Taught before the exam but excluded: <…>.
**Versions:** <V1 vs V2 diff, or "one version">
**Graders / authors:** <who graded what (source, date)>. Authorship <stated / not stated>.

#### Source yield
| Pool | Items before exam | Score 3 (marks) | Score ≥ 2 (marks) | Density (score-3 marks per item) | Decisive-parent wins | MC: score 3 | Long: score 3 |
<!-- Name the last two columns after this exam's own formats (short answer / long, proof / computation, individual / group paper); with one format only, drop them. -->
|---|---|---|---|---|---|---|---|
n = <exams, questions, scored parts>. <One line on how to read it: e.g. "ranking strong, exact numbers soft".>

#### Provenance matrix
Scores: 3 clone/twin, 2 same method and twist, 1 topic only, 0 absent, n/a file missing; `*` decisive parent.
| Q | Marks | <Pool 1> | <Pool 2> | … |
|---|---|---|---|---|

#### Per-question provenance
##### Q<n> (<format>, <marks>, <grader>): <skill in a few words>
- Exam: <exact prompt or expression; versions> (for a locked paper: the question type and twist in a short paraphrase, no verbatim text or numbers)
- Twist: <what makes it this question>
- Parents: <pool score: file p/problem "verbatim">, one line each, highest first
- Setup map (word problems): <the phrases in the statement that decide the system, the balances or equations, and the givens; the trap that carries its own marks>
- Student's result: <marks, from the marked paper or mistake log, if known>

#### Practice-exam fidelity
<Structure, difficulty, waived parts, surprises; what this says about trusting the next practice exam.>

#### Mutation rules
| # | Rule | Evidence | Confidence |
|---|---|---|---|

#### Instructor signature
<Shared script or not; who seems to write what; grader ≠ author note; confidence.>

#### Taught but not asked
| Item | Where it was taught | Bucket (CUT / LOW_YIELD / DEFERRED_CANDIDATE) | Citation for the bucket |
|---|---|---|---|

#### Rubric and format signals (for building-study-packs's ANSWER_FORMAT.md)
- Marking model: <share of a long question's marks by kind of step, e.g. setup 50% · solving 30% · answer and units 20%>, counted from <which marked solutions or schemes, n>
- Follow-through: <carried errors penalised again or not, with the question>
- Unfinished answers: <what scored without a final number, with the question>
- MC: <penalty for a wrong answer or not; marks per MC vs long part>
- Graders: <who marked what; what each was strict on>
- <where partial credit was given or taken, with the question>

#### Blind spots
- <missing files, unread pages, small n, unknowns>
```

## 2. `<COURSE>/Claude/<Exam>/EXAM_TARGETS.md`

One per upcoming exam. It turns the DNA into what to practise for *this* exam. Mode D adds dated addenda at the bottom without rewriting the sections above them.

```markdown
# <COURSE> <Exam> targets

Exam: <weekday YYYY-MM-DD, time> · <length> · <format: e.g. 12 MC + 6 long> · Aids: <…> · Cumulative: <yes/no>
Mode: <A/B/C> · Updated: <YYYY-MM-DD> · Built from: EXAM_DNA.md (<benchmark list>)

## Spoiler registry (held-back papers)
| File | Tier (LOCKED_BLIND / LOCKED_UNIT_CLOSER / OPEN) | Purpose | Used questions |
|---|---|---|---|
| <path> | LOCKED_BLIND | Timed mock on <date> | none |
| <path> | LOCKED_UNIT_CLOSER | Cold closer per unit | PF MC10 [USED 2026-12-02] |
Rules: locked papers are read in full and their question types, marks and twists are used; their questions are never shown, quoted or cloned and their numbers never reused. A LOCKED_UNIT_CLOSER question is shown only when the student asks for that unit's closer, then added to "Used questions" with the date; a LOCKED_BLIND paper is shown only whole, as the timed mock. A paper marked "sealed: not read" stays unopened.

## Verified scope and cutoff
- In scope: <…> (source: <lecture page / announcement, date>)
- Excluded: <…> (source)
- Instructor notes: <forum or announcement, date: what was said>

## Source priority stack
1. <pool>: <why, with coverage and density> (<MC / long / both>)
2. …

## Topic weights (for PROGRESS.md and LEARNER_RECORD.md)
| Unit / lecture | Est. share of marks | Basis | Confidence | Current status |
|---|---|---|---|---|
| <unit> | <~15%> | <benchmark items, practice exam slots, lecture time; "estimate"> | <H/M/L> | <weak / in progress / secure / not taught, from LEARNER_RECORD.md> |

## Target problems by unit
### <Unit> (<lectures>) · status: <…> · est. <share>
- <file p/problem #: short identifier> → likely <M-code>: <the change to expect> · <MC / long>
- …
- Cold closer: <closer ID only, e.g. "PF Q15", never its text> (<tier>)

## Deprioritise and cut list
| Item | Where | Bucket (CUT / LOW_YIELD) | Source citation |
|---|---|---|---|

## Deferred cumulative candidates
| Item | Where taught | Why it may come back |
|---|---|---|

## Blind spots and missing files
- <…>

## Addenda (dated, Mode D; newest first)
### <YYYY-MM-DD>: <what arrived>
- New: <file> → <targets added, with IDs and likely mutation>
- Changed: <weights or cut list moved, and why>
- Unchanged: benchmark scores above.
- For the plan: <which future days this affects; today stays as it is>
```

## 3. Chat briefing (about 400 words at most)

```markdown
**<COURSE> <Exam>: exam DNA (Mode <X>, n = <…>, confidence <band>)**

What the evidence says:
1. <finding with marks and density>
2. …
(3–5 findings)

Where an hour pays most:
1. <pool>: <one line>
2. …

Blind spots: <the two or three that matter most>

Spoiler locks: <file → tier>, <…>

Ready for building-study-packs to <build / update> your <Exam> plan for <future dates> (today stays as it is)?
```
