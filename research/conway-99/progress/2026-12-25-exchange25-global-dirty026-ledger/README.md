# Exchange-25 repetitions beyond two: a simultaneous global price in true 016, 018, and 026, without a 050-stock multiplier

Zhang, Yongxian

At any rank, first choose **one fixed surviving subset** B of the genuine 337 fields such that all same-positive-pair half-distances in B are at least 19. For every **unoriented** genuine signed exchange-25 difference line Δ, count m(Δ) actual positive pairs for which both exchange endpoints belong to B. The two orientations are not counted separately. Different sign-lines on the same unsigned support do not share a free allowance from the global budgets below. Put n_j=#{Δ : m(Δ)=j} and
    
    T = Σ_Δ (m(Δ)−2)_+.

Let N016,N018,N026 be the numbers of actual **oriented** signed-unit fields of the indicated types, with both signs counted. Put κ=20; if the *same B* has all same-positive-pair distances at least 20 use κ=10. Then, simultaneously,

    T+n5+2 n6 <= κ N016                 (at all ranks);
    T+n5+4 n6 <= κ N016                 (rank 38);
    T+2 n5+4 n6 <= 9 N018 +16 N026     (at all ranks).

The number of signed exchange-25 differences in these inequalities has no raw 050 multiplier. They allow repeated use of a signed 026 only at the explicit tariff proved below. These bounds do not establish T>0 or an upper bound for all exchange-25 edges: directions occupied just once or twice contribute zero to T. They are not a global contradiction.

## The joint four-column ledger

At each Δ, let G be the true-016 graph on m vertices, R its number of true-018 edges, and S its number of linked squares. Put τ equal to the least number of vertices meeting all triangles of G (zero for an empty triangle family). For m>=3 there are no linked squares. The [unrestricted rank-free classification](https://github.com/mxym/math/commit/b75034cf507e2a372fe411aca49d301b9ad67a56) applies to subsets of actual endpoint pairs on a fixed signing: G is diamond-free, has no independent triple, and m<=6. At m=6 there are two disjoint triangles linked by a matching; at rank 38 the matching has size two or three. A clean five is C5. The simultaneous ledger is

    Σ_Δ |E(G)| <= κ N016,             Σ_Δ R <= 9 N018,
    Σ_Δ S <= U2/2,                    Σ_Δ τ <= 4 D026 <=16 N026.

The first three upper bounds are precisely the [physical cross-axis inverse prices](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md), on the **same** B. U2 denotes only true positive-charge 226s with nonadjacent positive pair and both hats zero. The alternative true333/230 square inventories in that reference apply unchanged; they are not added together.

For the new last column, call a 337 dirty if a physical triangle through one of its two positive roots has other coordinates zero and zero. The [marked 026–337 bijection](../2026-12-20-unit-26-37-transport.md) bounds the number of dirty fields by D026=Σ_u e0minus(u), where u runs over actual signed 026s and e0minus counts negative-shore edges with zero triangle cap. In particular D026<=4 N026. A dirty 337 with more than one marked triangle is not falsely identified as more than one distinct endpoint.

A triangle of G on Δ must contain a pair with a dirty endpoint, even if the graph has many 026s elsewhere; this is the [local scope of the three-cube certificate](https://github.com/mxym/math/commit/3732b0d0a9d39e817c2461ea78ab00ca00763ccc). Hence τ is at most the number of actual dirty positive-pair vertices at this Δ. Summing this latter count over Δ is bounded by the number of dirty-endpoint incidences on actual surviving exchange-25 edges: choose one dirty endpoint if both are dirty. Each occurrence of a field b and its partner c determines one exchange and one Δ.

Every such b has at most four surviving radius-25 partners. Indeed an endpoint of any 25-edge automatically has a nonadjacent positive pair and both common hats negative, without an absence assumption, by the [unrestricted endpoint theorem](https://github.com/mxym/math/commit/b71f20c06ee118c8bff89fc911705fa411f56a6d). In the [actual radius-25 star](https://github.com/mxym/math/commit/9485b13b3adef9ab7f758950156afe35e5f44691) each neighbor selects four sites from each of two eight-site blocks and seventeen from a 54-site block; all other data agree. For five neighbors the largest possible total of their ten pairwise radii is 187, by balancing the incidence columns in these three blocks. The same B requires at least 190. Thus the sum of the dirty-endpoint incidences is at most four times the number of actual dirty 337s, yielding the last column. Without the global same-P separation condition this multiplication by four is not justified.

In particular, two dirty pairs must be counted at a six; a five different from C5, or a four or three containing a green triangle, needs one each. Exactly these are the minimal vertex cover sizes of the green triangles. In the branch without genuine 018, only sizes up to three can occur, and each three contributes one to τ; hence n3<=4D026. Absence of both 018 and 026 recovers zero threes.

## Integer projection

For m=3,4,5,6 the respective lower bounds on (green edges, red edges plus τ) are (1,1),(2,2),(4,5),(6,8) respectively. At size six the green lower bound strengthens to eight at rank 38. These are minima in each column, not assertions the minima are achieved by one graph. The standard-library checker enumerates every labelled necessary graph, tests every subset hitting its green triangles, and verifies both supporting inequalities at every size; m=1,2 (including a two-pair square) need neither tariff. Summing the two lower bounds yields the stated simultaneous estimates. Run `python3 -B verify.py`.
