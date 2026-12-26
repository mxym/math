# A single-double raw 026 has at most 19 real 018 splittings, with red allowed

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2) the unordered true 018 splittings of an oriented neutral cost-26 axis with exactly one coordinate of absolute value two number at most **19**. No 016 absence or modular rank assumption is required. In particular the all-rank nonunit angle-five contribution is at most (3·19+51)G121 = **108G121**, versus the [previous 216G121](../2026-12-24-nonunit026-splits/README.md). With unit axes present combine this with the established rank-38 true-unit capacity 48 to obtain E5≤48T+108g at rank 38; here T counts unoriented genuine 026s and g actual 121s. The separate red-sensitive price 22T+55g+V is not added to this bound.

Use the entire 29-vertex board domain, integer completion-of-squares witnesses and sign restrictions of [the published red-free proof](https://github.com/mxym/math/commit/0c2ec607f4f6f3519e4903d1b20c4302469b2228). The 21 pin choices fall into the same four orbits and every raw physical single-double axis still has such a board, independent of 016. Unlike the earlier proof we keep all three actual angle magnitudes: for w=x−y the cross products of distinct splits are ±2, ±6 **or ±14**. This list is purely real: every cross-endpoint product 26/4±w·w'/4 is integral, has absolute value at most ten and is not nine, by the published actual endpoint angle exclusions. See the finite-setup paragraph of [the reciprocal-angles proof](https://github.com/mxym/math/commit/5514aa6f9b185959e190334e439f02cab490720f); its finite-space calculations or rank-40 bounds are **not** used. The weighted-clique proof with this larger graph targets 20.

If h signatures are identical, use ||sum w_i||²≤46h+14h(h−1), rather than the old coefficient six, hence h(l_s−14·8192)≤32·8192. The checked weight only needs to bound min(h,20): use the smaller of 20 and the division just shown when the denominator is positive, and the safe fallback 20 otherwise. No prior rank-dependent cap is used anywhere in the terminal. In fact all surviving multiplicity upper bounds were 1,2,1,1 by orbit. Distinct signatures are joined when **any** of the six real products passes the integral 2×2 residual-Gram test. On respectively 71616,140154,122588,7436 complete boards the numbers of potential weight-20 families are all zero. This is not a count of ambient graphs or a claim that 19 occurs.

Build `c++ -O3 -std=c++20 one_double_full.cpp -o check`. Run `./check 0 1`, `./check 0 2`, `./check 0 4`, `./check 5 4`. Every invocation checks its exact count and returns a failure code if incomplete.



Independent complete cold replay: all four C++ cases exit 0; 71,616 / 140,154 / 122,588 / 7,436 boards, no family of weight 20, multiplicity maxima 1 / 2 / 1 / 1.
