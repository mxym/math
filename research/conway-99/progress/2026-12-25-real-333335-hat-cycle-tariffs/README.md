# Same-hat receipts give a strong edge coloring; their support cycles improve the global price

Zhang, Yongxian

Let u,v denote the positive-charge counts of genuine 335 and 333 fields in a hypothetical Conway graph. The [earlier actual same-hat inverse](https://github.com/mxym/math/commit/90d228888847877a0414df7c02c1cb524fbf49bc) gave per-field caps 680 and 1089. We obtain improved costs depending only on the individual negative graphs. In particular a single whole-graph 335 has cap **464**, and when v≤2 each 333 has cap **690** (660 if v=1). The possible roots counted here need not admit a decomposition.

At most 8316 marked root-hats (P,h) exist. For each, put q equal to the number of different actual receipts admitting a long same-hat pair there. Let L=Σq, summed over the whole graph; some marked roots can use several fields. With H the number of bad genuine 337s, Nbb the number of all actual co-positive short pairs among them, if u+v≤2 then
~~~
       Nbb ≥ 2H−24948−L.
~~~
There is no missing-color requirement; e.g. in the joint inventory alternatives (u,v)=(0,0),(0,1),(0,2),(1,0), the bound is Nbb≥2H−26328, improved to 2H−25412 in the last alternative. No claim about participation in an open mass endpoint, no assumed lower bound on H and no whole-rank exclusion are involved.

## Per-field geometric tariffs

For an actual negative triangle C of a charge-three z of cost 33 or 35, z' = −1−z−D_C has the same charge and cost. Indeed D_C^2=39 and z·D_C=−3; z+D_C has charge six, sum −66 and cost z²+33. The ordinary 333/335 sectors are signed unit (at 35 a negative double would shift to charge four below its minimum 44; the triangular excess is only one). The new field differs from z since 2z=−1−D_C would be odd on the 60 sites missing C. Two triangles give different z' by the even-small-set lemma of the earlier inverse. Consequently the number τ of negative triangles of each field is at most v−1 or u−1, respectively. The following bounds use the *actual* negative triangle count when known.

**333.** Write ρ for its negative four-cycle count. The previous bound 1089−9τ−4ρ counts precisely nonadjacent zero pairs with just one negative common neighbor h. Both leaf-to-h caps must additionally be zero. For every negative h not on a triangle, its two negative neighbors are nonmates in N(h). Each is mated to a different zero p there. Such a p cannot be a leaf, but has at least seven candidates in the previous count: every other of the eleven zero q in N(h) is nonadjacent to p. Of the six negative neighbors of p, h and its negative mate w are already identified. Since h~w has only p as its common neighbor, w cannot be the other common negative of p,q. All remaining four negative tips have at most one other common neighbor with h besides p (each is not adjacent to h, since p and w are mates in N(h)). Thus at most four q have another negative common. The two forbidden p together remove ≥13 distinct formerly counted pairs; the overlapping unordered pair is deducted only once. Therefore the cost per true333 is at most
~~~
   min(1089−9τ−4ρ, 660+30τ−4ρ).
~~~
In particular it never exceeds 990 (τ≤11) and is at most 660+30 min(v−1,11).

**335.** Let s be its unique positive site; it has ten negative neighbors and four zero neighbors. The seven mate-edges of N(s) comprise e zero-zero pairs, e+3 negative-negative pairs, and 4−2e mixed pairs, where e∈{0,1,2}. Each negative triangle must have exactly one vertex c adjacent to s: if C misses s altogether, z'(s)=−2 would contradict its signed-unit norm 35, and any site adjacent to two triangle vertices would contradict the unique edge cap. Its two other sites are outside N(s). Negative sites have degree at most three in the negative graph, and edges in any single vertex neighborhood form a matching; negative triangles are therefore vertex disjoint.

A center-private representation at h requires h negative in N(s), with s the only positive in N(h) and three negative neighbors there. Both leaves must come from different all-zero mate-edges of N(h), with four endpoint choices per two mate-edges. Unless a negative triangle occurs at h, the all-zero mate count is four when its mate of s is negative, and three when that mate is zero. This is because the number of all-zero mates is 7−4 plus the number of internal pairs among s and the three negatives. Across h these two cases occur 6+2e and 4−2e times. A negative triangle adds one all-zero mate pair, costing at most 16 extra leaf choices per such h. There are exactly τ exceptional h. Thus the center contribution is at most 192+24e+16τ.

For a leaf-private representation its adjacent leaf p is one of the four zero neighbors of s, and sees seven negatives. If its mate at s is negative, that negative cannot be h, since h is not adjacent to s. These two types of p number 4−2e and 2e, respectively, giving ≤24+2e pairs (p,h). At h the two negative neighbors are nonmates unless a negative triangle is present. There are normally five all-zero mate pairs, one exhausted by p and its cap, leaving eight possible second leaves. In the exceptional case there are two extra choices. There are at most 2τ such h not adjacent to s and each has at most two eligible p (common neighbors with s). Hence the leaf contribution is at most 192+16e+8τ. Summing and retaining the earlier elementary cap gives
~~~
   min(680,384+40e+24τ) ≤ min(680,464+24τ).
~~~
These are per-field upper bounds, not per-site multiplicity bounds. L is at most their sum over the u+v actual fields. In particular L≤1380 under the four inventory alternatives stated above, or ≤464 in the lone-335 case.

## Physical receipt colors are induced matchings

At fixed (P,h), color each long pair b_i,b_j by its actual z=b_i+b_j−D_{P+h}; its radius R is 19 or 20. A color class is a matching since one endpoint and z determine the other. In fact it is an *induced* matching. If two distinct edges have the same z, their pairs have equal coordinatewise sums of negative-set indicators of size 35. On their common center's R+R variable sites each pair is a pair of complementary halves; elsewhere there is no variation. Thus the two physical cross-distances from either endpoint of the first pair to the second pair sum to R. Each distance is at least 7 (distinct signed-unit neutral difference with cost at least 14), so both are ≤13. They are short. No long cross edge is possible. This applies to all color counts, without a palette restriction.

For q=0 each same-hat graph on n sources has no long edges; with q=1 it is a matching. For q=2 a long path on four different vertices is impossible since its three edges must have different colors. Triangles also require three. A star of degree three likewise requires three. Therefore with q≤2 every component of the long graph is a singleton, edge or three-vertex path; their respective upper long-edge counts are 0, floor(n/2), floor(2n/3) across q=0,1,2. For every n this gives at least 2n−3−q short pairs in the marked root; for n≥6 already binom(n,2)−2n/3≥2n−3, smaller cases directly. Summing over 8316 marked roots counts only within-hat pairs and proves the displayed inequality. An even stronger exact population bound uses the corresponding binomial-minus-floor costs at the actual n(P,h), rather than their linear minorant. At q>2 no such three-vertex component claim is made.

Run python3 -I -B verify.py (standard library). It tests all 556 possible negative cycle partitions for 333, the site/mate integer prices, the component bounds and the two-color graph classification on small labeled graphs, in addition to the proofs above.
