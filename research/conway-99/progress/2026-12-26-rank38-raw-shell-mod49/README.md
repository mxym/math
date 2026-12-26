# Rank 38: one index-49 raw-shell congruence on both fourth/no-125 supports

Zhang, Yongxian. Research progress; no graph or whole-entry exclusion is claimed.

Let G and C be respectively the full and native raw shell counts of the standard unrestricted rank-38 transfer atlas. For nonzero charge-zero shells use half counts (opposite orientations); for charged shells use the displayed positive charge. This convention also applies to C042. All are integer quantities. Put D=G016/2, L=G014/2, e=G020/2, g=G121, z=G333, b=G226, v=G228, h=G222−2L, U=G123−99−14L, N=C123−99, C=C028/2, I=C339−231. Here I is the entire excess native 339 shell, not its independent-positive substock; e is NOT the positive-edge count of 123.

**Proposition.** On either remaining fourth/no-125 support, at every N and D,
```
 b ≡ 36D + 14L + 35U + 17e + 35g + 21h + 26v + 41z + 21 (mod 49).
```
Moreover, among the 29 raw C/G scalar shells in this atlas, once the twelve listed parameters are integers, this congruence is necessary and sufficient for *these 29 row values* to be integers. This is a statement about this projected list only. Many other positivity, integrality and graph-realizability constraints remain.

**Proof.** In the following ordered rank-38 row basis the half-count convention is implicit:
```
1, C028, C123, C222, C339, G014, G016, G018, G121, G222, G123, G020, G333, G226, G228, G026, G125.
```
The row C042/2 has coefficients, in order,
```
207504/7, −24, −52, −203, −16, 972/7, 2196/49, 705/49, 100/49, 118/7, −4/7, 132/49, 33/49, 47/49, −46/49, 17/49, 2/49.
```
This **unrestricted** raw row identity holds on all 138 original coordinates, so it is available even when 018/026/125 are present. The simple residue above uses these additional hypotheses: G018=0 (all norm-18 are unit); G026/2=4g (no true 026; all nonunit sources come from 121); G125=16D (no true 125; the checker also verifies G125−16D=344 U125 from the rows); C222=0 (H=0 as proved for the fourth no-125 supports, [ceae8f6](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca)). Indeed the C222 term is integral already and cannot affect the congruence.

Substitution gives
```
49(C042/2) = −1176C + 2228D − 784I + 8064L − 2548N − 28U
            + 47b + 132e + 168g + 826h − 46v + 33z + 1016400.
```
Modulo 49 the b coefficient is −2, and 25 is the inverse of 2. This gives the displayed residue. Finally, exact Gaussian elimination of the stated 17-row basis expresses each of the other 28 scalars as an integer-affine expression in the twelve parameters; no additional projected denominator remains. The listed parameters are themselves integer combinations of the original (or opposite-identified) physical counts, and the coefficient of b is a unit mod 49, hence the projected constraint has index precisely 49 before imposing graph feasibility.

**Replay.** Run `python3 -I verify.py /path/to/source.zip`, using the original all-rank-38 transfer ZIP (SHA-256 `3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c`; same input as the published [raw native cap certificate](https://github.com/mxym/math/commit/cf73b641977136cd314729146c69031e3b7bac51)). The exact standard-library checker verifies 17-dimensional independence, all 138 coefficients of each of 29 scalar expressions, the U125 identity, the residue and its denominator; it does not assert the existence of any point of the projected lattice.
Independent cold replay checked the 17-dimensional basis, every original coordinate of each of the 29 projected scalars, and the unique index-49 residue. It is not a graph-existence criterion.
