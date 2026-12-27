# At most 483 genuine 228s on the rank-38 no-230 fourth slice

Zhang, Yongxian

On the rank-38 fourth entry (no genuine 018 or 026) with no genuine 230, in each of the two surviving supports with genuine 125, the number of genuine positive-charge 228 fields is at most **483**. In the support without 228, of course, this number is zero. This is a necessary count, not an exclusion of the other support or of rank 38.

The exact original-coordinate upper price is
```
2539138626979386265937785020714142854752866498992118913878998875384064739 /
5249615071054262472021579722018949512283544694238991794794060703499799
= 483.680916... .
```
The positive-charge fields are counted once, not doubled by including charge −2. In the original chart their number is `344*U228`. The receipt expresses the displayed rational constant minus that count as the sum of 83 strictly positive multiples of valid physical inequalities and 53 signed multiples of homogeneous equalities, in all 221 coordinates. Integrality gives 483. No hypothesis that these printed constraints suffice to construct a graph is made. The bound does not apply to arbitrary palettes with genuine 230.

**Rows and scope.** The source is exactly the pinned [uniform no-230 125-stock reconstruction](https://github.com/mxym/math/commit/ca8bf175352b16cb7b3adcfba91dc1f124f3280b), with `D≤259` valid in both supports by [the physical opposite-diagonal theorem](https://github.com/mxym/math/commit/45acf65a21103cce468b31d2e2a4758f2f6f47eb). Ordinary atom rows, true-minus-native three-point rows, unrestricted no-018/no-026 coloured rows, their tested local fan cone rows, the all-fourth angle prices, the 121 cap, Fano containment and the physical-edge-base price have the original meanings and domain. Equality rows are the homogeneous physical colour identities, the absence of genuine 018 and 026, and the absence of genuine 230. Neither absence of 228 nor absence of 125 is used.

The extra physical inequality `A2cap=2*344*U125−344*693*atom772≥0` says the induced positive shore of a genuine 125 has at most two edges. The atom is the (1,1) mark on a real edge of a raw charge-one norm-25 field. A nongenuine field is `d_c+f016` with `f016(c)=−1`; its four positive singles are in the independent positive shore of `f016`, so they contribute zero. For a genuine field its positive shore is a matching of size at most 2; equivalently the degree equation and positive-shore count give the classification used in [the 341 census](https://github.com/mxym/math/commit/d9f3f2058984cd51e10bb4c2f56d884870ab0211). Thus this is a real count. The verifier also checks the edge incidence is exactly row 4029 on the canonical triangle chart. This cap is not counted separately as an independent population of 228s.

**Reproduction (standard-library Python).** Use the same five source files as the uniform 125-stock proof: its exact `verify.py`, the signed 13-piece `input.zip`, the original global-small-shelf-prices `verify.py`, the six-type-convex `replay.tar.gz`, and the fourth-angle-five `joint.b64`. The loader and each source are pinned in code. Run:

```sh
python3 -IB verify.py /path/to/uniform-125-stock/verify.py /path/to/input.zip /path/to/global-small-shelf-prices/verify.py /path/to/six-type-convex/replay.tar.gz /path/to/fourth-angle-five/joint.b64
```
The encoded price only stores exact rational coefficients; no optimizer, floating-point tolerance or input from a numerical solution is needed.