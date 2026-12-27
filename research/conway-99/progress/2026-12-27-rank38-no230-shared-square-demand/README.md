# Exact-eight +125 requires at least 297 actual shared-square pairs of 016s

Zhang, Yongxian

In the rank-38 fourth branch without genuine 230, let S count *unordered pairs of physical 016s* that share an actual square; one square of multiplicity m contributes C(m,2), not m or C(m,2) distinct squares. Write B₁,B₂ for (absolute) four-product pairs with respectively one edge or a two-edge star in the common four sites. Let Qlow count double-occupied opposite-shore nonedge slots whose two sources do not have product four. There is an actual nonnegative count X of repeated-like-shore pairs at angle one which have a common cap, bounded by the actual genuine 228 inventory. Then
```
S ≥ 22D−2079 +(3 B₁ + Qlow −2 X)/8.
```
On the **exact eight-type +125** support X=0, and D≥108 by the [previous original-coordinate certificate](../2026-12-26-rank38-two-eight-support-prices/); hence **S≥297** (earlier immediate demand ≥81). Large D forces correspondingly more shared squares, e.g. at D=259 the bound is at least 3,619. On both no230 supports, S≥b₄−8D also follows from the [two-slot theorem](https://github.com/mxym/math/commit/45acf65a21103cce468b31d2e2a4758f2f6f47eb). Only shared-square pairs are counted; the existence of the graph, the distribution of sharing over physical squares, and exclusion of any entire support do not follow.

## Two views of an actual physical nonedge

For each P={p,q} there are two common neighbors (caps). Orient its same-shore 016s positive there. Write a,b for the counts of sources using just the first or just the second cap on their negative shore, and s for the count using both. The C8 deck supplies 16 single and 40 double common-cap pairs across the two shores of each 016, so Σ(a+b)=16D and Σs=40D. Write t for the number of ordinary 016s with p,q on opposite shores; Σt=32D and individually t≤2 on both no230 supports. The number of physical nonedges is 4158.

(i) A pair counted by C(s,2) shares the marked square, and conversely each actual square-pair contributes at both diagonals: Σ C(s,2)=2S. With no230/026 the oriented ordinary product of such a pair is +4. Indeed it already has four agreements, too many for angle one (near difference has at most one opposing double per sign), or +2 (same-shore tariff gives true230), or zero (forbidden double sign cell). Negative is impossible by the same-shore tariff. Angle 4 is signed-unit, so the common stations are precisely the marked square. 

(ii) Count source pairs that have *exactly one common cap* at P: h=C(a,2)+C(b,2)+s(a+b). By the [angle-four layout restriction](https://github.com/mxym/math/commit/eae67aa1196760019c6f1429add082fc9932a568), a square-pair contributes none and a two-star contributes once (the opposite pair at its two leaves); a one-edge pair contributes none. The orthogonal and angular-two possibilities with two common positive sites are excluded as in (i). At angular one there are at most three agreements, and the two positives p,q provide the two-root invoice for a genuine 228. Thus Σh=B₂+X. Each angular-one pair contributes to at most one eligible P, and each 228 can pay at most one such pair in the absence of genuine 230 by the [established no230 inverse tariff](../2026-12-26-rank38-fourth-no230-real-stock/). Certainly X=0 if genuine 228 is also absent.

(iii) The only double-occupied opposite slots at angular four are the missing edges of its 2×2 aligned shores, exactly three for B₁, two for B₂ and none for the square. Hence Σ C(t,2)=3B₁+2B₂+Qlow. This counts an unordered pair once per actual opposite-shore nonedge; at t≤2 no second pair fits that slot.

## A small local inequality

At each slot the nonnegative integer
```
8 C(s,2)+4h−2 C(t,2)−4(a+b)−8s+t+8
  = 8(C(s,2)−s+1)+4(C(a,2)+C(b,2)+(s−1)(a+b))+t−2 C(t,2)
```
is nonnegative: for s≥1 each term on the right is nonnegative; for s=0 each of C(a,2)−a and C(b,2)−b is at least −1. Here t is 0,1,2. Sum and substitute the three identities for S,B₂,Qlow to get the stated bound. Run `python3 -IB verify.py` for an independent finite check on all 273 slot types 0≤a,b≤5−s, t≤2. The tangential formula itself requires only nonnegativity of a,b,s and the opposite-slot cap, not any guessed distribution.
