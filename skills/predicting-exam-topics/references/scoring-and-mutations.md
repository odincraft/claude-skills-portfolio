# Scoring, density and mutations

Read this before step 2 (scoring) and step 3 (the model). It holds the 0–3 rubric, the double-counting guard and density, a mutation catalogue by kind of course, the confidence rules, and the drift-check rubric for Mode C.

## Contents
1. The 0–3 provenance rubric
2. Double counting, coverage and density
3. Mutation catalogue (by discipline)
4. Confidence bands
5. Mode C: drift check

---

## 1. The 0–3 provenance rubric

Score each exam question, or each sub-part when parts test different things, against each source pool.

| Score | Meaning | Anchor example |
|---|---|---|
| **3** | Clone or structural twin: same kind of problem, same twist; only numbers, constants, labels or framing changed | Practice midterm "radius and interval of Σ(−1)ⁿ(x+1)ⁿ/(13ⁿ√n)" → exam "Σ(−1)ⁿ(n/2ⁿ)(x−1)ⁿ", same wording and marks |
| **2** | Template adaptation: same core method *and* same distinctive twist, on a genuinely different object, function or case | Lecture helix ⟨cos t, sin t, t⟩ arclength → exam asks the point at a given arclength on a different curve |
| **1** | Topic overlap only: same chapter or concept, no matching structure | A tutorial on Taylor polynomials, when the exam twist is Taylor's inequality under an integral |
| **0** | Absent: the pool doesn't contain the twist at all | |
| **n/a** | The pool's file for that topic is missing (a class not posted, an unreadable scan) | Leave it out of the denominator and list it in Blind spots. A missing file is not a 0. |

**Tie-break between 2 and 3:** would a student who had mastered the source problem recognise the exact first move *and* the trap at once? Yes → 3. They'd need one extra bridge → 2.

**Citation lock:** every 2 or 3 carries `file + page/slide/problem number + the verbatim expression or phrase`. A score you can't cite is a 1 until you've checked. For a locked paper (`LOCKED_BLIND` or `LOCKED_UNIT_CLOSER`), cite file and question number with a short paraphrase of the type and twist instead (no verbatim text, no numbers), so the citation can't spoil the closer.

**Sub-parts:** score parts separately when they come from different places (5a from the practice exam, 5b from a review-session example); otherwise score the question once.

**Non-calculation courses:** the rubric is the same; the "twist" is whatever makes the question that question. In an essay course it is the pairing of readings or the framing of the prompt; in a lab course, the specific error source or calculation; in a code course, the bug pattern or the template being adapted.

## 2. Double counting, coverage and density

The same exam part often scores 3 in several pools (a helix problem in the lectures, the homework and the practice exam). That's real, but it hides which pool actually *predicted* the question.

