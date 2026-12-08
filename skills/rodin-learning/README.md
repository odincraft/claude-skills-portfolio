# rodin-learning

Builds exam study packs from a course's own files, one lecture at a time: PDF explainers with worked and faded examples, interactive practice pages, mini-quizzes with keys, cheat sheets, step trainers for the one step a student keeps failing, and day-by-day exam plans. Keeps an answer-format file so every key is laid out the way the course marks. Part of the rodin trio with rodin-exam-predictor and rodin-learning-auditor, which share one set of record files and rules.

**Install:** `cp -R skills/rodin-learning ~/.claude/skills/` (install the other two rodin skills too for the full loop).

**Example:** "Next thing for the SAMPLE 101 final, what should you build me?"
→ Recommends a step trainer for the step that failed across several topics, asks at most five questions, builds nothing until you answer.

Evals: [`evals/rodin-trio/`](../../evals/rodin-trio/). KaTeX in `assets/katex/` is MIT-licensed (see its LICENSE).
