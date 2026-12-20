# Two whole minimum-edge classes of the low-score six-prism star

Zhang, Yongxian · 2026-12-20

This combines the necessary-low-edge theorem and the independent rank-defect continuation. It concerns the rank-38 six-prism old wing only. There are 36 wing centres, at least one with the five matched one-contact exterior edges having total score at most 18; choosing its minimum edge, breaking ties only by the normalized edge class, leaves 12 possibilities. See `2026-12-20-rank38-six-prism-low-star-coverage.md` for the inequality, normalization, exact old pair quotas, and completeness of the other eight ports. Under the stated low-score centre and minimum-edge selection, the following two marked edge types have no complete realization, even with the third port unspecified:

|class|normalized first two words|third-port representatives|rank 7|rank 6|rank 5|
|:--|:--|--:|--:|--:|--:|
|BKLPP|002244 / 014533|18|8072|41|0|
|DLLNO|002244 / 051433|22|30993|209|1|

The ranks are of the seven-dimensional complement to the old 31-space inside the global 38, not the rank of the whole graph. Each shown rank-7 or rank-6 full ten-word star has an old pair requiring more distinct unselected far words than its remaining compatibility bank supplies. There may be 50 or more words overall; a shortage for one *specified* common-neighbour quota suffices. The lone rank-5 star (third index 3 of DLLNO) is not rejected by that argument.

**The exceptional rank-5 input.** Its sorted ten port-wise word indices are `[0,171,396,811,288,271,736,715,558,861]` in the public star code's ordered 960-word centre bank. Its mate list by port is `[3,2,1,0,7,6,5,4,9,8]`. Directly forming all 49 marks gives rank 36 and nonsquare determinant 3. In the remaining binary quadratic space the Witt index is one. The old coefficient radical can therefore map into a space of dimension at most one; for every possible later contact, the vector of missed old pairings (after old nonsingular-pivot projection) is either zero or on a common projective ray. If all are zero, keep every zero-pairing word compatible with its norm; only nine distinct words survive, versus 50 needed. Otherwise the allowable nonzero pairing vectors must be collinear; there are 400 rays actually realized among the available words. A word with zero pairing against a nonzero isotropic line must have zero residual norm since that line is its own orthogonal in dimension two. No zero-pairing word satisfies that extra condition here. For each realized ray give it *all* its own possible physical words with arbitrary residual norm, an upper bound. None of these 400 fronts has enough independent allowable contacts to cover the 50 distinct vertices and all old pair demands. The exceptional star is closed. No numerical cutoffs or missing charts count as a rejection.

**Full replay.** Publish together these siblings (same folder): `...-six-prism-low-star-coverage.md`, `...-six-prism-necessary-edge-types.md/.py/.json`, `...-six-prism-low-star-kernel.js`, `...-six-prism-low-star-simple-kernel.js` (optional independent pruning schedule), `...-six-prism-low-star-driver.py`, `...-six-prism-low-rank-star-fallback.py`, `...-six-prism-low-star-BKLPP.json`, `...-six-prism-low-star-DLLNO.json`. Prefix of every ellipsis is `2026-12-20-rank38`.
```sh
python3 2026-12-20-rank38-six-prism-low-star-driver.py 0 1 BKLPP
python3 2026-12-20-rank38-six-prism-low-star-driver.py 0 1 DLLNO
python3 2026-12-20-rank38-six-prism-low-rank-star-fallback.py '{"rows":[0,171,396,811,288,271,736,715,558,861],"match":[3,2,1,0,7,6,5,4,9,8]}'
```
The first two use Node and Python standard libraries; the fallback also needs NumPy. On the exceptional command expect rank 36, disc 3, Witt index 1, one zero front and 400 nonzero rays, no live front. Optional fifth positional argument to the driver selects a zero-based third index (e.g. append `3` to the DLLNO driver command). Compare counts and per-branch digests; seconds are advisory. The [next three classes](2026-12-20-rank38-six-prism-low-star-next-two.md) bring the total to five of twelve. Six-prism roots overall and global rank 38 remain open.
