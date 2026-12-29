# Whole-graph inverse of the exceptional 026 difference of two two-cap 226s

Zhang, Yongxian

Let b,b′ be a pair covered by the [rank-free two-cap gap](https://github.com/mxym/math/commit/91f28b859caa87ad0731d37578020d8c64533855). Their complete positive pair P={p,q} is shared. They both use the two negative common neighbors H={h,z} and the four negative square-edge leaves L. Write A,A′ for their private negative shores and f for the unit neutral difference, considered up to sign. Then s=13, r=3 shared far negatives and d=2 common selected tips (one per P-wing). Both physical shores of f induce two disjoint edges and nine isolates: each is part of its mother's full matching on its negative tips plus isolated far negatives, and the number of private edges is exactly two per shore. The two common tips each have a private matching partner in either mother: if matched together the four-edge matching would have three private edges.

**Full exterior histogram.** On every exterior site v of f let j(v) be its common number of neighbors in A and A′, equal by the signed field equation. Partition this exterior into P, shared negatives K, and common zeros Z. Here |K|=24−13=11. The nonnegative [same-positive exact deficit](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6) has left hand side (s−9)²−2=14 fully exhausted by 7e=14; hence
~~~
j(P) in {2,3},       j(K) in {0,1},       j(Z) in {1,2}.
~~~
Both p,q actually have j=3: of each mother's four selected negative tips in their wing precisely one is common. The sum on K is Σ_P j−2e=2 and the two common selected tips each have j=1 by their matching partners. All other nine shared negatives thus have j=0. In particular the entire blind set (exterior to f and adjacent to neither actual shore) consists of just H,L and the three common far negatives R. The total exterior incidence into A is 10s−4e=122. Across 73 exterior sites this yields the exact histogram in the order j=0,1,2,3:
~~~
9, 8, 54, 2.
~~~
All of it is intrinsic to the actual 026 axis.

**Recovering both mothers, without a root multiplicity.** Among the nine blind sites each member of H is adjacent to its two own leaves. There are no other blind-to-blind edges: H is a nonedge; the four leaves are independent; none of the other two leaves sees that hat; the three far negatives are isolated in the mother's entire negative shore. Thus the induced graph is precisely two copies of the three-vertex path and three isolated vertices. Its two degree-two sites recover H, hence their two common neighbors recover P (indeed also exactly the two j=3 sites). Its degree-zero sites recover R. Away from f the only unknown negative coordinates are the two common selected tips; the other nine common negative sites just recovered are fixed. Orient the actual axis once, requiring the first mother to be negative on A and zero on A′. Two proposed pairs then have first mothers differing only in their two common selected tips, with nonzero same-positive half-distance at most two if distinct. This contradicts the all-rank minimum eleven. Equality of the first mothers determines the second by f. Forgetting the chosen orientation gives one unordered source per actual unoriented axis, not two.

Let J26 count the true unoriented 026 axes with the specified shore graphs, exterior histogram and induced blind graph. The number of unordered pairs of two-cap 226s sharing their complete P over the entire graph is at most J26. The all-rank two-per-positive-pair cap means this pair count is exactly the number of doubly occupied positive pairs. Consequently, for every rank and palette,
~~~
n₂ = (# distinct positive pairs supporting c2) + (# such pairs of fields)
   ≤ 4158 + J26.
~~~
If the exceptional axes occur, these are only necessary conditions on them; not every qualifying 026 is asserted to give a pair. In a no-026 entrance the earlier ≤4158 applies with no exceptions.

**Further test intrinsic to the blind graph.** For a blind v all its neighbors are exterior, and the sum of their j-values is 26 by A_graph²=12I−A_graph+2J applied to the indicator of a private shore. Thus it sees 2−2n₀+n₃ degree-one sites, where n₀,n₃ are its numbers of blind and j=3 neighbors. A recovered hat, leaf and far isolate must therefore see respectively 0, 1, 2 such vertices. The blind-to-j=1 budget is exactly ten; the two common selected tips themselves see no blind sites (they are free, meet no hat, and avoid the shared far negatives). These checks improve filtering of a physical 026 catalogue but impose no new zero-stock assumption.

Run python3 -IB verify.py for the standard-library checks.
