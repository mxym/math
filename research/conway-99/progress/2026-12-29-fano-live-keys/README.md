# Physical Fano-key capacities for the surviving four-family support

Zhang, Yongxian. On the rank-38 support {026,337,125,230}, suppose a Fano field occurs (there is at most one). For either orientation and for **actual** Hoffman 22-cocliques, we obtain:

| Root intersection pattern | Fixed key | Maximum sets |
|---|---|---:|
| (0,3) | collinear triple of roots on the second shore | 3 |
| (0,3) | noncollinear triple on the second shore | 16 |
| (1,3) | a on the first shore and its three opposite nonneighbors on the second | 16 if M=1, 19 if M=2 |

Thus the last type has at most 266 actual sets over both orientations (subtract 3 for each one-edge rooted diagram among the fourteen roots); the first row of the table has at most 42 over both orientations. There are 28 noncollinear triples on each Fano shore. These bounds do not exclude the whole support or its Fano layer.

## Geometry and notation

Use the [two-shore Fano/Hoffman types](../2026-12-29-hoffman-fano-pair/README.md), and the recent [rooted Gram and collinear-key paper](https://github.com/mxym/math/commit/a6b8a278bd4227ee2ef71fe3c06391f87a9cd358). A,B are the independent seven-shores, K the 15 blind vertices. The other 70 are bright; each has one A neighbor, one B neighbor, three K neighbors. A key specifies the exact selected A,B vertices. For a 22-set its number of blind vertices is 3(|E∩A|+|E∩B|)−6. At root a, T is the four adjacent B-roots, W its ten bright neighbors. The four singleton-position brights have B labels in T, the six doubles outside T. Its 15 blind neighbors-of-pairs are the edges of the cubic diagram on W, each blind vertex touching two W tips. M counts its edges between singleton positions and **equals 1 or 2** at rank 38 by the [older arbitrary-Fano two-star work](../2026-12-20-rank38-fano-stars/README.md). The 36 bright vertices in columns T not in row a are indexed by pairs (t,w) with t in T and w in W, excluding the four mate pairs. Each is adjacent to exactly that one W tip: the specified t,w are exactly its two common neighbors with a. Call the resulting sites U; there are 12 slots with singleton W tip and 24 with double tip.

For two distinct 22-sets within a fixed key write j for its intersection. Necessarily j≤11: higher intersections are impossible except 15 by the cited two-set geometry, and 15 makes the difference into a Fano field. The only available one is the designated Fano; two sets in the same key have identical root incidences and cannot have that difference. Also j≠10, since the signed difference would be a genuine missing 024. The older [saturated 022 theorem](../2026-12-24-saturated022-blind-set-and-positive-spectrum.md) applies at j=11: for the signed difference the eleven common vertices exhaust the entire zero-neighbor set, and every other zero vertex has one or two neighbors in each difference shore.

For fixed (0,3), let v count shared blind vertices. If j=11, one half of the difference contains 11 sites, of which 3−v are blind and 8+v bright. The four B roots outside the chosen triple are outside both 22-sets, so each sees at most two difference-shore sites. Every difference bright lies in one of their columns, hence 8+v≤8. Thus v=0; each of those four columns has exactly two difference brights and exactly two common brights. For a collinear triple equal to the nonneighbors of a, each 22-set chooses the same four W singletons. Then a is outside the two sets but sees no difference site, so j=11 is impossible. There are seven fixed sites (the roots and singles), then three chosen blind sites out of M+3≤5, and twelve bright sites out of U. Any two have at most nine common vertices and at least one shared blind, so their U overlap is at most one. Four such sets would place 48 incidences into 36 U sites, producing at least 12 pair coincidences, exceeding the six available pairs. This proves the first table row.

## Exact physical pair lower budgets

Write C(n,t) for the balanced minimum sum of binom(m_i,2) when n nonnegative multiplicities total t, i.e. n binom(floor(t/n),2)+(t mod n)floor(t/n). We sum intersections over unordered pairs of l actual sets.

In the noncollinear (0,3) case the seven A rows see the chosen B-triple in h=1 (three rows), 2 (three), 3 (one). Every triple is either a Fano line/nonneighbor triple or is a binary basis, so the latter histogram follows from the seven nonzero binary functionals applied to a basis. In a row seeing h chosen roots exactly 4−h of the fiber's 4+h available bright sites are chosen (one site for each adjacent B label, two for each nonadjacent one); no bright in a chosen column is allowed. Count three common B roots, the blind pool of 15 choosing 3 each, and these seven bright rows. The total is at least

    L03(l)=3 binom(l,2)+C(15,3l)+3 C(5,3l)+3 C(6,2l)+C(7,l).

For (1,3) the three B roots must be precisely the nonneighbors of the chosen a. There are four fixed roots, six chosen blind sites, and twelve chosen bright sites, all in U (no W bright can belong to E since a is selected). For each w in W, its four E neighbors consist of a, additionally its B root exactly for a double w, its selected incident blind-edge sites, and selected U slots with that very tip. Thus the count of the last is exactly 3−[w double]−d(w), where d is degree in the subgraph of the six chosen blind edges. This uses the complete geometry, not a capacity relaxation on unrelated roots.

Partition the 15 blind edges by number 0,1,2 of singleton endpoints: sizes M+3,12−2M,M. Their occupancy totals across l sets are A,B,C with sum 6l; all within [0,l times the respective pool size]. The total number of chosen incidences in the two U pools is respectively 12l−B−2C and B+2C. Hence the physical pair lower bound L13(l,M) is 4 binom(l,2) plus the minimum of

    C(M+3,A)+C(12−2M,B)+C(M,C)+C(12,12l−B−2C)+C(24,B+2C)

over all such feasible nonnegative aggregate sizes. The verifier allows all integers satisfying these necessary bounds. Also, if a pair in this key meets in eleven, its six selected blinds share v in {1,2,3}: one difference shore has 5+v brights, counted over the six unselected A roots and the four remaining B roots, each with one or two contacts. Thus 6≤5+v≤8. The numeric bounds below do not rely on this last refinement.

## Four-dimensional finite geometry, including repeated residues

Use the **eigenlattice's** rank-six nondegenerate quotient over F7, with square determinant as derived in the [rank-38 common-pair note](../2026-12-20-rank38-337-seven-common-pair.md). The centered e_E=1_E−(2/9)1 belongs to the integral −4 lattice localized at seven; f is the signed Fano vector. Both reduce to zero norm. In one fixed key their pairing c is a common nonzero element ±2 or ±3. Taking any one e0=e_E, span(f,e0) is a hyperbolic plane. Its orthogonal complement is four-dimensional nonsingular of nonsquare determinant; use diag(1,1,1,3) for its form Q. Each other e has the unique form e0+u−Q(u)f/(2c) therein. For two physical sets,

    Q(u−u′)=−2(j−44/9)=−2(j−1)    in F7.

Distinct physical sets may give the **same** u; nothing is merged. For q=0..6 define W(q)=(8,11,7,3,6,9,5). Taking all j in 0..11 except 10 shows j≤W(q). In a single residue any pair intersects in at most eight; the physical lower L03(4)=51>48 excludes four in the (0,3) case; L13(5,1)=90 and L13(5,2)=89 both exceed 80, excluding five in (1,3). Thus multiplicities are at most t=3 or 4 respectively.

Join actual vertices when their residues are distance one (not when their intersection happens to equal eleven). A k-clique consists of distinct residue points forming a unit simplex. Its differences from its first point have Gram (I+J)/2, determinant k/2^{k−1}; a 6-clique is impossible since this would give a nonsingular order-five Gram in dimension four. All k-cliques for k≤5 have a single isometry type: the nondegenerate span is determined by that same Gram, and its complementary form by dimension and determinant. This is only symmetry of the **abstract counting space**. No graph automorphism is imposed.

Greedily remove a largest clique from the remaining finite family; repeat. This partitions each actual family into nonincreasing clique sizes k≤5. For a k-clique and one later point, at least one distance is not one (otherwise the earlier maximum clique was not maximum). For one exact representative enumerate all 7^4 points; the maximum of the sum of W at those k distances is respectively 9,20,31,42,52. For k=4 exactly four maximizers exist and their pairwise distances are 2; a later unit clique of size b has at most one maximizer. Hence between this clique and that later one the price is at most 41b+1. For all other k use b times the tabulated bound. Inside each clique use 11 per pair.

For k=5, every maximizer is numerically equal to one of the five original residues and the next possible score is at most 50 (not 51). These bounds against an entire 5-clique apply even to earlier points, since no six-clique exists. Among all l physical sets at least max(0,l−5t) lie outside its five residues by the multiplicity cap. Each loses at least two relative to its ideal score 52. If there are g such 5-cliques, across two 5-cliques a shortfall may be charged from each side, and no shortfall can be charged more than twice. Since the cross allowance for *every* pair involving a 5-clique was 52 times the smaller size, one may subtract g max(0,l−5t) from the total allowance. This is a correction for reuse of real residues, not a distinct-point assumption.

Maximize that upper bound over all nonincreasing partitions of the integer l with parts 1..5. The exact comparisons (physical lower versus finite upper) are:

| Test subset | Lower | Upper |
|---|---:|---:|
| 17 sets, noncollinear (0,3) | 1,429 | 1,427 |
| 17 sets, (1,3) and M=1 | 1,440 | 1,433 |
| 20 sets, (1,3) and M=2 | 2,006 | 2,000 |

Any larger family contains the forbidden subset. As a simpler independent benchmark, Turán's theorem from the six-clique exclusion requires at least C(5,l) nonedges (maximum j nine on a nonedge). The respective looser cutoffs l=23,21,25 give 2700>2699, 2249>2242, and 3201>3200. Run python3 -IBu verify.py, standard library, for both sets of inequalities, all finite residues, clique moment bounds and multiplicity cases.
