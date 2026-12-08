# The interactive practice page

The PDF explainer does the teaching. The interactive page is the **second pass**, used after the student has read the PDF: recall, step through, play with the graphs, test. Don't re-teach the lecture here, and don't crowd the page. If a paragraph would repeat the PDF, replace it with a pointer ("PDF §2, p. 5") and a recall prompt.

**Look and feel (the student asked for this):** clean study notes. One reading column, headings, short paragraphs, thin rules between sections, and small uppercase labels ("Recall first", "Watch out", "Reading the graph"). **No boxes, cards or panels** around content. Light or dark follows the computer's setting. All of this is built into `assets/interactive_template.html`; don't add your own boxed styles.

## Each topic section, in this order
1. `h2` heading, then a `.pdfref` line: PDF section and pages, slides.
2. **Recall first** (`.recall`): one prompt that makes the student retrieve the topic's key formula, rule or definition from the PDF before seeing it. The answer is in `.reveal`.
3. **Recap** (`.recap`): at most 2–3 plain sentences. The minimum needed to use the figure below.
4. **Steps** (`ol.stepper`): the method as numbered steps, revealed one at a time ("say it first"). The student likes these; include them wherever there's a procedure.
5. **Interactive figure** (`figure.sim`) for every hard or abstract idea:
   - a `<canvas>`/SVG plot with ①②③ labels drawn on it;
   - controls in `.controls`, and a live `.readout` with the governing numbers;
   - **`ol.key` "Reading the graph"**: one line per label saying what that part of the graph *means* (e.g. "① shaded area = the p-value: the chance of a result at least this extreme if H₀ is true"). The student likes these; never leave a figure without one;
   - a one-line `figcaption` saying what to try ("Drag n from 5 to 50 and watch the shaded tail shrink").
6. **Watch out** (`.watch`): one line per trap, at most two.
7. Optionally one quick check question (`.q`) on this topic.

Between topic sections, once or twice per page, place a **surprise question** (`.q`) from an earlier lecture the student has studied: no heading, no "review" label, nothing to say it isn't about this lecture. Its feedback names the source ("That was the pooled variance from Lecture 15") and how the student could have recognised it. Skip this if no earlier lecture counts as studied.

After the last topic section, and before the quiz, add a **Teach-back** section (`<section id="teachback">`, linked in the toc). It has one question per Tier 1 idea that the exam asks students to explain or justify, or that is on the struggle list because the *idea* is missing. Most lectures get one; a purely procedural lecture needs none. Each is a `.q` with `class="q teachback"`, `data-type="self"`, `data-bloom="Understand"` and `data-label="Teach-back"`:
- **Stem:** "Close the PDF and don't scroll up. On paper, explain <idea> to a classmate who missed the lecture, in 3–4 sentences." It sits away from the recap on purpose: explaining with the notes in view is rereading, not recall (`learning-science.md` §6).
- **`.scheme` is the rubric:** an `<ol>` of 2–4 points a correct explanation must contain, 1 mark each, each one checkable as there or not ("says the denominator is the standard error σ/√n, not σ"). After the list: "A point counts only if you wrote it, not if you meant it. Got it = every point." Set `data-marks` to the number of points.
- **`.why`:** the usual gaps and misconceptions in explanations of this idea.
- **`.solution`:** a model explanation in plain words, under about 80 words.

The rubric is teaching judgment, not a tested method: its job is to stop a fluent but incomplete explanation from feeling finished (§8). The exercise run reports `TEACHBACK` for a teach-back that isn't `self`, sits inside a topic section, or has a rubric outside 2–4 points.

Then: **Quiz** (between `<!--QUIZ-BEGIN-->` and `<!--QUIZ-END-->`), **Recall deck** (10–20 cards: definitions, formula ↔ meaning, "when do you use…", traps), **My mistakes**, and **Software** last if the course has any.

## Figures
- Plain JavaScript on `<canvas>` or inline SVG; no libraries beyond the bundled KaTeX.
- Take colours from the theme so the figure works in light and dark: `rl.css("--plot-ink")`, `--plot-fill`, `--plot-alt`, `--plot-grid`, `--accent`, `--muted`. Redraw on `matchMedia("(prefers-color-scheme: dark)").addEventListener("change", draw)`.
- Label axes with units. Numbers in the readout must follow the course method (e.g. table values to the course's precision).
- Keep each figure under about 150 lines.

**Numeric helpers.** If a figure needs the normal CDF or table values, use this, which matches printed 6-decimal normal tables exactly. Round z the way the course table does, and check the JS against scipy over the whole table grid in a `checks/` script.
```js
// exact normal CDF (Marsaglia series); PhiTab mimics a z-to-2-dp, 6-dp table
function PhiExact(z){if(z<-8)return 0;if(z>8)return 1;let s=z,t=0,b=z;const q=z*z;let i=1;while(s!==t){t=s;b*=q/(i+=2);s=t+b;}return 0.5+s*Math.exp(-0.5*q-0.91893853320467274178);}
function PhiTab(z){const zr=Math.max(-3.99,Math.min(3.99,Math.round(z*100)/100));return Math.round(PhiExact(zr)*1e6)/1e6;}
```

## Quiz questions
Every `.q` carries:
- `data-bloom` (Recall, Understand, Apply, Analyse, Evaluate) **and** `data-level` (Easy, Medium, Hard, Exam+). Shown together as "Apply · Medium". Exam+ means at or above the hardest past exam question.
- `data-source`: what the question is based on ("Based on ES 4-21(a) and slide 283"), and `data-style`: which past question it imitates ("MT1 Q5 style"), if any.
- `data-marks`, and `data-label` for anything that isn't a plain numbered quiz question ("Q4(a)"). Split multi-part questions into one `.q` per part, each with its own Bloom level and difficulty.
- `data-step` (optional): the step the question tests, in the learner record's words ("bounds", "setup"). Always set it in step trainers and setup drills; the mistakes export carries it, so a synced miss gets its Step filled in without guessing.
- Mixed-in questions from earlier lectures: the source line says what the question is based on ("Based on the normal model, Lecture 5"), but don't flag it as review.

Inside `.explain`, always give all four feedback parts:
- **`.why`: why that answer is wrong.** For mcq and tf, one per wrong choice (`data-for="B"`). For numeric, one per *likely* wrong value (`data-value="-1.53" data-tol="0.01"`), found by redoing the problem with each common mistake (wrong tail, σ instead of σ/√n, rounding too early, units). Add a `data-for="other"` fallback. For written (`self`) questions, the `.why` entries are the common mistakes to check your answer against. The page shows only the one that matches the student's answer; on a correct mcq answer it shows why the other choices are wrong.
- **`.solution`: the full worked solution**, every step and number, as it would be marked.
- **`.scheme`: the marking scheme**, saying where each mark goes.
- **`.review`: where to review**, with a link to this page's section, plus the PDF section and page, slide number and textbook page.

The exercise run reports `MISSING` for any question that lacks bloom, level, source, solution, scheme or review.

The standalone quiz page uses the same questions: `build.py quiz-body <interactive.body.html> <quiz.body.html> TITLE="…"`, then assemble it like the interactive page.

## Build and check
Use the commands in `references/build-and-check.md`: assemble → inline → load check → exercise run. The load check must report 0 console errors. The exercise run must report every question OK, nothing MISSING, and 0 page errors. Then read each figure's readouts against the course method.
