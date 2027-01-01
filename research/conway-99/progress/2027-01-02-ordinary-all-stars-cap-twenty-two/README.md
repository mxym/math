# At most 22 ordinary axes at any station, hence at most 136 in total

Zhang, Yongxian

Let the hypothetical SRG(99,14,1,2) have station 7-rank 38. For **every palette**, the number of ordinary 016 axes through any station is at most **22**. In particular their total number D satisfies

    16 D ≤ 99 · 22 = 2178,     D ≤ 136.

This is a bound on ordinary axes, not all 016 axes. It is not an exclusion of rank 38.

## The remaining case

The [site theorem](../2026-12-28-rank38-ordinary-016-cap142/) bounds the number m of ordinary axes through one station p by 23. Suppose m=23. By the [thirteen-tip exclusion and earlier caps](../2027-01-02-ordinary-maximum-star-fourteen/), all fourteen neighbors (tips) of p are active. The [no-light theorem](../2027-01-02-all-rank-ordinary-no-light-pair/) supplies the previously conditional hypothesis below.

Orient every axis positively at p. Its four negative tips constitute a block of mutually nonmate tips, and no triple repeats. Exactly one of the six pairs of a block is private: it cannot occur in any other block. Its endpoints are called peripheral in this block; the other two tips are central. The other five pairs are full. Let H be the simple graph on the fourteen tips whose edges are the distinct full pairs. Give each edge its load j, the number of blocks containing it. For a tip let

* t be its number of blocks, y its number of peripheral roles;
* d its degree in H and cⱼ the number of incident full pairs of load j (1≤j≤5).

There are 84 nonmate pairs in the neighborhood. Each edge of H and each of the two extra positive labels per block occupies a different position among these pairs, by the site theorem. Consequently

    Σ t = 92,    Σ y = 46,    Σ d = 2|E(H)| ≤ 2(84−46) = 76.

## A cut for tips used only once

Let S consist of the tips with t=1. Then |S|≤2: otherwise delete the blocks using any three such tips. At least twenty blocks remain on at most eleven tips, contradicting the [eleven-tip bound](../2027-01-01-ordinary-eleven-four-cap-eighteen/) and the [smaller bounds](../2026-12-31-second-active-star-tariff/). These bounds apply to the retained family: it keeps the actual full and private labels, distinct positive labels outside the full pairs, and the physical mate matching. They do not require the retained family to be extendible.

Every full pair incident with a member of S has load one. At most one neighbor of that tip can be in S itself. Count the edges leaving S at the other end to obtain

    Σ_{i in S} (dᵢ−1) − Σ_{i outside S} c₁(i) ≤ 0.                  (1)

The right-hand sum may also pay for load-one edges entirely outside S. No equality at this cut is presumed.

## Profiles and two-endpoint matching

Use all 1,632 profiles of the [full scalar generator](../2027-01-02-ordinary-no-uniform-four-edge/) before minimizing at fixed (t,y). The verifier pins its source and keeps every histogram. In the notation δ=Σ j(4−j)cⱼ apply the following proved conditions:

1. t≤11, by the [twelve-edge cap](../2027-01-02-ordinary-coedge-cap-twelve/) and the [bound on the endpoint of a twelve-edge](../2027-01-02-ordinary-twelve-endpoint/), since here m=23.
2. [δ≥9 except at (1,1), and (y,d)≠(1,11)](../2027-01-02-ordinary-coedge-deficit-nine/). Also [t+y≤14 except at (8,7)](../2027-01-02-ordinary-coedge-cap-thirteen/).
3. At t=11 use the [eleven-axis table](../2027-01-02-ordinary-eleven-deficit-nineteen/): no fivefold, y=0,1,2 with δ≥23,20,19 respectively, d≥11 for y=0, and d=10 otherwise.
4. Drop (t,y,d)=(10,0,9) by the [ten-triple calculation](../2027-01-02-ordinary-thirteen-saturation/) (this part uses no restriction on the active set). At m=23 also drop [(10,2,8)](../2027-01-02-ordinary-ten-two-eight-endpoints/) and [(10,3,8)](../2027-01-02-ordinary-ten-three-eight-endpoints/).

This leaves 1,278 tip profiles. Group them into 23 classes by the triple (d, 5[t>y], 5[y>0]). The last two entries are deliberately relaxed bounds: a full pair is used at most five times, and a role that never occurs cannot be assigned even once.

For a full pair of load j with endpoints in classes T and U, let u and v count the blocks where the first and the second endpoint, respectively, are peripheral. The [two-endpoint identity](../2027-01-01-ordinary-star-full-edge-23/) gives

    u+v ≤ j,    u ≥ 2j+1−d(T),    v ≥ 2j+1−d(U).

Indeed the two endpoints cannot be peripheral together on a full pair. The other 2j tips are distinct, and all except u must be full neighbors of the first endpoint, besides its partner. Require the allowable roles at each endpoint, but no other compatibility between the classes. Enumerate unordered pairs of classes, allowing equality, and every valid j,u,v. This yields 1,412 edge columns.

For each class balance seven totals. A tip supplies c₁,...,c₅, 2y, t−y. Each edge subtracts one degree at its load at **both** endpoints, subtracts u and v from the respective peripheral totals, and subtracts j−u−v from the last total at **each** end. The last two balances hold since a peripheral tip has two incident full pairs in its block, and a central tip has one incident full pair to the other central tip. Equal endpoint classes are charged twice.

## Exact separation

In `price.json` the coefficients on the number of tips, Σt, Σy, Σd and the left side of (1) are respectively −4560, −1454, 856, 2076 and 264. The last two, on upper bounds, are positive. The other 57 nonzero integers price the class balances, whose right sides are zero. The verifier checks nonnegativity separately on every tip and every edge column, whereas the total value would have to be at most

    −4560·14 − 1454·92 + 856·46 + 2076·76 + 264·0 = −456.

This contradiction excludes m=23. Summing over stations counts each ordinary axis sixteen times and proves the asserted bound on D.

**Replay.** Run `python3 -IBu verify.py` with Python 3.10+ and the standard library. A different path to the nonuniform-edge directory may be supplied as the first argument. No solver is used in verification.

