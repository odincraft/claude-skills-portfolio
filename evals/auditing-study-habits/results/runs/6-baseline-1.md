# Eval 6 (right answer that loses format marks), baseline, run 1

Skills invoked: none. Files written: none.

## Final message

Not full marks. Your math is right, but you'd lose about 3–4 of the 10 under the marking scheme.

1.57 is π/2 as a decimal, and π/2 is the key. Your integration is correct: 1/2 − 1/4 = 1/4, and 2π × 1/4 = π/2.

Here is how I'd mark it against `00_Course_Info/Marking_scheme.md`:

| Part | Marks | Why |
|---|---|---|
| Sketch or description of the region | 0/2 | There is no sketch or sentence. The scheme says a right answer without one loses these 2 marks. |
| Correct limits | 3/3 | r from 0 to 1 and θ from 0 to 2π are right. |
| Integration | 3/3 | The steps are correct. |
| Exact-form answer | 0/1 | 1.57 is a decimal, and the scheme says a decimal loses this mark when an exact form exists. |
| Coordinates and order stated | 0–1/1 | You never say you're switching to polar coordinates or that the order is dr dθ. A marker may infer it from `r dr dθ`, but don't count on it. |

That puts you at roughly 6–7 out of 10. Getting the final number right doesn't earn the marks for presentation.

To fix the attempt, I'd add these four things:
1. State "polar coordinates, x = r cos θ, y = r sin θ, integrating r first and then θ".
2. Describe the region: the paraboloid meets z = 0 where x² + y² = 1, so the region is the unit disk, and that is why r goes from 0 to 1.
3. Write the answer as V = π/2.
4. Show the intermediate step z = 1 − r² and the Jacobian r.

Polar and triple integrals together carry about 45–47 marks on these finals, so this habit is worth fixing before you move on. Ten minutes rewriting this answer in full form should be enough, and then you can move on. I can edit `Q3_attempt.md` with the corrected write-up if you'd like, or log this in `Claude/MISTAKES.md`.
