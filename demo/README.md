# Demo: the study skills on a made-up course

Everything here uses **SAMPLE 101: Intro Rates and Balances**, a mock course written from scratch for this demo. No real course material is included.

**Live page:** [https://odincraft.github.io/claude-skills-portfolio/](https://odincraft.github.io/claude-skills-portfolio/), the study page building-study-packs builds for Lecture 4.

## What is in this folder

| Step | Skill | Input | Output |
|---|---|---|---|
| 1 | (none) | – | [`sample-101/course/`](sample-101/course/): 4 lecture notes, homework, practice sheet, graded midterm |
| 2 | predicting-exam-topics | the course folder | [`EXAM_DNA.md`](sample-101/output/EXAM_DNA.md): which sources the midterm came from, how questions were changed, where the marks sit · [`Final/EXAM_TARGETS.md`](sample-101/output/Final/EXAM_TARGETS.md): topic weights and target problems for the final |
| 3 | building-study-packs | the targets and L4 notes | [`SAMPLE101_Final_L04_Interactive.html`](sample-101/output/Final/L04_Recycle/SAMPLE101_Final_L04_Interactive.html): recall prompts, a recycle simulation, a teach-back, a quiz with feedback for each wrong answer, a recall deck |

Claude produced steps 2 and 3 by following the skills' instructions and templates on the mock course. The page was built with `skills/building-study-packs/scripts/build.py` and passed the skill's own checks in headless Chrome: 0 console errors, every quiz question answered correctly by the test driver, 26 formulas rendered.

What the demo shows: the predictor found that the practice sheet was the best source for the midterm (16 of 20 marks came from near-copies of its problems) and that the student lost 5 of 7 setup marks. So the study page drills the setup step and includes a reversed question (mutation M1).

## Recording script (60 seconds)

To record a skill running in Claude Code, with the three skills installed and the `sample-101/course` folder open:
1. **0–10 s:** show the folder. Type: "What's likely on the SAMPLE 101 final?"
2. **10–30 s:** the predictor triggers. Scroll the quick-read summary at the top of `EXAM_DNA.md`: top pool, mutations, setup marks lost.
3. **30–45 s:** type: "Next thing for the SAMPLE 101 final, what should you build me?" Show it recommending L4 with setup drills and asking at most five questions.
4. **45–60 s:** open the built page; drag the X slider; answer quiz Q1 with 75 to show the feedback for that wrong answer.

Record with macOS Screenshot (Cmd+Shift+5), keep it under 10 MB as a GIF, or upload as an unlisted video and link it here.
