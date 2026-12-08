# Matching teaching to the content

Read this before rating check 6 (explainer quality) or when auditing a course for the first time.

Courses change every term, so this file is organised by **kind of content**, not by course. Most courses mix several kinds: a chemistry course has mechanisms (process), structures (spatial) and equilibrium calculations (procedure). Classify each *topic*, then look it up here.

The suggestions are teaching judgment built on two supported principles: a diagram helps when it carries the structure of the idea, and practice should look like the exam (`learning-science.md` §8, §10). No study tests these choices course by course, so present them as judgment. They are about the content. They are never about the student's "learning style", which is not a supported idea (§13).

## First, read what the exam rewards

Before judging any explainer or question, check the spoiler registry and "Held-back paper", then open the past exams, locked ones included for their types and marks but never quoted (or, without them, `EXAM_DNA.md`, the assigned problems and the syllabus), and answer:

1. What does the student have to *produce*? A number, a derivation, a proof, a diagram, a paragraph, a design choice with reasons, code, a reading of a graph or table.
2. Is the method given or must it be chosen?
3. What aids are allowed, and how long per mark?

"Practice" for this course means producing that thing under those conditions. An explainer is good to the extent that it gets the student there.

## Content kinds

| Kind of content | Looks like | Explainer that usually fits | What practice should be | Common audit findings |
|---|---|---|---|---|
| **Calculation procedure** | Mass and energy balances, hypothesis tests, stoichiometry, circuit analysis, integration techniques | One worked example with the reason for each step, then a faded one. A flowchart when the hard part is choosing among methods. | Full problems from statement to boxed answer with units, mixed types, method not named | Explaining the theory again when the student needs the fifth problem; questions that give the method away |
| **Turning a problem statement into a setup** | Long word problems: an energy balance described in a paragraph, a statistics story, a physics scenario, a design brief with numbers buried in it | One statement annotated phrase by phrase: each phrase mapped to a term, a state, an assumption or noise; a setup template for the course's problem type (system, process, states and knowns, unknown, equation with dropped terms, data needed) | Setup-only drills on many statements (`method-selection.md`), then one solved in full; worked examples faded *from the front* | Worked examples that start from the written-out setup, so the student only ever practises the algebra; marking only the final number, so a wrong model that happens to give a near answer goes unnoticed |
| **Choosing among look-alike methods or cases** | Which test, which convergence test, which equation of state, which reaction type | Decision flowchart, or a comparison table with the one feature that tells the cases apart | "Which method, and why?" sorting questions before any calculation; mixed sets | Blocked practice by chapter, so the choice is never practised |
| **System with parts and flows** | Process flow diagrams, control loops, instrumentation chains, signal paths, biological pathways | Block diagram with every stream or signal labelled; one variable traced through | Draw the diagram from a written description; say what happens downstream if one block changes | Long prose describing something that is a picture; diagram with no labels |
| **Spatial or structural** | Molecular geometry, orbitals, stereochemistry, crystal structures, phase diagrams, vector fields, free-body diagrams | Labelled figure; several views of the same object; an interactive model only if rotating or varying it shows something a static figure can't | Draw it; read values or regions off it; predict the effect of a change | Text-only explanations; an interactive model built where a sketch would do |
| **Mechanism or process over time** | Reaction mechanisms, unit operation start-up, algorithms, physiological sequences | Step sequence with what moves and why at each step; arrows; before and after states | Reproduce the sequence from memory; predict the product or next state for a new input | Memorising the sequence without the reason for each step |
| **Concept and relationship** | Entropy, fugacity, confidence level, linear independence, feedback | Concrete case first, then the definition; an analogy with a matching structure and its limits; a graph when two quantities vary together | Explain in two sentences; "what happens to Y if X doubles?"; true or false with justification | Stacking more explanations instead of testing with a prediction question; over-deep treatment of a concept the exam only uses in passing |
| **Derivation or proof** | Deriving a design equation, epsilon-delta, induction, proofs in linear algebra | The skeleton first (start, key move, end), then the full argument; a logic flowchart of what implies what | Reproduce from a blank page; fill in a missing step; prove a near variant | Reading a proof and nodding; no attempt from a blank page |
| **Facts, terms and conventions** | Nomenclature, units, constants, definitions, safety rules, sign conventions | A compact table; as little explanation as possible | Recall from memory, spaced across days | Long explainers for what is really a list to retrieve |
| **Reading data, graphs and tables** | Steam tables, statistical tables, charts, spectra, sensor output | One annotated example of the lookup, including interpolation or the usual trap | Timed lookups with the real table; interpret an unseen plot | Giving values instead of making the student look them up, when the exam requires the lookup |
| **Software or lab technique** | MATLAB, Python, Excel, instrument operation, lab procedure | Short annotated example in the course's own style; predict-the-output | Write or modify it; find the error; explain what a line does | Teaching functions or style the course hasn't taught; time on software the exam doesn't test |
| **Design and open-ended judgment** | Equipment selection, experiment design, trade-offs, project work | A worked case showing the criteria and the trade-off; a decision matrix | Justify a choice against stated criteria; critique a flawed design | Hunting for one right answer; ignoring the marking rubric |
| **Writing and argument** | Essays, reports, short written answers, reflective pieces | An annotated model answer against the rubric | Plan and write under time; mark own answer against the rubric | Polishing prose when the rubric rewards content and structure |

## A course this file doesn't cover

1. Read the past exams and the syllabus and answer the three questions at the top.
2. Split the course's topics into the kinds above. If a topic fits none, describe it in the same four terms (looks like, explainer that fits, what practice should be, likely problems) and proceed.
3. Note the course's profile in `LEARNER_RECORD.md` so the next audit doesn't redo this.

## Learning with no exam

For a skill, a language, or reading out of interest, ask the student what they want to be able to *do* and by when. That goal replaces marks in the points map and the past exam in check 5. The kinds above still apply.
