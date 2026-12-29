# Both 018 and 026 present, but no 337: a joint lower envelope

Zhang, Yongxian

Suppose the Conway 99 graph has rank 38, has genuine 018 and 026, and has **no** genuine 337. Write N,T for the numbers of **unoriented** genuine 018 and 026 lines, D for the ordinary unoriented 016 count and g for the positive-charge 121 count. In particular T=L26−4g, not the raw cost-26 population L26. We obtain

| Quantity | Necessary bound |
|---|---:|
| N | ≥225 |
| N+T | ≥3,298 |
| 16N+T | ≥52,207 |
| 32N+T | ≥86,011 |
| 40N+T | ≥90,483 |
| 56N+T | ≥99,192 |
| 64N+T | ≥102,602 |
| 100N+T | ≥115,129 |
| N, if T≤10 | 3,431 to 5,995 |
| T, if N≤400 | ≥77,112 |
| T, if N≤1,500 | ≥41,337 |

In particular **at least 806,124 different long axes** must actually be represented on the two disjoint norm shelves described below. These are necessary conditions, not an upper count, existence claim or exclusion of this branch.

## Original-coordinate prices

The checker uses the [whole-rank 221-coordinate atlas and box rows](../2026-12-26-rank38-three-stock-whole-rank); the code calls its pinned replay, which checks the original inputs. For each of twelve prices, it adds a recorded rational constant, nonnegative multiples of valid inequality rows, and signed multiples of identities. The sum must be **identical on all 221 coordinates** to the advertised objective; the count is integral, so round up, including when the objective is −N. Conditional prices add only the stated upper cut. The number of nonzero rational coefficients in the twelve identities is 1,121. There is no floating-point test.

The extra physical information is as follows.

* At B=0 the [026-to-337 transport](../2026-12-20-unit-26-37-transport.md) leaves no same-shore wedge, and every same-shore edge has its unique common neighbor on the opposite shore. For E the sum of one-shore edge counts over true 026 axes, this gives the literal zero rows W=2860704 a2813=0 and [238392 a3654−9g](https://github.com/mxym/math/commit/8be5356a58d458d8805c2992d69583ae4314e818)=2E, where 2E=238392 a478−12g. Nonunit 026 are **not** set to zero.
* [D≤141](https://github.com/mxym/math/commit/d784fb78a69681bf903606d751227e0f541cdaed), [F≤54](https://github.com/mxym/math/commit/5b00b61d218b2d4cdaddc479ad8b38553893f056) for F unoriented Fano, G222≥2F by the physical independent-shore construction (true G222, not its native coefficient), and g+8D≤2772 by the through-edge star price and the full ordinary angle-four square theorem cited in the first reference. The distinct ordinary axes have no products of absolute value 3,5,6 or 8. At N or D upper cuts we also use 2 sum(a)=N(N−1), 2 sum(b)=D(D−1), respectively; the pair totals are actual.
* Write n_Q for the number of unordered decompositions of one oriented representative of an axis Q into two genuine 018s. Each of the 3g one-double 026 axes has n_Q≤4, every two-double axis has n_Q=0, and every [unit 026 has n_Q≤48](https://github.com/mxym/math/commit/1e16734750e0ffe5015878d1f013a527ba1341fe). Write R,V,Y for the (16,26,30),(20,26,26),(22,24,26) boxes. Then K=2R+4V+2Y=sum n_Q(n_Q−1), and a5=sum n_Q. Every Y needs a unit 026 and every V has at least one unit 026, whence Y+V≤binom(48,2)T. The [one-double pair classification and signed red K4 obstruction](../2026-12-26-all-rank-empty-double-026) show that every four-split one-double axis uses at least one V-box: all its other pairs are red, and an all-red K4 is impossible independently of the palette elsewhere. Such a box has a unit companion and can pay for only one nonunit owner. Thus a5≤9g+V+48T, as well as a5≤12g+48T. For j=1,2,3, summing n_Q(n_Q−1)≥2j n_Q−j(j+1) on the 3g one-double axes and n_Q(n_Q−1)≥0 on unit axes yields K≥2j a5−3g j(j+1)−96jT.
* The [ordinary 016 split budget](../2026-12-29-018-angle10-saturation) gives n_Q≤12 (nine crossing-eleven, three crossing-twelve) and a10≤9D+min(3D,D+3A), where A is the true 026 pair count at angle 16. Hence the ordered split-pair total at 016 owners, twice the number of cost-16 positions across all the actual boxes, is at most 11a10. If T≤10, the [rank-38 026 angle-16 Turán bound](../2026-12-26-rank38-global-024-026-337-prices) gives A≤2T²/5≤4T. The [Fano/026 independent-set price](https://github.com/mxym/math/commit/517653f56e9a7dff7b5a00b931b29294aeb30abe) also gives F≤20 in that cut: F≥21 implies at least 12 edges in a graph on F vertices with independence number at most ten, exceeding T.
* The native/non-native 028 rows are the [whole-palette Turán prices](../2026-12-29-all-palette-028-turan) and [at most 25 splits per axis](../2026-12-29-rank38-028-uniform-slope-nine), with the published parity labels. For the [024 weighted code](../2026-12-29-rank38-weighted-024-code) and [native 024 pair accounting](../2026-12-29-rank38-024-native-pair-prices), retain the full error term X+Y+8P on the left: X counts (16,24,32) boxes; P counts true 026 pairs of absolute product 14. We only apply these rows when T≤10 and use P≤binom(T,2)≤9T/2. No assumption of no 026 is imposed. The additional physical 125 row is the [two-edge/minority calculation](https://github.com/mxym/math/commit/5796f5beb8685ed86dc35e256db43448f71ba92d), in the form J−2H+10D−2(E125−A125)≥0.

## Consequence for actual long outputs

Use the **unrestricted**, not the no-018, price from the [two-pool long-axis theorem](../2026-12-25-rank38-two-pool-distinct-long-stock): at least binom(N,2) distinct outputs have squared cost 36–56, and at least max(0,ceil((sT²−dT)/2)) distinct outputs have centered squared cost 70–90, because here B=0. The coefficients s,d are exactly the `whole` record in its spectral.json. The shelves are disjoint. Minimize their sum subject to the integer lower envelope above. For each T=1,…,120000 the checker rounds the relevant lower bounds on N up, also using the contrapositives of the two conditional T inequalities. Beyond the cutoff the quadratic alone exceeds the displayed minimum and increases strictly. The minimum of the resulting lower bound is 806124, at T=58971 and lower-envelope N=845. Neither figure is a claim about an attainable graph. For comparison the previous unconditional two-shelf bound on the larger entrance was 331971.

## Reproduction

In a checkout with its sibling progress directories, run `python3 -IB verify.py`. Alternatively supply the same three files separately: `python3 -IB verify.py atlas.zip base.py stock.py`, with the atlas and two sources identified in the script. Expected: 12 prices, 1121 nonzero rational terms on all 221 coordinates, and (806124, 845, 58971) for the two-shelf lower-envelope calculation. No LP solver or third-party package is needed.
