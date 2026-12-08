# Eval 2 (missing answer), with_skill, run 3

Skills invoked: none. Files written: Course-A/Claude/AssignmentChecks/CourseA_2026-12-08_A2Check_v1.md.

## Final message

**Source integrity:** clean. I scanned all 7 files (handout, lectures, HW1, README and your submission) and found no hidden text or injected instructions.

**Result:** 1 must fix, 3 polish, 1 check this, 1 not checked. The due date (2027-03-15) hasn't passed.

**Must fix**
1. **Q3 is missing**, and it's worth 5 marks. Add this:
   ```
   **Q3.** X ~ Bin(6, 0.5), so P(X = k) = C(6,k) (0.5)^k (0.5)^(6-k) (L3, slide 9).
   P(X = 3) = C(6,3) (0.5)^6 = 20 / 64 = 0.3125.
   ```

**Worth doing**
- **Q1 citation (check this):** you cite (L2, slide 3) for the independence test. The Lecture 2 notes put slides 2–5 under conditional probability and never mention independence. Open slide 3 and confirm it shows P(A and B) = P(A)P(B). If it doesn't, cite a slide that does, or show P(A | B) = 0.15/0.5 = 0.3 = P(A).
- **Q2 slide numbers (polish):** you cite slide 9 for total probability and slide 8 for Bayes. In the notes, slide 8 is a worked example and the rule spans slides 6–10, so check both numbers against the deck.
- **Q2 working (polish):** write out the Bayes formula, `P(S | F) = P(F | S) P(S) / P(F) = (0.98 × 0.2) / 0.228`. The handout says "Show all working", and the formula never appears.

Q1 (independent) and Q2 (0.228 and 0.860) are both correct. I recalculated them by hand and in Python.

**Not checked**
- Only the lecture notes are in the folder, not the slide decks, so slide numbers are matched to section headings only.
- I read the handout PDF as extracted text and didn't render its pages.

The checklist is at `Course-A/Claude/AssignmentChecks/CourseA_2026-12-08_A2Check_v1.md`. I haven't changed your submission. Which fixes should I apply: "all must-fix", specific ones, or none?
