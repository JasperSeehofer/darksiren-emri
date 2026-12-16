# PREREGISTRATION — Rank 3: amendment A1, where the grid check is asked when golden hosts are in the fit

*Dated 2026-12-16, written by mission M344 (item 1). Parent:
`.planning/missions/M342/PREREGISTRATION_RANK3_20261216.md`, md5 `e27fe6e19fa898806fbc3ca052d141a7`,
not edited; no M342 file is edited. Never edited after its commit; a further amendment is a new dated file.*

## 1. The owner's words

Next-step card "Golden events: what next?", answered 2026-12-16 15:25:40, second question (where the grid
check is asked when golden hosts are in the fit). His answer, exactly:

> "Within ± 10 s.d. of the fit"

The consequence text the card showed him with that answer:

> "A dated amendment and a fresh read follow. This round's word stays "undefined"; later rounds with golden
> hosts get a defined word."

"This round" there is M342.

## 2. What stays

- **M342's calibration word stays "undefined".** This amendment re-reads no M342 number and gives M342 no
  other word.
- **Later rounds with golden hosts get a defined word.** It applies to fits with golden hosts registered
  after this amendment's commit.
- Fits without golden hosts keep M320's rule: ln L at h ∈ {0.5, 0.73, 1.0}, fiducial population.

## 3. Operational text (DRAFTER-DERIVED, from the mission page; not the owner's words)

For every fit with golden hosts registered after this amendment:

1. The registered grid check of M342 item 2 is asked at h = h_MAP + j·σ, j ∈ {−10, −5, 0, +5, +10}, with the
   other parameters at the MAP, instead of at h ∈ {0.5, 0.73, 1.0}. σ is the fit's own Laplace marginal s.d.
   of h (reference named, C-21).
2. Unchanged: what is compared (ln L on the grid in use against ln L on doubled nodes and width), the
   tolerance (0.1 nat at every point), and the fallback (if the standard grid fails, the doubled grid serves
   and is checked the same way against its own doubling).
3. If the doubled grid serves, the MAP is refitted on it and the check is asked once more at the new MAP, with
   the new σ.
4. A check that fails on the doubled grid too leaves the word UNDEFINED, as in the parent.

## 4. Why (context, not a rule)

M342's check failed only at h = 0.5 and 1.0, more than 60 s.d. from its fit, where golden events sit on the
numerator's 1e-300 floor; an unregistered comparison there held within ± 40 s.d.
(`results/rank3_r1_20261216/GOLDEN_READOUT.md`, § Grid check).
