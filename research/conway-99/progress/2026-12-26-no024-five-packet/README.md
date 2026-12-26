# No 024: the saturated Petersen packet is impossible, and each 022 pays at most five

Zhang, Yongxian

In every candidate Conway 99 graph, **at every rank**, assuming only that the genuine 024 population is zero, let d(x) be the degree of an unoriented genuine 018 line in the ordinary absolute-angle-ten graph. Then
```
sum_x binom(d(x),2) <= min(a3,6 L020) + min(a4,5 L022).
```
The a's are actual unordered pairs of 018 lines at the indicated absolute product; the L's are counts of actual unoriented lines. This rules out *every* saturated 022 midpoint of the [six-price theorem](https://github.com/mxym/math/commit/3bc0b32428c2b5c2ce5e6cc3a75dac5c8c16cf71), not the whole no-024 case.

## The five actual supports

If a 022 paid six, that theorem gives five true, consistently oriented 016 fields with Gram 14I+2J. Every occupied site is in exactly two of the five; their union has forty sites. For every two-element S of the five indices, the neutral half-sum Y_S of their signed fields, subtracting the two indexed by S, is a genuine 018, of product +8 with each of the three q_i outside S. At a site with owners i,j, its membership in Y_S means that the two field signs agree after the two coefficient signs of Y_S are applied. This criterion uses actual signed entries, not a Gram-only necessary condition.

Let u_ij count sites where q_i and q_j have opposite signs. There are 2+u_ij same-sign sites by the scalar product. Thus at each i the four u_ij sum to 4. Each *orientation* of a disagreement occurs at most once: otherwise v=q_i−q_j (or its negative) of norm 28 has v(p)=v(r)=2. For d_p=(3I−A)e_p, the neutral-field relation gives d_p·v=7v(p). The vector d_p+d_r−v has sum −22 and norm squared 18+2 d_p·d_r, which is 8 at an edge and 22 at a nonedge. The former is too small, and the latter demands only 0,−1 entries although its p entry is +1. Thus u_ij<=2. In particular there are twelve agreeing and four disagreeing sites of each q_i in total.

Fix i. Color its sites by the other label j and by agreement A or disagreement B with that label. For S avoiding i, the angular-eight half of q_i cut out by Y_S includes precisely A sites with j outside S and B sites with j inside S. The [physical angle-ten-half theorem](../2026-12-24-018-angle10-low-crossing-excluded/README.md) applies: Y_S−q_i also has cost 18 and gives the corresponding angle-ten neighbor of Y_S. Thus each of the six halves has four sites per sign and its induced subgraph has 11 or 12 edges and maximum degree three.

The 016 support is a four-regular bipartite graph with 32 edges. If an edge has the same other owner at its two ends, the agreement labels must also coincide, for otherwise the other 016 would have an edge between sites of the same sign. Such an edge is included in three of the six halves. An edge with two different other owners is included once if its A/B labels coincide, twice if they differ (choose the two positions of S among the four). Let a count AA edges with the same other owner, b count BB edges with the same owner, and b' count BB edges with different owners. Exactly 16−2(b+b') edges are mixed AB, by the four B sites of degree four. Totaling the six edge counts now gives
```
66 <= 32 + 2(a+b) + 16−2(b+b') = 48+2a−2b' .
```
Hence a>=9. Each owner j has 2+u_ij A sites, giving at most 1,2,4 AA edges with that owner when u_ij=0,1,2 respectively. Unless some four-site group actually contains the full square K2,2, the total is at most sum_j(1+u_ij)=8. Therefore every i belongs to a full four-site agreeing square with some j and u_ij=2.

In the positive shore of q_i let A_j,B_j be the numbers of its sites of each label j. Since each of the six halves has exactly four positives, the sum of B_j−A_j over every two-subset is constant, so A_j−B_j is independent of j. On the just-proved square A_j=2 and B_j=1 (the two disagreements have opposite orientations). The common difference is therefore one at *every* i. For a pair ij, the number of ++ agreeing sites equals one plus the number of +− sites, and also equals one plus the number of −+ sites (by applying the statement at j). The latter two numbers agree and are each at most one. Thus u_ij is always 0 or 2. The edges u_ij=2 form a simple two-regular graph on five vertices: it must be a single 5-cycle. Labeling in cycle order does not assume a symmetry of the candidate Conway graph.

## Complete finite final check

Call the two cycle neighbors of i big labels, and the two remaining labels small. In each of the two q_i shores there are two A sites and one B site per big label, and one A site per small label. On the [unique physical 016 deck](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701), row masks 53,77,83,106,154,166,169,212, enumerate both shores by permutations of the label list (0,0,1,1,2,3,4,5): 0,1 are the big A labels; 2,3 the small A labels; 4,5 the respective big B labels. This gives 10,080² full labelings, with names and shore signs not quotiented. Only sixteen respect the edge-count/degree condition on all six half-subsets. No opposite-double adjacency or original-residue condition is imposed.

On the globally named forty sites, each big pair has two ++ sites, two −− sites, one +− and one −+; a small pair has just one ++ and one −−. For each of the sixteen local labelings try *both* bijections for each double ++ or −− class. The other classes are singletons. Deduplicate only identical physical edge sets on the named sites: there are 32 choices for each axis. Combine the forced support edges in cyclic index order, without adding any other edge and without requiring any unspecified nonedge. A pair p,r has at most 2−A_pr common neighbors, so a partial graph is impossible when its already forced common-neighbor count is greater than two, or greater than one at a forced edge. All 1,024 choices on the first two axes survive, but **none** of 32,768 assignments on the first three consecutive axes survives. This is a necessary partial-graph test: adding other edges cannot repair the violation. The five supports could therefore never coexist.

Reproduce from this directory with a C++17 compiler and standard Python:
```sh
c++ -O2 -std=c++17 axis.cpp -o /tmp/conway-022-petersen-axis
/tmp/conway-022-petersen-axis | python3 -IB glue.py
```
