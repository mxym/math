# Internal wedges on genuine 026 are the bad-337 stock: three corrected payment bounds

Zhang, Yongxian

Let T be the number of unoriented genuine 026 axes, E the sum over those axes of the internal edge count of *one* shore (the counts agree), and H the number of positive-charge bad 337s with a missing common negative cap as in the [existing inventory](../2026-12-26-all-rank-016-angle-five-independent-339). Then

    W = H = 2,860,704 a2813,          W + 5E ≤ 21T,

where W sums the internal wedges of **both** shores of all these axes. For a genuine 026 axis y let m(y) be the number of physical cross edges between the nonisolated vertices of its two shores; the true-026 contribution to the double-centered 121 through-016 ledger cannot exceed M=Σ m(y). The following bounds hold simultaneously:

    M ≤ 7E−3H,     3M ≤ 22E−13H,     M ≤ 7E−5H+2T.

These limits are necessary, not constructions or a branch closure. The degree/moment statements are rank-free, and the link to a2813 uses the original rank-38 normalization. The known one-shore edge total is [2E=238392 a478−12G121](https://github.com/mxym/math/commit/e6613e068321512145eeb15a0afd479eba817d65).

**Identify the genuine wedge inventory.** Neither shore of a true 026 contains a triangle: orient the three stations positive; the charge-three field formed by their three d-marks minus y would have squared norm 39+26−42=23, below the charge-three floor 33. Now count oriented raw 026s on induced three-site paths with every marked value +1. For the 3g single-double raw axes the ±1 shores are an independent set and a matching with four edges; the [literal single-double star proof](https://github.com/mxym/math/commit/e6613e068321512145eeb15a0afd479eba817d65) identifies the matching: its distinct edges are u-v, P0-P1, P2-Ma, P3-Mb with a≠b. For the g opposite-double axes each sign's +1 single shore lies in the independent negatives of one of the two reflected 121s. These nonunit axes contribute **no** rooted wedge. Each genuine axis gives its two shores once by taking both signs. Its internal-degree contribution is the sum of binomial(t,2) over all 26 support sites. The actual graph contains 99·(binomial(14,2)−7)=8316 induced paths on three sites, with the two ends unordered. The (+++) marked path at charge 0 and squared norm 26 is exactly [T2,W,(−6,70,2,1,2)], original index 2813, with no native C subtraction; its full average is 344 a2813. The *same* raw expression was proved to count bad 337s in the cited preexisting inventory. Equality of the counts is enough; no matching assumption on specific fields, and no hidden second factor of two.

**Single-axis bound.** The shores each have 13 sites and e internal edges; zero sites number 73. Let w,v be the wedge counts on the two shores. The common-neighbor total over the unordered pairs of positive vertices is 156−e. Its contributions from the positive shore, negative shore and zero sites are at least w, 78+8e+v and 57−4e, respectively. Indeed at a negative vertex with own degree t there are 4+t positive neighbors and binomial(4+t,2)=6+4t+binomial(t,2). At zero vertices the sum of positive degrees is 130−4e and binomial(k,2)≥k−1. Therefore w+v+5e≤21, in particular e≤4.

**Price using the actual shore topology.** Use h,k for numbers of nonisolated vertices on the positive, negative shores. The two active sets carry exactly their shore's e edges. We enumerate all simple triangle-free e-edge graphs without isolates on h,k≤2e vertices and record h,w and k,v; e=0 uses the empty graph. Relative to the [two-shore moment price](https://github.com/mxym/math/commit/42d5700fd5a54d9495b2b65bb103dba849256728) the internal positive spend is not a generic Jensen lower bound: it is exactly w. Let J(n,t) be the minimum sum of binomial(k_i,2) over n nonnegative integers of sum t (infinite if impossible). With m cross edges between the active subsets one must have 0≤4h+2e−m≤4(13−k) and the same with h,k reversed. The leftover zero-site common-neighbor budget from two active positives is at most

    R = h(h−1)−e−w−J(k,m)−J(13−k,4h+2e−m).

The counterpart from two active negatives is S with (h,w),(k,v) interchanged. The leftover mixed budget is at most C=2hk−3m: the total mixed-pair budget is 2hk−m, and each cross edge between active endpoints spends at least two more through the support (the internal degree of either endpoint is at least one). Put u=10h−4e and t=10k−4e for the two active sets' incidence counts into the zero sites. Necessarily C≥0, R≥J(73,u), S≥J(73,t) and R+S+C≥J(73,u+t), by binomial(x+y,2)=binomial(x,2)+binomial(y,2)+xy. Checking these integer inequalities and w+v+5e≤21 gives the maximal allowed m at each (e,w+v), with successive entries starting at w+v=0:

| e | upper bounds for m |
|---:|---|
| 0 | 0 |
| 1 | 2 |
| 2 | 10, 7, 6 |
| 3 | 18, 15, 13 |
| 4 | 28, 25 |

Other wedge counts cannot occur in this relaxation, and the displayed maxima need not be attainable. Every listed value lies below each of the three claimed affine prices; sum on the actual axes to finish. The primary two-center charging theorem counts every paid line at most once per axis and physical edge. Its 018 counterpart, when relevant, is distinct; the present inequalities price only the 026 part.

Run `python3 -IB check.py` from this directory, or supply the path of the original six-type replay.tar.gz. Standard library only.
