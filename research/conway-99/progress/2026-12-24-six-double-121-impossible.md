# Two-edge divisibility rules out six double-121 exchanges on any 024 line

Zhang, Yongxian

**Theorem.** In any SRG(99,14,1,2) the number k of doubly occupied principal 121 edges paid by any fixed actual unoriented 024 line is at most five, without a rank or missing-shell assumption. Only independent-shore 024 lines can pay. For notation and the exact link between 121 edges and physical 024 axes, see [the two-direction supply](2026-12-24-double121-true024-independent-line-cap6.md). We exclude the sole remaining value k=6 by exploiting equality throughout the [eight-root budget, final paragraph](2026-12-24-eight-root-024-corner.md).

Let S be the 24 support points. Suppose the line pays six marked edges, and label them 1,...,6. By the saturation result, their twelve endpoints J induce a matching, exactly three blind points each see four endpoints, every point of S sees exactly three endpoints, every height-one point sees exactly two, and no height-two point sees an endpoint. There are no other height-three or higher points. The only common neighbor of the two endpoints of a marked edge i is its blind cap, so no support or height-one point is adjacent to both endpoints of the same edge. A blind vertex can neighbor an endpoint only by being the cap of its marked edge.

For edge i, let W_i be the twelve support vertices in its two exclusive wings, six per wing, equivalently all support points having an endpoint neighbor on edge i. Its complement D_i=S minus W_i comprises the two disjoint, anticomplete alternating dark six-cycles. Each of the other twelve wing sites is height one and sees exactly two support points, one from each dark cycle: it sees a dark vertex for each centered direction, which are different and both nonzero on their sum or difference, and its height gives exactly two support neighbors in all. Every support point s belongs to exactly three W_i and three D_i.

**For s in D_i, precisely two of its neighbors are height-one wing sites of i.** Each dark point has two parents in each exclusive wing: it is off the neighborhoods of the center triangle, and has two common neighbors with either endpoint, necessarily in its exclusive wing. Of its four opposite-shore support neighbors, two are on its own alternating dark cycle and none are on the other. The other two must belong to W_i. Thus exactly two of its four wing parents are in W_i, leaving exactly two height-one parents. This uses the true dark-cycle decomposition, not only the height distribution.

Fix s. Every height-one neighbor y of s is adjacent to endpoints on exactly two distinct marked edges i,j. The preceding wing description forces s to be dark for both i and j. Conversely, for each of the three dark labels of s, precisely two such y carry that label. On the three labels the resulting loop-free multigraph has degree sequence (2,2,2). Its three possible unordered pairs consequently have multiplicity one each: solving a+b=b+c=c+a=2 gives a=b=c=1. Therefore **for every pair i,j of dark labels of s there is exactly one height-one neighbor of s in both wings**.

Now choose two distinct marked edges i,j and let Z=|D_i∩D_j|. Because W_i and W_j each contain half of S, |W_i∩W_j| equals Z. The number of height-one points with one endpoint neighbor on each of i,j equals Z/2: count their incidences with S using the last paragraph on the D_i∩D_j side and their two actual support neighbors on the height-one side.

All four pairs with one endpoint in i and one in j consist of nonadjacent vertices, hence have eight common neighbors in total *counting multiplicity*. Points of S account for Z of these and height-one points for Z/2, each with multiplicity one. There are no witnesses from J (an induced matching) or height two. If the two edge caps differ, no blind point witnesses either edge pair; if they coincide, the single shared cap witnesses all four pairs. We would have 8=3Z/2 or 8=4+3Z/2. Both are impossible for integer Z. This excludes k=6.

Write K=max(0,G121−1386), L26 for selected unit r=26 long 337 tickets, and N_i for the **oriented** 024 count of one-shore edge type i. Since Σk≥K over the unoriented lines, we obtain 2K≤5N₀ instead of 6N₀. Combining with the l>0 frontiers already established, at e=0 the upper bounds on k for l=0,1,2,3 are now 5,4,2,1 respectively; hence 2k+3l≤11. At e=1,2,3 we retain k=0,l≤2,1,0 respectively. In particular
```
4K+3L26 ≤ 11N₀+6N₁+3N₂,
3L26 + N₀ + 2N₁ + N₂ ≤ 4W,
W=3G024−E24−G121+1386 .
```
This also forces W≥(N₀+2N₁+N₂)/4 whether or not any long 337 tickets are selected. The integrality argument limits a real-graph supply; it does not exclude rank 38.


**Prior stronger result.** On checking the existing repository, the [independent 024 companion uniqueness theorem](https://github.com/mxym/math/commit/dafb84f516f950034066e0b7d043719d2a689d7e), together with the established all-rank two-direction cap, already gives k≤1 for these precise orthogonal opposite-parity companion axes. Thus the elementary divisibility proof here is an alternative weaker argument, not an improvement of the prior best supply bound. Use the stronger k≤1 for further joint counts; the earlier k≤5-based bounds remain valid but weaker.
