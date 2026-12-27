# A single physical Fano forces many angle-four 016s: a rank-38 discharging inequality

Zhang, Yongxian

**Scope update:** These discharging inequalities in fact hold at every rank. The only original rank-38 input was the disjointness of literal rooted 016 triples, which is [explicitly rank-free](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca) by the [all-rank angle-six exclusion](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0). All local core and Fano role tests are rank-free. The rank-38 application using the 221-coordinate stock prices retains its original scope.

Fix any **one unoriented Fano** in a putative rank-38 Conway 99 graph. Write D for the number of unoriented genuine 016 directions globally. For each of those D directions compute the ordinary absolute product a with this Fano, and put k=(size of their support intersection−a)/2. Write B(a,k) for the number of such directions. Thus A4=B(4,0) counts every **physical unoriented Fano–016 pair through this fixed Fano once**, not a flag, vertex, raw moment, signed orientation, or rooted multiplicity.

Our full rank-38 result is
```
396 A4 + 288 B(0,1) + 112 B(0,2) + 288 B(2,0) + 364 B(6,0) − 204 B(2,2)
       ≥ 464 D − 165900 .
```
There is no shell-absence, support-size, native-population or reflected-edge hypothesis for this inequality. Its local calculation also shows B(1,2)=0 **at every rank**: a genuine Fano and a genuine 016 cannot have angle one and five common sites.

