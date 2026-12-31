# True native Hoffman triple intersections bound Fano multiplicity in rank 38

Zhang, Yongxian

On every rank-38 palette of a hypothetical SRG(99,14,1,2), write J for the number of original-native Hoffman 22-sets and F for the number of unoriented Fano axes. Selecting any j native sets already implies the indicated bound:

~~~text
J ≥    4   5   6   7   8   9  10  11  12  13  14  15
F ≤   29  25  24  23  22  19  16  14  13  12  12  11
~~~

In particular, with F≥30 there are at most three native sets; with F≥20 there are at most eight. This is not an exclusion of an entire entrance. All numbers are hereditary: choose exactly j labels, and f equal to one more than the claimed maximum, from any hypothetical larger families. No assumptions about the unselected objects enter the price.

**Three-label input.** Let m(x) be the number of selected native labels at a real vertex x. Their pair intersections are one or eight. Make the graph A on the labels by joining the pairs meeting in one. Write e for its edge count. For f≥3, A is a forest with spectral radius less than two by the [native–Fano forest theorem](https://github.com/mxym/math/commit/e5f23fdf70c6d4a0989f80be1a8fde66e4fdfd8c). Write c2=binom(j,2) and c3=binom(j,3). Double counting gives
~~~text
sum_x binom(m(x),2) = 8 c2 − 7e.
~~~
There are exactly c3−(j−2)e+sum_i binom(deg_A(i),2) independent triples of labels: subtract each singleton edge (j−2) times and add back two-edge paths; there is no triangle. If 2e=ju+r with 0≤r<j, convexity bounds the path correction below by j binom(u,2)+ru. Call the resulting lower bound for the independent triples L, truncated below by zero. Each such triple has intersection size at least three by the [rank-free Hoffman triple-eight theorem](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md). Thus
~~~text
sum_x binom(m(x),3) ≥ 3 L.
~~~
No assumption that the triple intersections are disjoint: both sides count incidences with a specified triple of labels.

For the common endpoint projection use s=1ᵀ(2I−A)⁻¹1. In the convergent Neumann series the length-zero term gives j/2, and each length n≥1 has at least 2e walks by alternation on an edge with the specified start. Therefore s≥j/2+e. In the [endpoint-pair bound](https://github.com/mxym/math/commit/62953293a50c39fffe846791ce505d2693982dbe) the right side 3f+2(4−s)f²/(9+4s) decreases in s, so one may take its integer floor with this lower estimate. This corrects in the same direction as the exact pair-intersection change; the verifier nevertheless checks every e=0,…,j−1 individually.

**Actual station columns.** At x write t,w for the selected Fano root and blind multiplicities. The [seven-per-station theorem](../2026-12-31-fano-station-seven-cap/) gives t≤7. Every selected native set meets both Fano shores once and avoids its 15 blind vertices. Thus w=0 for m>0 and always w≤f−t. Sum m=22j, sum t=14f, sum w=15f and sum mt=2fj. For the physical adjacency matrix B,
~~~text
Bt = 2f+2t−2w,    Bw=3(f−t−w).
~~~
The four unordered Fano-pair types (a,b,c,d) are absolute product 1, 2, 4 with disjoint blind sets, 4 with five common blinds. As in the [physical pair table](https://github.com/mxym/math/commit/e38a0bf6d864048a60842f65cbd75b606688b659), their sum is binom(f,2), and their contributions to (sum t²−14f,sum tw,sum w²−15f) are respectively (2,6,6),(4,4,4),(8,0,0),(8,4,10). Use a+2b+4c at the endpoint upper bound and 2(c+d)≤21f by the [two-per-square theorem](https://github.com/mxym/math/commit/e395b2c3). No bound on b alone or on the number of ordinary axes is used.

Each station of state (m,t,w) has fourteen neighbors, of native multiplicity i≤j−m by independence, and the sum of their multiplicities is 4(j−m): every native coclique not containing the station is met by its neighborhood in four sites. Balance the counts of directed edges between any two multiplicities under reversal. Sum the two B identities over every center multiplicity separately; in doing so the sum over a target class of Bt or Bw is evaluated by the source (t,w) multiplied by its number of neighbors in the target class. No equitable partition or transitivity is assumed.

**Cold replay.** Run `python3 -IB verify.py` in this directory. The price file contains one vector of signed integers per j; its linear functional is nonnegative on the four kinds of pairs and on each physically necessary neighbor star. To check the latter it suffices to allow *all real* distributions of 14 neighbors with the indicated multiplicity sum: the extrema have one support point or two straddling their mean. The checker tests these exactly with positive denominators cleared. The multipliers on the upper bounds (and the negated triple lower bound) are nonnegative. Each actual inventory would therefore give nonnegative weighted right side, yet it is strictly negative in all 114 (j,e) cases. There are 2,528 center states and 44,724 extreme checks, and the smallest right-side gap is 3,469. The replay needs no optimizer or third-party packages.
