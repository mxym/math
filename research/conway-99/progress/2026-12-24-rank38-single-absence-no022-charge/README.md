# Rank 38: missing either 020 or 024 forces thousands of actual 026/337

Zhang, Yongxian. For a Conway graph of modular rank 38, put B=G337 (positive charge) and F=G026/2 (**all raw unoriented** 026 axes, not the unit subpopulation). No limit at all is placed on 016, 018 or 022.

| Only shell stated to be absent | Bound 1 | Bound 2 | If also F=0 |
|---|---:|---:|---:|
| 020 | B+F≥4020 | B+10F≥4276 | B≥4276 |
| 024 | B+F≥3639 | B+10F≥3823 | B≥4276 |

In particular, the entire rank-38 branch with **no 026 and no 337** must contain **both a 020 and a 024**, irrespective of how many 016/018/022 it contains. Conversely if B=0, missing 020 requires at least 8040 oriented raw 026, and missing 024 at least 7278. These are full, independently testable conditional exclusions and inventory bounds, not an exclusion of rank 38. If both 020 and 024 exist they do not imply any of the tabulated bounds.

## The same source objects on all shelves

Use the [previous single-absence atlas and all real angle counts](https://github.com/mxym/math/commit/873e83abf2805b251fde5533ed73c1659ca5830a). The two finite-shell refinements and the sparse-coverage step below are needed in addition to its original local and graph-wide prices. The previous site projection, red K4 bound, physical Sidon, and real angular prices retain their documented scopes.

1. Keep the subsets c_4 of actual angle-four 018 pairs with parallel projective residues, and b_2,b_5 of actual 016 pairs of absolute product two or five with parallel projective residues. Each b_2 makes a *native* 028 as its short difference. The [full signed 016 Sidon theorem](https://github.com/mxym/math/commit/73b58e5ef7e10895b0492b20d59533f30718226e) makes these unoriented axes distinct, hence b_2≤H_0=C028/2. Write H_1=(G028−C028)/2. Write T_i,U_i for the actual (20,24,28) and (22,22,28) boxes by the native (i=0)/nonnative (i=1) status of the 028, and z_i for incidences from (16,28,28) at the corresponding 028s. Thus z_0=Σ_j j Z_j and z_1=Σ_j(2−j)Z_j when a Z_j box has exactly j native 028 axes. Keep the three proved [simultaneous paid-028 rows](https://github.com/mxym/math/commit/67846254ab010b53a1be8be5b7b7d2cfa396fde0):
```
c4 ≤ 6H0+(T0+U0)/21+z0 ;
a4−c4 ≤ (34H1+T1)/7+z1 ;
T0+U0 ≤ 21H0+(1732+11)z0/2 .
```
Here 1732 is the published rank-free maximum for G016/2, not an extra small-016 branch assumption. These inequalities delete genuine red pairs before applying the seven-split argument; the full unedited family need not have at most seven members.

2. Take the physical upper shelf of cost 30, as in the [full raw 030–038 catalogue](https://github.com/mxym/math/commit/cb98492cd03feb19876df0468fcc3e21e60050b2). Its only partner labels are (16,26) and (20,22). For any single such q with n_q real splits, n_q≤1+C(n_q,2), including n_q=0. Consequently on **every** face
```
a3 ≤ L30 + W_(16,26,30) + W_(20,22,30).
```
This is often stronger than the prior 3L30+W_(20,22,30). The complete L30 uses the original normalized W populations at values zero and minus one, not only the original zero-residue sublattice. The contribution of a forced-absent box is exactly zero. If F>0, W_(16,26,30)≤1732 F by [true two-axis uniqueness](https://github.com/mxym/math/commit/4891e5acb34db98ab64539fbd1244ab33ed18f9b): for each actual 016 and 026 pair at most one such box, only their actual perpendicular pairs can contribute. In no020, 026 has at most 97 splits per physical raw 026; in no024 at most 302, by the preceding single-absence frame proof. Both hold whether the 026 is unit or not. All weights retain the same physical boxes.

3. To impose two further positive rows, multiply each true 016 residue by 3: its norm becomes 4 over the original minus-type six-dimensional space over F7. Use the [actual-line product-probe Gram](https://github.com/mxym/math/commit/7658ba2c5f0a6715a0249a114ea5cbf5b983f16c) on this rescaled population. For an oriented real product t≥0 the independent finite product is 2t mod 7. The diagonal is a coincident positive residue; the only possible distinct parallel lines after reduction occur among real angles 2 (same sign) and 5 (opposite sign). These are precisely the b_2,b_5 subsets above. A norm-zero probe w runs over all F7^6 solutions w·w=0 including w=0. If f is even use its four values on least absolute residue for weights (0,2,−1,−1) and real kernel 1. If f is odd use f(0)=0, its positive values (0,1,1), reverse on negation, and use real Gram factor t/16. In each case the product is a true positive-semidefinite kernel: a probe-vector inner product tensored with the constant or the actual real vector divided by four. The code exactly counts all 117649 probes before fixing the norm, by six one-coordinate convolutions for each of seven independent products and both parallel signs. Indefinite choices of real representatives do not matter since the paired parity cancels. The real cross-population quadratic rows and anchored 018 degree-four constraint from the preceding price use these same actual angular counts.

4. On an individual true 016 axis there are ≤17 018 splits if either 020 or raw026 is absent, and ≤19 without either condition, by the [per-axis E12 geometry](https://github.com/mxym/math/commit/f70f880a22f45a7e1e0092536b3f45bb6a384ea1). The per-axis total and its second factorial moment are both used. The possible pairs of e12 splits are not counted as arbitrary (16,26,30) boxes.

The verifier generates a few further nonnegative rows for completeness, including a disposable mod-three price and the one-Fano extension cap; **none of the six stored price lists uses them**. In particular no additional missing Fano hypothesis is implicit.

Run `python -I verify.py /path/to/atlas-and-unres`, with prices.json beside the program. Input hashes, actual finite convolution tables, and exact equality of every nonconstant coordinate are checked using only Python's standard library. In price keys, weight 0 means that the **raw 026 shell is forbidden** and the objective is B; weights 1 and 10 impose no such restriction and price B+weight·F. The last coordinate gives a positive rational lower bound, rounded up only once.