- **Decisive parent (`*`):** the pool (or pools) that had the twist nobody else had. Mark it with `*` in the matrix and explain it in one line ("RS Ex 6 is the only source with Taylor's inequality applied under an integral"). If several pools all had the full twist, no `*`.
- **Coverage** = marks on the exam whose part scored 3 in that pool. Report a second column for score ≥ 2.
- **Density (return per item)** = coverage at score 3 ÷ the number of items the pool offered before the exam. Example: practice exam 25 marks ÷ 6 questions ≈ 4.2 marks per question; homework 16 marks ÷ 60 problems ≈ 0.27 marks per problem. `scripts/yield_table.py` computes coverage and density from the score matrix; use its numbers. Density is what tells the student where an hour pays most. Count items honestly (questions, numbered problems, worked examples); when you have to estimate, say so. A pool too large to score item by item (a textbook chapter's 150 exercises, a problem bank) is scored on a sample: every k-th item across all its units, at least 30 items, and its density is labelled `est., sampled n/N`.
- **Split by format** when the exam mixes them: MC or short answers often come from different pools than long answers (lecture statements and examples for MC; the practice exam's scaffold for long answers).
- **One item, one count.** When a tutorial or review sheet reproduces a past test question, count it once, in the pool where the student met it, and note the duplication; counting it in both inflates both densities.
- **Image-heavy courses** (organic mechanisms and syntheses, circuits, free-body diagrams): the twist lives in the drawing, so score from rendered pages. Render every page of the benchmark exam and its key; for the pools, render only the pages a text pass, the figure captions or the lecture titles point to, and label any pool scored this way `partial (rendered sample)` under Blind spots rather than scoring it as complete.
- **Pools that existed before the exam only.** A review sheet posted after the exam doesn't count for that exam. Check posting dates inside the files or the LMS, not filenames.

## 3. Mutation catalogue

A mutation is how this instructor turns a source item into an exam item. Name each one found as `M1..Mk` in `EXAM_DNA.md`, with evidence and a confidence tag. The codes below are a vocabulary, not a checklist: record only what the evidence shows, and add new ones.

**Mathematics and engineering calculation**
| Code | What changes |
|---|---|
| M-param | Constants or coefficients changed; scaffold and marks kept |
| M-invert | Given the output, find the input (given the arclength, find the point) |
| M-waived | The part a practice exam said "you don't need to do" is asked |
| M-format-swap | Practice MC becomes a long part, or a long part becomes MC |
| M-running-ex | The lecture's flagship example, permuted or rescaled |
| M-abstract-data | A table, series or set of values replaces an explicit formula, so nothing is differentiated or looked up the usual way |
| M-edge-case | One feature changed that changes the last step (an endpoint test, a boundary, a phase) |
| M-chain | Later parts reuse earlier answers |
| M-distractor | Each MC option is one skipped step or one sign flip |
| M-combine | Two single-skill problems merged into one |
| M-setup-only | "Set up but do not evaluate", or "identify the region from these bounds" |

**Chemistry, reactions, mechanisms, thermodynamics**
| Code | What changes |
|---|---|
| M-swap-species | Reagent, substrate, fluid or species swapped (steam → ammonia; ideal gas → table fluid) |
| M-stereo | Stereochemistry or geometry flipped |
| M-invert | Predict the product ↔ supply the reagent or starting material; given the outlet, find the inlet |
| M-competing | Competing pathway, selectivity or limiting-case trap |
| M-multi-step | A chain of steps or units (one unit → two units in series) |
| M-efficiency | Ideal case taught, real case asked (efficiency, non-ideality, losses) |

**Concepts, life sciences and MC-heavy sciences**
| Code | What changes |
|---|---|
| M-skip-step | Distractor is a skipped step |
| M-negation | "Which is NOT…" / EXCEPT flip |
| M-qual-quant | Quantitative ↔ qualitative ("what happens to Y if X doubles?") |
| M-extreme | Limiting or extreme case |
| M-graph | A familiar lecture graph under a changed parameter |

**Proofs and theory**
| Code | What changes |
|---|---|
| M-hypothesis | A hypothesis dropped or weakened: does it still hold? counterexample? |
| M-converse | Converse or contrapositive asked |
| M-analogue | The same proof trick on an analogous structure |

**Essay, short answer, case studies**
| Code | What changes |
|---|---|
| M-synthesis | Two readings or cases taught separately are combined |
| M-apply | A framework from one lecture applied to a new excerpt or case |
| M-perspective | Perspective swapped; steelman the counterargument |
| M-source-id | Identify a primary-source quote and explain its significance |

**Code and software (MATLAB, Python, R)**
| Code | What changes |
|---|---|
| M-trace | Trace the output by hand |
| M-bug | Find a one-line logic or indexing bug in the lecture's template |
| M-adapt | Adapt one block of a lab or tutorial script to a new constraint |

**Labs and experimental courses**
| Code | What changes |
|---|---|
| M-error-source | Name or quantify an error source for a lab done in the term |
| M-new-data | The lab's calculation on new data |
| M-design-change | "What would change if…" applied to the lab procedure |

## 4. Confidence bands

Tie every rule and ranking to one of three bands. No percentages.

| Band | Needs |
|---|---|
| **High** | The pattern holds across several scored parts (rule of thumb: three or more cases) on at least one same-term or same-instructor exam whose format matches the target exam |
| **Medium** | One or two cases; or several cases but the target exam's format differs (midterm → cumulative final); or a same-instructor exam from an earlier term |
| **Low** | A single case; authorship only inferred from grading; Mode C (no same-instructor exam); or the benchmark and target differ a lot in length and format |

Lower the band one step when the instructor is only known to have *graded* a question, or when a key pool is mostly `n/a`. State `n` (exams, questions, scored parts) next to every summary table.

## 5. Mode C: drift check

With no same-instructor exam, don't build a correlation matrix: there is nothing real to correlate. Instead compare the old course (old syllabus, old exams by other instructors) with this term's.

1. List this term's lectures or topics in order, with the week each was taught.
2. For each topic, flag against the old course: `Added` (new this term), `Removed` (in the old course, not taught now), `Reordered` (taught at a different point, which changes what a midterm can include), `Accelerated/Deepened` (more time, more examples or harder homework now).
3. Tag each old-exam question `In-scope`, `Partial` (topic taught, but at a different depth or with different notation or method) or `Out-of-scope`.
4. Rank this term's topics from the evidence there is: lecture time, number of worked examples, assigned problems, review-sheet emphasis, and anything the instructor said ("this is a classic exam question", "not on the exam"). Label every weight an estimate.
5. Say plainly that the forecast is `Low` confidence and what would raise it: this term's first quiz or midterm (then rerun as Mode A or B).
