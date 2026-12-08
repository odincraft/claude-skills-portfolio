# Working with the study skills

Read this when `predicting-exam-topics` or `auditing-study-habits` files exist in `<COURSE>/Claude/`. It says which skill writes which file, the shared spoiler tiers, and how the other two skills shape each step of a run.

## Working with the study skills

> **The predictor models *where exam questions come from*; the auditor decides *what is worth the next hour* (and checks both teacher and predictor against real exams); `building-study-packs` builds *the plan, study packs, and practice*.**

The auditor never edits a pack, the predictor never edits a plan or a pack, and this skill never edits either one's files. Each file has one writer:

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

**Spoiler tiers** (the same tokens in all three skills): `LOCKED_BLIND` (kept whole for a timed mock), `LOCKED_UNIT_CLOSER` (a question is shown only when the student asks for that unit's cold closer) and `OPEN` (free to cite and reuse). **Locked means the questions, not the information:** locked papers are read in full, and their question types, topics, marks, format and twists are used everywhere (they are among the best evidence there is); what is never done before the mock or closer slot is show, quote or clone a locked question, that is, anything with its set-up, functions or numbers (an item that would score 3 against it). A locked question that gets shown, on purpose or by accident, is logged as `USED` with the date (`PF MC10 [USED 2026-12-02]`) in `PROGRESS.md` > "Held-back paper", and is never treated as unseen again. A summary, extract or answer key of a locked paper (a `_sources/` file, a "reference" note another chat wrote) is as locked as the paper itself, and any file a record says not to open (a sealed paper) stays unopened until the student says otherwise. When records disagree about a paper (an older plan allows cold closers, a newer note says look-alikes only), use the stricter tier until the student says otherwise.

How it plays out in a run:
- **Step 0:** the learner record and the last audit shape the choice of lecture and the recommendation in step 0.5. An open "top fix" from the last audit that this run can act on (say, "no past paper attempted yet") is mentioned in the step 0.5 message.
- **Step 0.5:** if the auditor has an Audit note here (wrong lecture for the marks, an explainer that duplicates one that exists, the exam too close for a long read, built packs not yet used), put it at the top of the step 0.5 message, in two or three lines, and let it shape the recommendation. One message, not two. The student can overrule it.
- **Building:** mixed-in quiz questions and Traps boxes draw first on the learner record's struggle areas, and avoid topics on its secure list.
- **Predictor:** a Mode D addendum (new lectures, a forum post) changes future days of the plan only. When a graded exam comes back, the auditor's post-mortem runs first, then the predictor's Mode E.
- **Step 5:** after the report, the auditor's session-end check updates its records from what happened.

Without the other two installed, or before they have run, everything above still works from `PROGRESS.md` and the mistake logs alone.

## Reading the predictor's and the auditor's files (step 0)

If the predictor has run, read the quick-read summary at the top of `<COURSE>/Claude/EXAM_DNA.md` (the rest only when citing a benchmark) and `<Exam>/EXAM_TARGETS.md`. **Check its spoiler registry, and the learner record's "Held-back paper", before opening any exam PDF:** locked papers may be read for their question types, marks and twists, and practice is built on those types, but their questions are never shown, quoted or cloned (look-alikes with new set-ups and numbers only) until the mock, or until the student asks for a unit's cold closer, which is then logged as `USED` with the date. An older exam analysis without the template (e.g. a free-form "exam DNA" or correlation report) counts the same way until the predictor converts it; use it with the confidence it states. If the learner record is older than the newest work, the auditor's session-start check merges it first; that write is the auditor's, even when both run in the same chat. With no `EXAM_TARGETS.md` for a new exam pack, and a graded exam or practice exam from this term in the folder, say once in step 0.5 that running `predicting-exam-topics` first replaces guessed weights with cited ones. **Before recommending anything, read the newest handoff or session notes against the plan:** a rule written later ("practice-final questions stay untouched") beats an earlier plan that allowed it. If two records disagree, follow the newest dated decision by the student (except on spoiler tiers, where the stricter tier wins until the student confirms), name the conflict in one line in the step 0.5 message, and ask.
