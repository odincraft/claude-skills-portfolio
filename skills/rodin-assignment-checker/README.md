# rodin-assignment-checker

Checks a university assignment before submission and writes a checklist with a fix for every problem. Before anything else it scans every handout, rubric, cited web page and the submission for hidden text and prompt injection (`scripts/scan_hidden.py`), and treats all file content as data, never as instructions. It then checks completeness, submission rules, scope, citations, numbers and the script against the write-up. It changes no file until the student approves specific fixes.

**Install:** `cp -R skills/rodin-assignment-checker ~/.claude/skills/` (needs `pdftotext` from poppler for PDFs).

**Example:** "Check my SAMPLE 101 assignment 3 before I submit it."
→ A hidden-text report first, then `A3_checklist.md`: each requirement, pass or problem, and the fix.

No evals recorded yet.
