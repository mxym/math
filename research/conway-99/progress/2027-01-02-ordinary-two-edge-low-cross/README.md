# The low cross-height of two perpendicular ordinary fields with two common edges is impossible

Zhang, Yongxian.

In any SRG(99,14,1,2), let f,g be perpendicular ordinary neutral 016 fields with precisely four common support sites. Assume that their four common sites induce two disjoint edges. Write S,T for their sixteen-site unsigned supports, and put

    k = (1/2) (1_S^T A 1_T − 16).

Then **k is 10, 12 or 14**. The lowest theoretical value 8 is excluded by the strict integer prices below. No rank or absence of any further shell is assumed. In particular, if genuine 018 is absent, the hypothesis on the common induced graph is automatic for every perpendicular four-contact pair. This is a statement about an actual pair, not an exclusion of all four-contact pairs.

For the neutral parts of the two canonical charge-one 127 midpoints introduced below, normalized to length one, the corresponding mutual products are 5/14, 1/28 or −2/7. These two midpoint vectors are both perpendicular to both ordinary fields. No realization of any of the three values is asserted.

## Short-field identities

Use d_x=(3I−A)e_x, with squared norm 23 and inner product d_x·w=7w_x+2q for a charge-q field (coordinate sum −11q). Its neutral eigen-equation is extended to (A+4I)w=−2q1. A nonzero neutral integral field has even norm at least 14. Indeed at norm ≤12 a double entry can be shifted to absolute charge one at norm ≤7, below its mass 11; a unit field with at most six entries per shore is impossible by counting same-shore common-neighbour pairs, since each occupied site sees at least four on the other shore. Charge one has minimum 21: below it a positive double shifts to a nonzero neutral norm ≤10, a negative double to charge two below mass 22; for a unit field there are at most four positives and 11 more negatives, each negative seeing at least two positives. In particular a neutral norm 18 or 22 must be signed-unit (shifting a double would give absolute charge one below 21).

By the [zero copositive theorem](../2026-12-26-zero-016-no-copositive/README.md), each of the four signed contact cells contains exactly one site. Name these p,r,s,q, in order (++),(+−),(−+),(−−). The common edges in the assertion are necessarily pq and rs. If pq were a nonedge, d_p−d_q−f−g would have neutral squared norm 42+32−56=18, a genuine 018. Reversing g deals with rs. All other common pairs share a shore in at least one field.

The [ordinary nucleus](../2026-12-21-norm16-cap-2310-and-rank38-support.md) is the signed 8+8 bipartite deck of internal degree four. Every same-shore pair has one or two common neighbours within that deck. The [ordinary exterior census](../2026-12-31-ordinary-exterior-load-budget/README.md) gives 11 blind sites, 64 height-one sites, and 8 independent height-two sites, where height is the number of neighbours in either shore. In particular, a support site has exactly two height-two neighbours.

If the two common pins on one f shore have c common f-neighbours within the opposite shore, then exactly c of the six private vertices of that opposite shore see neither common pin; the other 6−c see at least one common pin, hence have positive g-height. This proves k≥12−2−2=8. The same argument applies in reverse.

For either ordinary h with unsigned support U use its canonical genuine 127s

    Y_h^± = ((A−3I)1_U ± h)/2 − 1,      μ_h = (Y_h^+ + Y_h^−)/2.

These are genuine by the ordinary exterior census: their eight positives are the high sites, and their nineteen negatives are the blind sites together with the chosen eight-site shore. Since f·1_T=g·1_S=0 and f·g=0, all four mutual Y-products are μ_f·μ_g. From A²=12I−A+2J one obtains

    μ_f·μ_g = 44−7k/2,
    ||Y_f^± − Y_g^±||² = 7k−34,
    ||Y_f^± + Y_g^±||² = 142−7k.

Each independent choice of the two signs is included. The difference is integral neutral, so k is even. The sum has charge two, hence squared norm at least 22, giving k≤16. At k=16 it would have norm 30 and value −2 at the common site selected as negative by both mothers. Adding d_x there gives charge three, norm 33 and an entry +1, impossible at the absolute mass 33. Thus k≤14. On centering μ_h by adding 1/9, its squared norm is 196/9, and the normalized cross product is (220−18k)/112.

When k=8 the four differences, denoted Z, are genuine neutral cost-22 fields. Each has eleven sites per shore; the two induced shore edge numbers agree, say e. If x_i is a shore vertex's internal degree, it sees 4+x_i opposite neighbours. On the 77 outside sites write h for the equal shore-neighbour counts. Counting common neighbours of the eleven positive sites and counting their edges to the exterior give

    Σ_outside binom(h,2) + Σ_both_shores binom(x_i,2) = 44−9e,
    Σ_outside h = 110−4e.

