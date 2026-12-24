# Global finite-sphere prices for the 022 and 026 split inventories

Zhang, Yongxian

In any rank-38 Conway 99 graph, let E7 and E5 count unordered pairs of distinct actual unoriented 018-lines of absolute real products seven and five. These are precisely all 018 decompositions of the 022 and 026 axes respectively, with each axis counted once up to sign. Let L22=G022/2 and L26=G026/2 be the raw line counts. In the usual rectangle convention, let Y,V,A count the actual four-018 objects with orthogonal axis lengths respectively {22,24,26}, {16,26,30}, {20,26,26}. Axes of equal length are not ordered. U0 counts actual boxes {22,22,28} whose long 028 is native. No marked shell is assumed absent for the next two inequalities:
```
E7² ≤ L22 [49(E7+4U0)+7Y],
E5² ≤ L26 [(77/2)E5+7V].
```
In particular the first has **no U1 term**. When G016=0, V=0, and the stronger integral prices are
```
E5 ≤ 38 L26,     4A+2Y ≤ 37 E5.
```
They hold with B unrestricted and explicitly pay for the same abnormal objects on the other axes, not separate local allowances.

Fix a choice of sign of q and write a split as q/2±w. For 022, w²=25/2 and q²/4=11/2; for 026 these are 23/2 and 13/2. Distinct splits have four different underlying genuine 018 lines. Every cross-product, up to sign, is q²/4±w·w′. Absolute value ten is allowed but nine is unconditionally impossible by [the complete A2 proof](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d). Thus the lists of possible absolute half-products are 1/2,3/2,5/2,9/2 at 022 and 1/2,3/2,7/2 at 026. The triples of axes q,w+w′,w−w′ give exactly the actual rectangle correspondence as in [the four-shelf paper](https://github.com/mxym/math/commit/236930d2f7afa3cb378fa5bef28af852f411d848).

The normalized projective residue product is (w·w′)/w² in the finite field. At 022, the three latter magnitudes 3/2,5/2,9/2 give absolute relations 1,3,3, while the exceptional 1/2 gives 2 and rectangle class Y. The five-space is square type. The signed multiplicity of coincident projective directions in the ordered Gram sum, including each identical split, is E7+4U0: of the possible relations only 3/2 can give a repeated line; orient the pair so their difference of norm 28 has zero residue to see that it is precisely the physical native-028 complement. Each such box has two 022 axes and contributes both orders on each. The positive kernel at parameter r=1/2 in the public square family has diagonal one, the common coefficient −1/48 on distinct relations 0,1,3, and 5/96 on 2. This parameter is a convex combination of the two already verified rational endpoints ±140/99. At each q, adding the 1/48 baseline gives n_q²≤49 times the actual diagonal multiplicity + (7/2) times the ordered relation-two population. Sum over q and apply Cauchy; there are 2Y of those exceptions.

At 026, the square of the normalized half-field is 1 mod 7 and the five-space has nonsquare determinant. All projected lines are distinct: the three allowed half-products give relations 3,2,0 respectively, none parallel. In the public nonsquare family at r=2/3, the coefficients on relations 2,3 equal −2/75, and that on the only exception 0 equals 1/15. The ordinary bound is n_q²≤(77/2)n_q+(7/2) times the ordered exception count. Each exceptional 7/2 pair has actual axes {16,26,30} and is counted twice, giving the claimed global inequality. In the absence of G016 this gives n_q≤38 including the empty case. The two other absolute products give {22,24,26} and {20,26,26}; on the 026 axes their ordered counts are 2Y and 4A, hence their sum is at most 37E5. The sources are the very same physical four-018 rectangles used on 020, 022 and 024.

The included Python verifier checks the kernel values, convex endpoint parameters, complete native relation and axis lists, and the integer endpoint. Sphere positivity already has the finite exhaustive principal-minor proof in the [four-shelf certificate](https://github.com/mxym/math/tree/236930d2f7afa3cb378fa5bef28af852f411d848/research/conway-99/progress/2026-12-24-rank38-four-shelf-7952); run its sphere.py for a standalone replay.


Independent cold replay `python -I verify.py` passed both exact rational kernel values, all seven exhaustive half-product and axis cases, and the integral 38 endpoint. The inherited sphere positivity was independently replayed in the three-absences theorem.
