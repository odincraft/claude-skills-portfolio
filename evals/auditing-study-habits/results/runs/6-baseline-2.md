# Eval 6 (right answer that loses format marks), baseline, run 2

Skills invoked: none. Files written: none.

## Final message

No, that's probably not full marks. Your math is right, but the marking scheme says a decimal answer and a missing region description both cost marks. I'd put it at about 6–7 out of 10.

Your integral is correct, and 1.57 is the decimal for the key's π/2. Here is how the 10 marks split under `00_Course_Info/Marking_scheme.md`:

| Part | Marks | Your attempt |
|---|---|---|
| Sketch or written description of the region | 2 | 0. You never say the region is the unit disk, where the paraboloid meets z = 0 at r = 1. |
| Correct limits of integration | 3 | 3 |
| Integration carried out correctly | 3 | 3 |
| Final answer in exact form | 1 | 0. "1.57" is the decimal where π/2 was possible, and the scheme names this case. |
| Coordinates and order of integration stated | 1 | 0 or 1. You use r dr dθ but never say you switched to polar. |

Your own mistake log shows no pattern of dropping the region description or exact form, but the scheme makes both cheap to lose. To fix it, write these lines before integrating:

- "Region: z = 0 gives x² + y² = 1, so D is the unit disk. Switch to polar, integrate r first, then θ."
- End with V = 2π · ¼ = **π/2**.

You can move on from the calculus. I'd redo the write-up once in full form first, since it takes about a minute and the lost marks were all about presentation. I can add this as an entry in `Claude/MISTAKES.md` if you want.
