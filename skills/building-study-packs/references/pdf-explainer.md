# The PDF explainer

A printable, self-contained teaching document for one lecture, about 8–15 pages. Write only the body (everything inside `<body>`, using the box classes shown in `assets/explainer_template.html`), then:
Build, print and view it with the commands in `references/build-and-check.md` (assemble → inline → headless Chrome `--print-to-pdf` → `pdftoppm`).
Long `.theory` boxes may split across pages; worked examples stay whole unless you add `breakable` to their class. If a page is mostly blank, split a long box or add `breakable`, then rebuild. Math is LaTeX between `\( … \)` (inline) or `\[ … \]` (display), rendered by KaTeX. Figures are SVG or PNG files made with matplotlib and saved in a `fig/` folder next to the HTML.

## Front matter (page 1)
1. **Title:** "Lecture N: <topic>", with a subtitle naming the exam and its date.
2. **Sources line:** course, lecture, slide range, professor; textbook, sections, pages.
3. **How to use this explainer** (3–5 sentences): what's in scope and what's left out (and why), how each topic is ordered, and the instruction to try every "Guess first" and faded example *before* reading on.
4. **Topic table:** topic, slides/pages, priority tier. Below it, one line saying the tiers are your judgment and what they're based on.

## Each topic, in this order
| Element | Box class | Content |
|---|---|---|
| Heading | `h2` | "N. Topic name (slides a–b)" |
| Guess first | `.guess` | One question on the topic's key idea or classic misconception. Its answer appears in the section. |
| Theory | `.theory` | The idea in plain words, concrete case first. Definitions with symbols. Cite slides. |
| Breakdown | inside `.theory` | Under each key formula, what each term is *for* and its units. |
| Steps | `.steps` | The procedure as numbered steps, in the course's order and notation. |
| Figure | `figure` | Wherever the slides use a picture, region or graph; redrawn if the slide figure doesn't extract. |
| Worked examples | `.worked` | (a) the lecture's own example re-done in full in a new context; (b) an easy-numbers version; (c) a professor-solved assigned problem with its source. Each step gets a "why" note. |
| Seen before (optional) | `.box` | At most one per topic, only where the profile shows a real structural match. Starts with a recall prompt, then the mapping and where it stops holding. Headed "Seen before · not examinable". See `references/connections.md`. |
| Traps | `.trap` | 2–5 bullets: logged mistakes from earlier work, misconceptions the slides warn about, unit and sign traps. |
| Check | `.guess` style | One quick retrieval question at the end of the topic, with its answer at the back. |

Synthesis sections (a full procedure that ties the topics together, the faded example, practice, answers) don't need their own Guess first or Traps box; their traps are the earlier topics' traps.

## After the topics
- **Full-procedure section** if the lecture builds to one method: a single **faded example** (blanks to fill; answers at the back). Blank the steps the student is weak on, not just the last ones: if the logs show Setup mistakes, the blanks start at the setup (system, states, knowns, equation) and the later algebra is worked.
- **Practice:** the professor's assigned problems for this lecture's content only, with the source and page. Mark which have posted solutions, and give final answers at the back (recomputed by you, and checked against the professor's where they exist). List the assigned problems you excluded because they're outside this lecture.
- **Software:** calculator key sequences, and the course's software commands for this lecture, only as taught. This section comes last.
- **Exam aid notes** (if the course allows annotated textbooks, crib sheets or post-its): what to write where, within the allowed budget.
- **Answers:** guess-first answers, check answers, faded-example blanks, practice final answers.

## Quality bar
- Every formula and example cites a slide or page.
- Worked examples show every algebra step the exam would expect, with units and the course's significant-figure rule.
- No content from outside the slide range. If a needed prerequisite comes from an earlier lecture, give a 2–3 line recap and point to that pack.
- Page breaks don't split a worked example or a box (the template sets `break-inside: avoid`).
