# A binary eleven-word has only a 5- or 9-cycle of singleton intersections

Zhang, Yongxian

For eleven distinct original-native Hoffman sets forming a binary zero word, in any rank-38 Conway graph the singleton diagram is either C₅ with six isolates or C₉ with two isolates. The [previous three-diagram theorem](../2026-12-30-hoffman-binary-eleven/README.md) reduces us to excluding its diagram 891. No palette, total native count or span assumption. Neither remaining cycle is claimed realizable or excluded.

Write χ_i for the eleven indicators. For each six-label choice assign signs + there and − elsewhere, and set Y=Σs_iχ_i/2. These are integral, have mass +11 and satisfy AY=2·1−4Y. Using the actual intersection matrix select Y of cost 23 (sᵀKs=92), skipping any whose original-label intersection vector happens to have all entries in {−3,4}. This last restriction merely chooses a subset. On every actual station mark in the previously proved bound, each of the selected 39 fields takes only values 0,±1; consequently each has a small negative shore S of size six and a large positive shore L of size seventeen. All fields, all rows and all edges refer to the very same graph.

**Exact whole-graph edge budget.** At x∈S one has d_L(x)=6+d_S(x); at y∈L one has d_S(y)=2+d_L(y). Thus the internal edge counts have e_L=e_S+1. Counting common neighbors in L of pairs of S gives
~~~
21+4e_S+Σ_{y∈L} binom(d_L(y),2) = Σ_{y∈L} binom(2+d_L(y),2) ≤ 30−e_S.
~~~
So e_S≤1, e_L≤2. In particular each vertex in S has at most one S-neighbor and each vertex in L at most two L-neighbors. The true internal edge bounds, not just the pointwise restrictions, enter the price.

**Variables and physical tests.** The 259 candidate station marks from the preceding theorem are kept with their prior upper bounds. For an unordered pair of marks i,j, adjacency requires disjoint masks and residual Gram inequality (−8D−p)²≤(28D−e_i)(28D−e_j) in the integer numerator convention of the checker. Identical marks need capacity at least two. There are 4,615 surviving possible edge types (loops here mean two *different* sites of the same mark). Average any actual vertex/edge counts over the 12 automorphisms of the labeled singleton diagram; this does not assume physical graph symmetry. Variables are then common counts *per member*, not orbit totals. There are 43 station and 489 edge orbits.

Enforce singleton/pair/triple mark marginals, individual mark caps, and for each representative mark the 14 neighbors per station, four in each native set missing that mark, zero in the others. An edge type with identical marks contributes two ends. Charge each of the 39 signed fields with the pointwise shore-degree caps, e_S≤1, and e_L−e_S=1. All these constraints are invariant as a family under relabeling, so averaging is legitimate. The redundant positive equality stating total sites plus total edges equals 792 simply fixes normalization. One 139-term nonnegative integer combination has coefficient at least 2 on every one of the 532 unknown populations and right-hand side −165,543. This strictly rules out the third diagram.

**Replay:** `python3 -IBu verify.py [previous-eleven-word-directory]`. The default uses the adjacent published directory; only Python standard library and C++17 are required. The previous diagram's physical marks are rederived, all orbit memberships are independently generated using the full permutation group, and every price coefficient is checked exactly.
