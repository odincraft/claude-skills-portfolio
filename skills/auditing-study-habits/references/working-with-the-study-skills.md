# Working with the study skills

Read this when `building-study-packs` or `predicting-exam-topics` files exist in `<COURSE>/Claude/`. It says which skill writes which file, the shared spoiler tiers, and how the auditor steers the other two.

## Working with the study skills

> **The predictor models *where exam questions come from*; the auditor decides *what is worth the next hour* (and checks both teacher and predictor against real exams); `building-study-packs` builds *the plan, study packs, and practice*.**

`building-study-packs` reads `LEARNER_RECORD.md` and the latest audit at the start of each run and uses them to choose the lecture and the deliverables, so keeping those two files current is how the auditor steers it. The auditor never edits a pack, a plan or the predictor's files; each file has one writer:

| File | Written by | Read by | Holds |
|---|---|---|---|
| `<COURSE>/Claude/EXAM_DNA.md` | `predicting-exam-topics` | all three | Quick-read summary, source-pool yield and density, mutation rules `M1..Mk`, rubric and format signals, provenance per benchmark exam, calibration ledger |
| `<COURSE>/Claude/<Exam>/EXAM_TARGETS.md` | `predicting-exam-topics` | all three | Verified cutoff, spoiler registry, topic weights (basis, confidence), named target problems and likely mutations per unit, cut list, blind spots, dated addenda |
| `<COURSE>/Claude/<Exam>/_sources/` | `predicting-exam-topics` or `building-study-packs` (append-only cache) | all three | Plain-text extracts of course PDFs, so no PDF is extracted twice |
| `<COURSE>/Claude/<Exam>/PROGRESS.md` | `building-study-packs` | all three | Pack status, Marks by lecture, held-back paper, mixed review sets, Results, dated notes |
| `<COURSE>/Claude/<Exam>/STUDY_PLAN.md` (or the course's existing plan file, never a second one) | `building-study-packs` | all three | Day-by-day plan from `EXAM_TARGETS.md`, `LEARNER_RECORD.md` and the student's hours |
| `<COURSE>/Claude/<Exam>/…/mistakes_log.md` | `building-study-packs` (the auditor may add a row) | all three | Each mistake, its cause (`Idea`/`Setup`/`Method`/`Slip`/`Format`) and step, the rule in the student's words, `Right again on` dates |
| `<COURSE>/Claude/ANSWER_FORMAT.md` | `building-study-packs` (the auditor may add a format-loss row) | all three | Full-marks layout per question type; format marks lost (the predictor passes rubric cues through `EXAM_DNA.md` and never edits this file) |
| `<COURSE>/Claude/LEARNER_RECORD.md` | `auditing-study-habits` | all three | Course profile, points map, struggle areas and weak steps, recurring questions, secure topics, graded exams, held-back paper, student decisions |
| `<COURSE>/Claude/AUDIT_LOG.md` | `auditing-study-habits` | all three | Full audits (newest first) and coordinator notes |
| `LEARNER_PROFILE.md` (above the term folders) | the student (`building-study-packs` and the auditor propose changes) | `building-study-packs`, auditor | Courses taken, how solid, interests, links that worked |

**Spoiler tiers** (the same tokens in all three skills): `LOCKED_BLIND` (kept whole for a timed mock), `LOCKED_UNIT_CLOSER` (a question is shown only when the student asks for that unit's cold closer) and `OPEN` (free to cite and reuse). **Locked means the questions, not the information:** locked papers are read in full, and their question types, topics, marks, format and twists are used everywhere (they are among the best evidence there is); what is never done before the mock or closer slot is show, quote or clone a locked question, that is, anything with its set-up, functions or numbers (an item that would score 3 against it). Record each paper's tier, and every locked question shown as `USED` with the date, in `LEARNER_RECORD.md` > "Held-back paper". A summary, extract or answer key of a locked paper (a `_sources/` file, a "reference" note another chat wrote) is as locked as the paper itself, and any file a record says not to open (a sealed paper) stays unopened until the student says otherwise. When records disagree about a paper (an older plan allows cold closers, a newer note says look-alikes only), use the stricter tier until the student says otherwise.

How the hand-offs play out:
- **Before it builds** (its step 0.5): run the "before an explainer or quiz" checkpoint against the lecture and deliverables it proposes. Speak up only if the lecture isn't the best use of marks, the explainer duplicates one that exists, the exam is too close for a long read, packs already built haven't been used (then the right answer may be no new pack at all, and you can say that), or the learner record shows a weak step across topics (then the right build is a step trainer for that step, not another lecture pack). Your note goes at the top of building-study-packs's own step 0.5 message, in two or three lines; the 150-word limit is for a note sent on its own. Because that message ends with a question to the student, name the problem you would set ("2025 Q1, timed, closed book") and set it once they answer.
- **After it reports** (its step 5): run the session-end check. Fold synced mistakes and Results rows into the learner record, and move a topic to "secure" only on the evidence rule in `references/records.md`.
- **In a full audit:** judge the packs by what the student has done with them (the Results table), not by how many show PASS. Many packs built and few results is itself a finding under check 3.
- **The predictor:** in Modes A and B its two files are the first source for the points map. Check practice against them (checks 1, 2, 5 and 7), and check the predictor against reality: when a graded exam comes back, run the post-mortem, then hand to its Mode E (`references/exam-postmortem.md`, step 4b).
- **Study plans:** when `building-study-packs` drafts or changes a plan, check it before it is final: hours the logs support (check 7), time following marks and the top pools (check 2), spacing (check 14), a mock early enough to act on (check 11), today's block left alone.

Without the other two installed, or before they have run, the auditor works from the course files alone.

The skills cite the same research, so if advice from a pack and advice from an audit ever conflict, treat it as an error in one of them and say so, don't split the difference.
