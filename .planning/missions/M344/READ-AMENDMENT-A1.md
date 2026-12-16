Read: CONSISTENT

Date: Wed Dec 16 06:41:28 PM CET 2026. Fresh read of `.planning/missions/M342/PREREGISTRATION_RANK3_AMENDMENT_A1_20261216.md` (commit 10d1e205).

## Checks

- (a) Quotation: PASS. "Within ± 10 s.d. of the fit" matches the M344 page (Rulings in effect) and the M342 status log line of 15:53. Card "Golden events: what next?", second question, 2026-12-16 15:25:40 are all given. The consequence text matches the M344 page word for word; the M342 log carries it only in paraphrase, which agrees.
- (b) M342's word: PASS. § 2 says it stays "undefined" and that no M342 number is re-read. REPORT-R1 and GOLDEN_READOUT both read UNDEFINED.
- (c) Parent: PASS. md5 is e27fe6e19fa898806fbc3ca052d141a7. The log shows one commit, 3d8a4b7c (M342's own registration). Commit 10d1e205 touches only the amendment, CLOCK.txt and THREAD.md.
- (d) Nothing added: PASS. § 3 is labelled DRAFTER-DERIVED, "not the owner's words". The points j, σ, the MAP's population, the comparison, 0.1 nat, the fallback, the one refit and the no-golden-hosts rule are all in Scope item 1. Two phrases are not there and change nothing: "with the new σ" follows from the refit, and § 3.4 restates the parent's UNDEFINED rule.
- (e) Usable: PASS. Points, reference s.d., compared quantity, tolerance, fallback, refit and failure outcome are each fixed. A failed check at the new MAP falls under § 3.4.

## Nits (no change required)

1. § 4 says the unregistered comparison "held within ± 40 s.d.". That is true of the doubled grid only (doubled to fourfold). The standard grid failed at ± 40 (2.3e+03 and 5.5e+02 nat) and held to ± 20. "There" also reads as if it pointed at h = 0.5 and 1.0. § 4 is context, and both grids hold at ± 10.
2. § 2's "get a defined word" is the card's promise. § 3.4 and the parent's other rules can still give UNDEFINED. The operational text governs.
3. The parent runs the grid check before the MAP. The new check needs h_MAP and σ, so it must follow the fit. This is implied, not said; a later registration should state the order.
4. "Every fit with golden hosts" (also Scope item 1's words) would include each band set and any golden-only fit, where M342 checked seed61000 only. A later registration should budget for this, or say which fits it covers.
