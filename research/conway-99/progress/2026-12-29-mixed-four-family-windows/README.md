# Simultaneous two-sided population windows on all six four-family supports of the mixed entrance

Zhang, Yongxian

Assume rank 38 with both true 018 and true 026. Write N,T for the full unoriented, genuine 018 and 026 counts. If only four of the twelve monitored families occur, both counts must lie in **one row**:

|Besides 018 and 026|N interval|T interval|
|---|---:|---:|
|125,020|2,983–3,269|40,982–47,517|
|125,230|2,217–3,137|34,704–55,284|
|121,024|2,840–3,488|31,153–50,865|
|024,020|2,095–5,638|19,695–72,568|
|024,127|2,405–3,544|42,124–64,954|
|024,230|1,840–3,528|40,085–69,891|

In particular outside the union of these rectangles the *whole mixed entrance* needs at least five monitored families. For example either N≥5,639 or T≥72,569 suffices, as do the previously known small-N or small-T exclusions. Rows are necessary population windows, not six constructions; inclusion in a rectangle is not sufficient.

If 337 occurs then there are already at least five families: two genuine neutral markers 018,026, the 337, at least one of disjoint families {125,024} and at least one of {121,020,127,230}, by [the all-palette prices](https://github.com/mxym/math/commit/2d762946f95deebdd7352c646662e6b1b7d73f65). Thus on a four-family mixed face, 337 is genuinely absent, and [the complete Boolean and lower-window proof](https://github.com/mxym/math/commit/dc16b4ee357717cabf2c5000a884ff566244c09a) supplies exactly the six rows and earlier lower bounds.

Each upper endpoint and the two sharpened lower T endpoints above is a literal original-221 rational linear identity plus signed integer rounding. We use the earlier six-face verifier's source rows and the [new physical 024 pool cap](https://github.com/mxym/math/commit/78f1fc18af6bd27d62b2c1f9d00e2e2acabe438a). Specifically a6≤8L24+X+T′ in any rank-38 palette, with X=(16,24,32) and T′=(20,24,28). If 016 and 020 are both absent then each actual 024 owner has n≤8: summing n(n−1)≤7n gives 2(Y+3Z)≤7a6 for Y=(22,24,26), Z=(24,24,24). The same owner's integral (n−j)(n−j−1)≥0 gives the tangent row, with a triple Z charged at each of its **three** 024 positions. All six supports have D016=0. When needed, actual 125 positive edges are ≤2 per field, and actual 127 positive edges are ≤3 per field by [the 127 physical matching inventory](../2026-12-29-genuine127-three-matching/README.md); these are true-field, not raw-field, charges with exactly the original correction as in the six-face verifier.

Run `python3 -IB verify.py` in a complete checkout, or pass the same six inputs as in the six-face proof (atlas zip, base.py, stock.py, mixed upper-envelope verify.py, station replay.tar.gz, canonical flags.py). No optimizer is run. The 14 certificates have 2,053 nonzero rational coefficients. The row names and physical parameters are reconstructed; each inequality multiplier is strictly positive and all 221 residual coordinates are exactly zero. The checker uses the older lower bounds for unchanged lower endpoints; its new bounds alone neither eliminate a whole four-family support nor exclude the mixed entrance.
