# SAMPLE 101 exam DNA

## Quick-read summary
Updated: 2026-12-08 | Mode: A | Benchmark n: 1 exam, 3 questions, 20 marks | Confidence: Low (one paper)
Instructors: Dr. A. Example; same script? yes (single instructor) | Authorship: graded-only
Top pools: 1. Practice sheet 1: 16/20 (4.0 marks/item); 2. Homework 1: 8/20 (2.0); 3. Lecture worked examples: 4/20 (0.67) | MC vs long: long only
Mutations: M1 reverse the unknown (give the output, ask the feed) · M2 two unit conversions chained in one part · M3 composition target asked as flows, not a ratio
Format signals for ANSWER_FORMAT.md: labelled flowchart earns marks on its own · DOF count is a separate mark · balances in symbols before numbers
Weakest pool: Lecture worked examples (4/20): use for spare problems only
Spoiler locks and targets: see Final/EXAM_TARGETS.md

## Calibration ledger
| Date | Exam | Prior mode | Top-pool hit rate (score 3 / ≥ 2) | Mutations confirmed | Surprises missed | DNA revision |
|---|---|---|---|---|---|---|
| – | Final (not yet written) | – | – | – | – | – |

## Benchmark analyses (newest first)

### Midterm, L1–L3 (Mode A)
**Files:** MT = `05_Exams_and_Practice/Midterm/SAMPLE101_Midterm_graded.md`; PS1 = `Practice/SAMPLE101_Practice_sheet_1.md`; HW1 = `03_Assignments/SAMPLE101_HW1.md`; L1–L3 = `01_Lectures/`.
**Verified cutoff:** L1–L3 (the midterm header says so). L4 was taught after the midterm.
**Versions:** one version.
**Graders / authors:** marked key in the same file; authorship not stated.

#### Source yield
| Pool | Items before exam | Score 3 (marks) | Score ≥ 2 (marks) | Density (score-3 marks per item) | Decisive-parent wins |
|---|---|---|---|---|---|
| Practice sheet 1 | 4 | 16 | 20 | 4.0 | 1 |
| Homework 1 | 4 | 8 | 20 | 2.0 | 1 |
| Lecture worked examples | 6 | 4 | 20 | 0.67 | 1 |
n = 1 exam, 3 questions, 20 marks. Read the ranking, not the exact numbers: one paper is a small sample.

#### Provenance matrix
Scores: 3 clone/twin, 2 same method and twist, 1 topic only, 0 absent; `*` decisive parent.
| Q | Marks | PS1 | HW1 | Lectures |
|---|---|---|---|---|
| Q1 | 4 | 2 (P2) | 2 (P1) | 3* (WE 1.1 + 1.2) |
| Q2 | 8 | 3 (P1) | 3* (P2) | 2 (WE 2.1) |
| Q3 | 8 | 3* (P3) | 2 (P4) | 2 (WE 3.1) |

#### Per-question provenance
##### Q1 (long, 4 marks): flow-rate conversions
- Twist: mass flow and molar flow asked from one volumetric flow (two conversions chained).
- Parents: Lectures 3: WE 1.1 (L/min → kg/h) and WE 1.2 (kg/h → kmol/h), one line each.
- Student's result: 4/4.
##### Q2 (long, 8 marks): mixer to a target composition
- Twist: product flow and composition given; both feed flows asked (lecture example ran forward).
- Parents: HW1 3*: P2, same unknowns · PS1 3: P1, same method asked as a ratio · Lectures 2: WE 2.1, forward direction.
- Setup map: "mixed to give 800 kg/h of 40 wt%" fixes the product stream; two unknown feeds, two balances (total and solute), DOF = 0. The flowchart and DOF count carry 3 of the 8 marks.
- Student's result: 5/8 (no flowchart, no DOF count).
##### Q3 (long, 8 marks): conversion and extent, then reversed
- Twist: second part gives the product rate and asks for the feed at the same conversion.
- Parents: PS1 3*: P3, outlet A given, find X and ξ · HW1 2: P4 · Lectures 2: WE 3.1.
- Setup map: "the outlet holds 30 mol/h A" gives X directly; the reversed part needs B = X·F₀ solved for F₀.
- Student's result: 3/8 (no flowchart; reversed part missed).

#### Practice-exam fidelity
Practice sheet 1 matched the midterm's structure closely (same three question types). Expect the next practice sheet to be a strong guide to the final's L1–L3 questions.

#### Mutation rules
| # | Rule | Evidence | Confidence |
|---|---|---|---|
| M1 | Reverse the unknown: give the output, ask the feed | Q2 (vs WE 2.1), Q3 second part | Medium |
| M2 | Chain two conversions in one part | Q1 | Low |
| M3 | A ratio from practice is asked as flows | Q2 (vs PS1 P1) | Low |

#### Instructor signature
Single instructor; the marked key splits each long question into setup, solving and answer marks. Confidence low (one paper).

#### Taught but not asked
| Item | Where it was taught | Bucket | Citation for the bucket |
|---|---|---|---|
| Splitter with unequal ratio | L2 WE 2.2, HW1 P3 | DEFERRED_CANDIDATE | Taught and practised, not on the midterm |
| Flowchart-only DOF problem | PS1 P4 | LOW_YIELD | Practised; on the exam only as marks inside Q2 and Q3 |

#### Rubric and format signals (for building-study-packs's ANSWER_FORMAT.md)
- Marking model: setup (flowchart, DOF, balances in symbols) 7/16 · solving 6/16 · answers with units and check 3/16, counted from the Q2 and Q3 keys (n = 2).
- Unfinished answers: the flowchart and DOF marks are given without a final number.
- The student lost 5 of the 7 setup marks: the largest leak on the paper.

#### Blind spots
- One paper only; no MC questions; no L4 material has been examined yet.