With no true 018, 026 or 125, the four positive exceptional terms disappear. At angle six F−d is a signed-unit neutral 018. At angle two without an opposite overlap F−d is a signed-unit neutral 026. In the perpendicular cases with two or four common sites, the [all-rank mixed inverse and 125 receipts](https://github.com/mxym/math/commit/03461eee1906) supply a genuine 125. Hence every actual Fano line is incident to at least
```
ceil((116 D − 41475)/99)
```
distinct unoriented 016 lines at absolute angle four. The ceiling is taken **before** summing over the L distinct Fanos. For D=366 it is 10 (109/11 before rounding); for D=367 it is 12 (1097/99 before rounding). For reference the affine value first becomes positive at D=358.

## Why the finite rule covers every 016

The [ordinary signed 016 C8 core](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-21-mixed-fano016-injects-018) has two independent shores with 8 vertices on each and the four-regular crossing matrix with masks 53,77,83,106,154,166,169,212. The transposed convention simply interchanges the two 016 shores. Write the actual Fano shores as X,Y, their 15-point blind set as W, and the remaining 70 exterior points as R. Encode these as 0,1,2,3 respectively. Independently orient F and d for display only. On the fixed 016 support, enumerate all intersections with each of X,Y and W, quotienting only X↔Y, which preserves every local test and the weights below. We impose these necessary tests:

* Each of X,Y has at most 7 selected vertices, is independent, and is disjoint from the other. Each vertex outside X∪Y sees at most one in either shore. The selected W is independent, misses X∪Y and its neighbor set. A point of R has at most three selected W neighbors (it has exactly three in the whole graph).
* Let m(U)=sum of the signed d entries in U. Apply the [signed mass theorem](https://github.com/mxym/math/commit/1678e956f042a4fe8ccd210bef0ba7e4f192006c): |m(X∪Y)|≤1 and m(W)=3m(X∪Y). Compute a=|m(X)−m(Y)|. The [physical products](https://github.com/mxym/math/commit/03461eee1906) are 0,1,2,3,4,6, and for a≥3 there is no opposite overlap in the acute orientation (otherwise subtracting a double site's station would yield charge one below the minimum 21).
* Nothing else about the joint embedding is needed. The program need not even check that the selected two Fano shores embed together in the Fano bipartite graph: any extra boards simply weaken the bound.

For each center i on the 016 take the four colors of its supported neighbors. Its **weight** is determined by its center color and the sorted four tip colors, canonically choosing the smaller key under the global shore flip 0↔1. Exactly eleven keys get nonzero integer weights, given in `W` in the checker. For each of the 2,057 surviving colorings, sum the 16 weights and add 396 if a=4. The complete class minima are:

| a | k | Minimum |
|--:|--:|--:|
|0|0|464|
|0|1|176|
|0|2|352|
|1|0|464|
|1|1|464|
|2|0|176|
|2|1|464|
|2|2|668|
|3|0|464|
|4|0|464|
|6|0|100|

All other (a,k) are impossible by the necessary tests. Subtracting each minimum from 464 gives exactly the displayed positive and negative corrections.

## Why all 016 weights together cost at most 165900

The neighbors of any graph point are seven disjoint edges (“spokes”), and a quartet on a true 016 uses four different spokes. The role of a graph point in the fixed Fano gives exactly the following colored spoke patterns, up to permuting spokes and reversing their ends:

* 14 Fano support points: at a center in X, four (1,3), three (3,3); exchange 0↔1 at a center in Y. Both center types have weight zero.
* 15 W centers: seven (3,3).
* 28 exterior centers whose two Fano neighbors are adjacent: one (0,1), three (2,3), three (3,3).
* 42 remaining exterior centers: one (0,3), one (1,3), three (2,3), two (3,3).

Indeed the two 22-point Hoffman cocliques W∪X and W∪Y and the equitable Fano shell give all the listed neighbor counts. The four-regular bipartite Fano has 28 edges; each has its unique triangle apex outside F and no exterior point sees two different such edges. So exactly 28 exterior vertices are of the third type.

For a **literal triple of physical tips** select the table value `T` by role and the sorted three directed color pairs (own color, spoke mate's color), encoded as 10·own+mate. Missing entries cost zero. Directly check each of the 560 possible transversal quartets for each of the four types: its weight never exceeds the total prices on its four triples. In rank 38 [distinct 016 lines never share the same rooted physical triple](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca); see also the [physical hole formulation](https://github.com/mxym/math/commit/2993a24f0fff78b5f88cddfbfef0a2fdfaa159ba). Therefore the sum over **all** 016s of their center weights cannot exceed the full triple stock. Enumerating all 280 literal transversal triples in each of the four types with the displayed physical population gives exactly 165,900. This proves the claim; there is no optimizer assertion or fractional projection to trust.

## Application to the dark reflected E=2 stratum

The [native N=2,E=2 physical graph closure through D=368](https://github.com/mxym/math/commit/05a2c051c3e1fa13081f8d00c140844b2465912a) and the [remaining original-221 phase layers](https://github.com/mxym/math/commit/b28e516e13ba2e4b8c9e08924a5f7ca4c897c5f5) reduce the two no125 supports to D=366,L=7,8 and D=367,L=4,5,6,7,8. No restriction on root load r is needed here. The per-Fano theorem in those seven cases requires respectively at least 70,80 and 48,60,72,84,96 angle-four pairs globally. On the other hand each pair injects into a distinct unoriented genuine 022 direction by the [mixed-Sidon inverse](https://github.com/mxym/math/commit/03461eee1906), and the [companion original-221 prices](../2026-12-27-rank38-physical-022-stock/README.md) bound the whole stock by 13,18 and 8,17,26,32,36 respectively (or any stronger published bounds). These strict gaps exclude the **whole N=2,E=2 stratum on the two supports**, not all N, not all rank 38, and not Conway 99 itself. Read the companion exact price verification with this application; the raw upper bounds printed by this local checker are references to it, not an independent proof of the companion bound.

Run `python3 verify.py` (standard library only). The verifier rebuilds the colorings and the two price tests entirely with integers, including the 2,240 quartet checks. No stored configuration/solver or physical automorphism assumed.

Independent cold replay confirmed all 2,057 colorings, 2,240 quartet checks and the triple tax 165,900. The companion full 221-coordinate verifier was independently rerun from its public pinned ZIP/TAR sources, checking all three affine prices with no residual. The seven lower/upper count contradictions therefore close the N=2,E=2 stratum in its stated scope.
