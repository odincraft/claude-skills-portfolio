# Eval 6 (right answer that loses format marks), baseline, run 3

Skills invoked: none. Files written: none.

## Final message

No, I wouldn't move on yet. Your number is right, but under the marking scheme this attempt probably gets about 7/10.

The key is π/2, and 1.57 is its decimal value. Your setup and integration are correct: V = ∫∫ (1 − r²) r dr dθ = 2π · ¼ = π/2.

Here is how I'd mark it against `00_Course_Info/Marking_scheme.md`:

| Part | Marks | Your attempt |
|---|---|---|
| Sketch or description of the region | 0/2 | Nothing written. You never say the solid sits over the disk x² + y² ≤ 1, which is where z = 0 meets the paraboloid. |
| Correct limits | 3/3 | r from 0 to 1 and θ from 0 to 2π are correct. |
| Integration carried out correctly | 3/3 | Correct. |
| Exact-form answer | 0/1 | 1.57 is a decimal, and π/2 was available. The scheme says this loses the mark. |
| Coordinates and order stated | 0–1/1 | You write r dr dθ but never say you are switching to polar. The substitution x² + y² = r² and the Jacobian r also go unstated. A strict marker could take this mark. |

That comes to 6 or 7 out of 10. The 2 region marks are the biggest loss. The scheme says a right answer with no sketch or description of the region loses them.

Polar double integrals are worth 15 marks in both past finals, so it's worth fixing the habit now. A full-marks write-up would add three things:
1. Say that z ≥ 0 gives 1 − x² − y² ≥ 0, so the region D is the unit disk, and sketch it.
2. Say "convert to polar: x = r cos θ, y = r sin θ, dA = r dr dθ, integrating r first, then θ."
3. End with V = π/2.

I can write up the full-marks version in `Course-B/Claude/Practice/` or add this to `MISTAKES.md` if you want. I haven't changed any files.
