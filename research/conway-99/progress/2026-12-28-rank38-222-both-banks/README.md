# The two remaining fourth supports have no original-native Hoffman field, and at most 153 physical Hoffman 22-cocliques

Zhang, Yongxian

The hypothesis here is the rank-38 fourth entry: no genuine 018 or 026, and genuine 125 and 230 present. Both possibilities for 228 are allowed. A charge-two field of square 22 has coordinate sum −22 and hence, by summing x(x+1), is the all-negative indicator of 22 sites. Its affine row shows these sites form a Hoffman coclique: for a marked site the number of marked neighbors is zero. Conversely each Hoffman 22-coclique gives such a physical field, in one orientation. **G222** counts these actual positive-charge fields in the full physical lattice. **C222** is the number among them lying in the original lattice (the original-native stock J in the [rank-wide Hoffman-042 accounting](../2026-12-25-rank38-unique-042-stock/) and the [fourth-entry grid valuation](../2026-12-27-rank38-fourth-no230-exclusion/)). Both are literal nonnegative integers. They are not rank-38 extension averages, unoriented counts divided by two, or interchangeable notation.

The attached two independent rational linear combinations in the original 221 coordinates give
```
0 ≤ C222 ≤ 35748309194753321514372344061195861926964313431898290323
             /78449895536760202070951986509107155601748439119928979610 < 1;
0 ≤ G222 ≤ 4879915593967523223503050398690994850922240547021864651969621
             /31887121025093508217634926460639972641522831851282182896914 < 154.
```
Thus **C222=0** and **G222≤153**. The first statement does not eliminate physical Hoffman cocliques: all such cocliques, if present, must be non-native. In particular it does not eliminate the positive endpoints of Fano sheets. In existing fourth-entry formulas one may set J=0 and L=C339−231. No disjoint payment or branch closure is claimed.

The source bank, joint grid tariff, rank-38 D≤141 bound, and original-coordinate verification are those of the [two-direction demand package](../2026-12-28-121-required-overlap/) (commit [1c3f027b](https://github.com/mxym/math/commit/1c3f027b38e6dc2c420a8aef77339360d2889331)). We only change the objective: 91 positive rows and 45 signed equalities for −C222; 82 positive rows and 54 equalities for −G222. Each is exactly recomputed; neither bound was used to prove the other. The earlier whole-rank J≤42 is a weaker bound in this branch and applies more broadly.

Run `python -IB verify.py` from a repository checkout (or give the same five input locations and CONWAY_PRIOR as in the cited replay).
