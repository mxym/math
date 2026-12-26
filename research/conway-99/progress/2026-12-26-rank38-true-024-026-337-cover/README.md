# Rank 38 requires a genuine 024, 026, or 337

Zhang, Yongxian

In a hypothetical Conway (99,14,1,2) graph of 7-rank 38, the three genuine marked families 024, 026 and 337 cannot all be absent. Equivalently, every candidate without 337 and without signed-unit 026 contains a true 024. There is no assumption on ordinary 016 or 018, on the number of other mark families, or on any Hoffman coclique, native or otherwise. This is an entire support-face exclusion, not exclusion of rank 38 or of any full 018/026 entry branch.

**Upper bound on the three-absence face.** Write g for the physical positive-charge 121 population, not an averaged extension count. Each 121 has a unique positive edge, and the reflection pairs its two orientations on this same edge. By the [unconditional two-direction theorem](../2026-12-21-all-rank-two-direction-cap/README.md), an edge admits at most two reflection directions, and distinct ones are orthogonal. If W,Z were two on that edge, W−Z is the difference of the two integer markings with the same edge midpoint; it is a nonzero neutral integer field of squared norm 12+12=24. Every such field is unit: if |b_p|>=2, subtracting sign(b_p) d_p gives a field of absolute charge one and squared cost 24+23−14|b_p|<=19, below the charge-one minimum 21. Thus absence of genuine 024 leaves at most one reflection line per edge, giving g<=2*693=1386.

**Lower bound on precisely the same face.** Use the [original global 221-coordinate 016/018/mixed/box atlas](../2026-12-24-rank38-global-small-shelf-prices/README.md), with [mixed-terminal exclusion](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7) and its [shared low shelves](https://github.com/mxym/math/commit/a7d3eb1f). The exact certificate reconstructs in all 221 coordinates
```
g - (500313346818581942975574 / 312182499940601447569)·1
  = sum_{74 rows r} positive rational p_r * r + sum_{30 identities k} rational z_k * k.
```
Thus g>1602 (indeed g>=1604 by evenness), contradicting 1386. No optimization library is required to check any coefficient.

Here is the scope of every exception made in forming those rows. A physical 337 is always genuine, so B=0. A raw 024 is always genuine by the previous paragraph, hence L24=0 and every actual four-source box containing a 024 side vanishes; the certificate uses only three such boxes (20,24,28) in its two 028 sectors and (22,24,26). For 026 absence means **only** absence of signed-unit 026: the complete nonunit transport gives raw unoriented L26=4g, not zero [actual inverse](../2026-12-21-337-original-coclique-price.md), [nonunit provenance](https://github.com/mxym/math/commit/5f21abfdbdc2d6eb9e20c8302c4f9a57eabd22f2), [same 221-normalization](../2026-12-24-rank38-026-redfree-22/README.md). The [signed-unit repeat theorem](../2026-12-24-eta-true026/README.md) gives eta=0 regardless of 016, so every actual 016 split degree n_q<=17. The two needed rows are 17D−E10>=0 and 16E10−2 sum mult16 W>=0: the second is exactly sum_q n_q(17−n_q). Other positive rows in the certificate are original **unrestricted** rows: the atom/compatibility counts, actual pair/box populations, shared count at 32, and the signed/unsigned Gram, degree and moment bounds of the linked 221 atlas. We set the generator's FZ=False throughout: no raw026 absence, no forced 016 absence, no upper limit on g or native J, no 216g or red-free extra row, no native 339/042 estimate, and no assumption about an underlying four-spread enter the lower certificate.

**Independent replay.** Pass the source.zip containing the two original compressed atlas tables (archive SHA-256 3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c), the original [verify.py](../2026-12-24-rank38-global-small-shelf-prices/verify.py) (Git blob 2b5cb49495c2a15f477f313c1927becf56534f7c), and this receipt. Both uncompressed input hashes, all signs, the price identities, and all 221 coordinates are checked.
```
python -I verify.py source.zip original-221-verify.py certificate.json
```


Cold independent replay: PASS, all 221 rational coordinates exactly; 74 positive inequalities and 30 identities.