Consequently the sum of the two nonnegative quantities Σ_outside (h−1)(h−2)/2 and Σ_both_shores binom(x_i,2) is 11−5e. Thus e≤2, without any missing shell.

## Complete 28-site domain at equality

The four common-pin same-shore pairs must all have internal codegree two. Each of the twelve private f sites is then either one of the four sites which miss both common pins on the opposite shore (g-height zero), or one of the eight remaining g-height-one sites. Among the latter, four already see two common pins of opposite g signs; each other private site sees exactly one common pin and must see precisely one g-private neighbour to balance its g-footprint. The same holds for g-private sites. If a single-pin f-private site sees pin x and its single-pin g-private neighbour sees y, sign balance in the f and g equations separately gives f(x)=f(y) and g(x)=g(y). Hence x=y. For each of the four common pins the unique singleton on either side must be joined, and these are the only four cross-private edges. Thus the induced union is determined by the two marked cores; no free edge is forgotten.

The verifier constructs the eight shore-preserving and eight shore-swapping automorphisms directly from the ordinary row masks. The 38 ordered marked-core types reduce to ten when both pinned same-shore codegrees are two. The resulting 100 ordered pairs reduce by independent sign reversals and interchange of the fields to exactly 24 representatives. The verifier acts on the named four cells, normalizes each core using its actual signed automorphisms, and checks the complete orbit partition. It regenerates the whole 28-site graph for every representative.

## Exterior columns and strict prices

There are 71 exterior sites. For each core independently enumerate all 1,820 labelled high catalogues. Specifically its eight same-shore deficit pairs (internal codegree one) on each shore are joined bijectively into the eight 2+2 high masks. Require that the graph on each high mask has maximum degree one, as follows from unique triangles through an edge. Low masking capacities are the mixed-shore residual codegrees after these highs, and the empty mask has capacity eleven. Keep every catalogue consistent with the footprints already named by the other core. For each remaining footprint take the largest residual capacity among all kept catalogues; these separate maxima deliberately relax simultaneous catalogue consistency.

Join all possible exterior masks on the two cores agreeing on their common pins. The column is the union on the 28 named sites. Reject overuse of a saturated common-neighbour pair or excessive known codegree with any named vertex. The multiplicity of a footprint is bounded by the minimum of the two residual capacities, and by one when its union has size at least three (distinct outside sites cannot share three neighbours).

Use also the four literal root receipts W=d_x−f(x)f−g(x)g for the four common pins. They have charge one and norm 27. Each is signed-unit, its positive shore of eight sites entirely named, and its negative shore consists of twelve named sites together with the seven exterior neighbours of x. At k=8 its positive graph has exactly the indicated pin edge, as checked directly on every complete board. Its cap is exterior and adjacent to x, hence negative in W. No absence of 226 is used for the cap test. The [all-rank negative forest theorem](../2026-12-21-127-all-negative-paths-stars.md) permits only isolated sites, paths on at most four vertices and isolated three-leaf claws in the negative graph. The final negative degree of any named negative or hypothetical exterior negative is its number of positive neighbours minus two. It must be in 0..3, at least the already named negative degree. There are six negative edges, and the sum of negative degree binomials is at most 12: count the positive-pair common-neighbour flags (56−1) and subtract the negative contribution, using the absence of positive wedges. This explains the individual exterior mask wedge test. The known negative subgraph must itself have the stated forest form.

On any exterior mask all four Z differences have the same value, the difference of its heights in the two ordinary cores, which must be −1,0,+1. Their known shore values are fixed by the same formulas. A column cannot by itself spend more than the remaining two-edge allowance on either same-sign shore.

For completeness the nonnegative column populations x must satisfy the following rows, in the program's order:

* total 71, then every positive remaining named degree and unordered named-pair codegree;
* for each ordinary core its remaining high and blind populations and its per-support-site high-neighbour count;
* the remaining positive and negative population of each of the four Z fields, eleven in each full shore;
* for each W the total negative degree twelve, less the exact final degrees of its named negative sites;
* upper rows for each Z and each shore: the weighted count of edges between this named shore and exterior same-sign sites is at most two less the internal named edges. Edges between two exterior sites are not charged in these rows.

The equality multipliers y may have either sign; upper-inequality multipliers z are nonnegative. If b,d are the target and upper lists and c_j is the resulting coefficient of a population x_j∈[0,u_j], feasibility requires

    Σ_j u_j min(0,c_j) ≤ y·b + z·d.

Each of the 24 supplied integer lists violates this with a strictly positive integer gap. No floating arithmetic, solver status, saved list of station graphs, budget or graph-realization assumption enters the replay. The candidate columns and all rows are rebuilt from scratch from the marked decks. The two price files are merely the integer multipliers.

Run `python3 -IBu verify.py` using Python standard library and g++ (GNU C++17). The program checks all orbit coverage, the full matrix-stream digest and each exact inequality.
