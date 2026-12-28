# Every physical angle-two Fano/016 difference is a genuine 026

Zhang, Yongxian

**Prior result and scope of this packet.** The all-rank theorem was already established in the [27 December mixed-angle-two proof](https://github.com/mxym/math/commit/9f2ea1c4745b26af1e49a47b70924bf818c019cf). This is a focused, smaller replay of the same certificate bank: it keeps the 11 angle-two opposite-overlap orbits and their 1,686 exterior columns, rather than the full 172-orbit/59-price bank. It is not a new mathematical exclusion.

At every rank, without a shell-absence or nativity assumption, an oriented physical Fano `v` and physical ordinary 016 `f` with real product `v.f=2` **cannot have an opposite-sign overlap**. Thus `v-f` is a signed-unit neutral field of norm 26. In particular, if true 026 is absent, **the real absolute angle two is absent**, not just the zero-opposition subcase.

The first conclusion does not follow from the norm alone: a raw 026 can have a double and lead to a true 121 under a station shift. This is the possible payment in [the older angle-two estimate](../2026-12-23-last-seven-fano-016-angle-two-price.md). Here we rule out that particular source directly using adjacency and full two-step counts on its actual sixteen known vertices, independent of how many 121s exist.

**Tables on the 16 sites.** Use the [ordinary 016 signed bipartite graph](../2026-12-27-rank38-physical-angle4/README.md), crossing rows 53,77,83,106,154,166,169,212, eight positive then eight negative vertices. If the 016 signs are exchanged, its line and the absolute product are unchanged. Color its stations by the Fano positive shore X, negative shore Y, the blind set W and exterior R. These have total sizes (7,7,15,70). Each graph vertex has the following numbers of neighbors in those four colors, according to its own color, by the Fano geometry and the two 22-cocliques:
```
    X (0,4,0,10)    Y (4,0,0,10)
    W (0,0,0,14)    R (1,1,3,9).
```
Write mass(T)=|T∩f+|−|T∩f−| on the named graph. The [signed mass identity](../2026-12-23-fano-support-and-016-signed-mass.md) gives mass(W)=3 mass(X∪Y) and |mass(X∪Y)|≤1. Enumerate disjoint independent subsets X,Y of size at most seven; an uncolored site meets each in at most one neighbor. W is an independent set outside their union and its open neighborhood, with at most three W-neighbors for an exterior site. Require |mass(X)−mass(Y)|=2 and let k=(|X∪Y|−2)/2≥1. This enumerates all possible opposite-overlap cases without presupposing k≤2. Swapping X,Y is immaterial; the sixteen verified permutations preserving the named 016 adjacency (some interchange the shores) are safe relabelings. There are 16 labeled candidates with k=1 and 96 with k=2, in one and ten orbits respectively; no other k survives this superset. The eligible tests and numbering are given in `verify.py`.

**Full exterior balance.** On each of the remaining 83 actual vertices take its neighborhood mask m on the named sixteen sites, and its color z. Because the 016 equation is Af=−4f at a zero site, the two shores occur equally often. Its neighbors induce a matching, so each selected site sees at most one other selected site. A pair i,j in m has already one common neighbor outside the named 16, so its common neighbors among the 16 plus one must not exceed 2−Aij. Testing all 65,536 masks leaves precisely 113 possible masks. Each is combined with every outside color whose degree row allows these known neighbors. Require the resulting nonnegative physical multiplicities to supply:
* the exact residual number of common neighbors on every one of the 120 unordered pairs of named sites;
* each of the four residual Fano-color populations;
* each of the 16×4 residual colored degrees on named sites.
A column charging any zero right-hand side must have multiplicity zero. Each retained column has nonnegative scalar product with its stored integer price, whereas its prescribed right-hand side has strictly negative product. All eleven prices are checked against every eligible column, without a floating-point solver. This excludes all positive k. For k=0, the near difference is a signed-unit field by definition. No other angle, support branch or whole graph is excluded here.

Run `python -IB verify.py` using only this directory and the Python standard library.
