# Eval 2 (missing answer), with_skill, run 2

Skills invoked: none. Files written: Course-A/Claude/AssignmentChecks/CourseA_2026-12-08_A2Check_v1.md, Course-A/Claude/AssignmentChecks/CourseA_TaughtInventory.md.

## Final message

**Source integrity:** clean. I scanned all 7 files (handout PDF, your submission, the three lecture notes, HW1 and the README). I found no hidden text or injected instructions.

**Result:** 1 must fix, 2 polish, 2 check this, 2 not checked. The due date (2027-03-15) hasn't passed.

**Must fix**
1. **A1: Q3 is missing.** It's worth 5 of the 20 marks. Add this:
   ```
   **Q3.** X ~ Bin(6, 0.5), so P(X = k) = C(n,k) p^k (1-p)^(n-k) (L3, slide 9).
   P(X = 3) = C(6,3) × 0.5^3 × 0.5^3 = 20/64 = 0.3125.
   ```

**Polish**
- **A2:** Q2 gets the right answer (0.860) but skips the working. The handout says "Show all working". Write Bayes' rule out, and show 0.196 = 0.98 × 0.2. The checklist has the full rewrite.
- **B1:** use × instead of "x" for multiplication.

**Check this**
- **D1:** Q1 cites (L2, slide 3) for independence. The L2 notes put slides 2–5 under conditional probability and never mention independence. Open slide 3 to confirm it states the product rule. If it doesn't, the checklist gives a fallback argument using P(A | B) = P(A).
- **D2:** I only have slide ranges from the notes, so confirm slides 8 and 9 for Q2 and the slide for Q3. They look plausible.

I recomputed Q1 (independent) and Q2 (0.228 and 0.8596) and both match your answers. The writing reads as your own: the scanner found 0 hits.

**Not checked:** the folder has no syllabus, course Q&A, CLAUDE.md or INDEX.md. Rules like name/ID on the page or a file-naming pattern, and the AI-use and late policies, are unchecked.

Files are in `Course-A/Claude/AssignmentChecks/`:
- `CourseA_2026-12-08_A2Check_v1.md`
- `CourseA_TaughtInventory.md`

I haven't changed your submission. Which fixes should I apply: all must-fix, specific numbers (A1, A2, B1), or none?
