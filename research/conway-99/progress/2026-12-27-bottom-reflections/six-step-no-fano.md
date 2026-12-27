# Six-step displacement: no Fano jump in any real positive-edge reflection walk

Zhang, Yongxian

At every rank, without palette assumptions, if a nonbacktracking six-step positive-edge reflection walk on actual 125 fields does not close, then its two endpoint fields have **squared distance at least 28**. In particular they cannot differ by a genuine 014 (Fano field). This is about actual reflection trajectories, not arbitrary 125 pairs or arbitrary pairs of triangular prisms.

**Twelve pivots sites and the displacement tariff.** Use the [all-palette four-step theorem](four-step-all-palettes.md) and [the five-step transfer](walk-extensions.md). Write the six pivots as a,b,c,d,e,f. Even rungs a,c,e and odd rungs b,d,f each form a three-rung strip: adjacent rungs in the strip are joined by a perfect horizontal matching, with optional chords from the first to the third rung aligned along the two horizontal tracks. The chord counts m₀,m₁ are each 0,1 or 2. The only possible cross edges between the two strips are from a to f; write k for their number. No endpoints coincide: in particular both ends of f have a neighbour in d, while a is anticomplete to d. Set U=a∪c∪e and V=b∪d∪f and call q=m₀+m₁−k.

Iterating Y_{i+1}=v_i−Y_i gives H=Y₆−Y₀=d_V−d_U. From d_x·d_y=21δ_xy+2−7A_xy, or from the preceding scalar transfers, one has
```
||H||²=56−14q,       Y₀·Y₆=−3+7q.
```
The q=4 case is exactly a closed walk; q>4 is impossible. Since any two 125 fields have dot product at least −14, q≥−1. To prove the theorem it suffices to eliminate q=3. Its possibilities are (m₀,m₁;k)=(1,2;0), (2,1;0) or (2,2;1).

**Norm 14.** An integral, charge-zero squared-norm-14 eigenvector H for eigenvalue −4 must be the ordinary Fano field. Indeed each side's total mass is at most seven, and a coordinate of absolute value ≥2 would require opposite mass ≥8 among its neighbours. Thus there are seven +1, seven −1, and each has at least four neighbours on the other shore. The pair bound 7·binom(4,2)=42=2·binom(7,2) on each side forces exactly four, no same-shore edges, and exactly two opposite-shore common neighbours for each same-shore pair. This is the symmetric (7,4,2) design complementary to the unique Fano plane: one may label each shore by the seven nonzero vectors in F₂³ with cross adjacency given by odd dot product. Any exterior site either misses both shores or sees exactly one vertex on each: it cannot meet two stations of a shore because their two common neighbours are already inside, and the two degrees are equal at a zero station.

In a strip with precisely one chord, the two endpoints of the missing chord have degree two within that strip; all others have degree three. If the other strip is a full prism and anticomplete to the first, H has the same nonzero value at both deficient endpoints, but H is zero at their actual common horizontal midpoint. This violates Fano same-shore saturation. It remains to handle two full prisms with one actual bridge edge.

**The named 24-site core.** Both prisms consist of two triangles joined by the three rung edges. Label the unique bridge endpoint in U by the first negative Fano station 0 and that in V by the first positive Fano station 7; these are incident Fano points. Transitivity of the Fano linear group on such incident pairs allows this normalization (the dot product of the corresponding nonzero vectors is one). In U number the triangle through 0 by (0,14,15) and its matched triangle by (16,17,18), with rung edges (0,16),(14,17),(15,18). The analogous V triangles are (7,19,20) and (21,22,23). Fix the walk order
```
(0,16), (20,23), (14,17), (19,22), (15,18), (7,21).
```
This is only labelling: each free pair of nonbridge rungs can be exchanged independently before constructing the two prism labels. The 14 Fano stations together with the two prisms have 24 distinct labelled points: on both cubic prisms H is zero except at the single bridge endpoints.

Each of the five residual prism sites per side is either Fano-blind or sees one from each shore. Enumerate all such site masks respecting the already fixed bridge and internal edges. For each partial board reject a common-neighbour overrun on fixed sites. A site outside a prism can see at most two of its vertices, in which case it sees the two ends of a rung: horizontal edges and nonedges have their full common-neighbour quota inside the prism. For each Fano site p we have the precise equality
```
|N(p)∩V| = |N(p)∩U| + 3(1_V(p)−1_U(p)) − H(p).
```
In particular each positive Fano site other than the V bridge root has at least one U neighbour, and symmetrically on the negative shore. There are 630 labelled profiles on each side, producing 2,640 compatible full boards. Factor out six linear Fano relabellings fixing the marked bridge and the simultaneous shore/side exchange with walk reversal. There are 247 classes; the verifier regenerates rather than assumes their coverage.

For a named site p its word w_i=Y_i(p) is found by trying the three possible initial values and propagating w_{i+1}=3·[p∈e_i]−|N(p)∩e_i|−w_i. Enforce signed-unit entries, positive entries in both fields at each actual pivot endpoint, w₆−w₀=H(p), no opposite signs across a three-step interval, and the three-pivot exterior height bound when a site is not in that window. Check the known 125 positive graph is a matching with at most two edges. Only 52 of the 247 classes admit any words, and in each the whole named seven-field sign array is unique.

**Remaining 75 physical sites and integer separating prices.** Any point beyond the named 24 is Fano-blind or has a matched pair of Fano neighbours; it has equal heights into U and V since H=0 there. Its prism neighbour set on either side is empty, a singleton, or the endpoints of one rung. The three-window bound, degree/codegree remaining quotas, and permissible unit sign words are checked explicitly. In each internal field (positions 1 to 5) both positive edges are fixed by the adjacent pivots already; an exterior positive cannot meet any named positive. At the two ends it in particular cannot meet a point of that field's already paired pivot.

Columns are the possible outside neighbourhood masks with their seven signs. Their nonnegative counts must meet the remaining total 75, all 24 degrees and all named common-neighbour quotas, each field's 7 positive and 18 negative counts, (A Y_i)(p)=−4Y_i(p)−2 at each named site, and all field pair products. These products at separations 1,2,3,4,5,6 are −7, −3, 7, −3, −7, 18; at five steps the first and last rungs of each five-step window have two horizontal chords in its full prism. Integral separating prices are supplied for all 52 cases: all 51,494 rebuilt columns have nonnegative price, while the required RHS has price −5 to −1. Thus none of these labelled two-prism/Fano cores can extend to an actual six-step 125 walk. Ordinary single-bridge prism pairs with no such walk are not ruled out by this calculation.

**Consequence.** Every nonclosed six-step displacement has q≤2 and lies in the native station-difference lattice, with squared norm 28, 42, 56 or 70. A zero displacement closes at its start and is an actual six-cycle by the earlier short-cycle results. No upper bound on how many nonclosed walks consume the same norm-28 vector is assumed here.

Run `python3 -IB six-step-no-fano.py` (standard library).