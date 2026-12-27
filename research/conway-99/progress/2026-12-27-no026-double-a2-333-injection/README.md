# Two type-two Fano payments inject into genuine 333 fields, at every rank

Zhang, Yongxian

Assume no genuine signed-unit 026. In the ordinary Fano translation graph on the set of all U genuine charge-one 123 fields, let e₂ be the number of unoriented type-a=2 edges and n₂ the number of vertices incident with two such edges. Let T₃₃₃ denote the number of **ordinary** genuine charge-three norm-33 fields, not the number of native records of a specified theta section. Then
```
n₂ ≤ T₃₃₃,       3e₂ ≤ U + T₃₃₃.
```
All double-a=2 centers, their two translation neighbors and their two inverse-cap witnesses have independent positive shore. Thus any 123 with a positive internal edge has at most one a=2 payer. If genuine 333 is absent everywhere, the type-two edges form a matching with disjoint inverse-cap witnesses and 3e₂≤U. Absence from one native section is insufficient. These are necessary restrictions, not a nonexistence result for rank 38.

**Definitions and input.** For an oriented actual Fano direction F, let C_F=W_F∪F⁻ be its independent Hoffman 22-set and h_F=−1_{C_F}, a charge-two field. Every vertex outside a Hoffman 22-set has four neighbors inside. We use the [all-rank inverse-cap edge ledger](https://github.com/mxym/math/commit/532eda803a5f1e7526edad220af7e6ce32628c77). At a true a=2 payment Y·F=7, the field h_F−Y is another true 123. Thus Y has no positive sites on C_F. Its 17 negative sites include exactly eleven in C_F: five in F⁻ and six in W_F. Distinct physical lines are light or heavy since true 026 is absent. Distinct-line caps meet in at most five points, with five only for an oriented aligned light pair F·G=2; in this case h_F·G=h_G·F=1. Indeed light pairs share two blind sites, one blind/opposite-shore site in either direction, and at most one shared negative-shore site, present only for aligned orientations; heavy pairs give at most two. Also h_F·F=7. A charge-c integer field has coordinate sum −11c.

**Forward map.** Suppose Y has two type-a=2 payers F,G oriented toward Y. Their eleven-element sets of negatives intersect in at least 22−17=5, hence in exactly five: the caps meet in five, all on Y-negative sites, and all seventeen negatives lie in their union. Put Q=h_F+h_G−Y. It has charge three and squared norm 22+22+23+2×5−2×11−2×11=33. Since its coordinate sum is −33, the integer identity Σ(q²+q)=0 forces each entry to be 0 or −1. Hence Q is an actual 333 field. Both input lines satisfy
```
Q·F=7+1−7=1,       h_F·Q=22+5−11=16
```
and likewise for G.

**No third eligible direction.** Given Q let S={v:Q(v)=−1}, of size 33. An eligible orientation K has Q·K=1 and |S∩C_K|=h_K·Q=16. Opposite orientations of the same line cannot both be eligible. Suppose three distinct directions F₁,F₂,F₃ were eligible. Their three 16-subsets of S have pair intersections at most five; inclusion–exclusion forces every pair intersection to be five and the triple intersection to vanish, since 3×16−3×5=33. Each pair of whole caps therefore has intersection exactly five and aligned orientation. Write hᵢ=h_{Fᵢ}. The integer field R=h₁+h₂+h₃−Q has charge three and norm squared 3×22+33+6×5−6×16=33, so it too is all zero/minus one. But R·F₁=7+1+1−1=8 is impossible: F₁ has seven sites of each sign. Therefore at most two distinct directions are eligible. A Q in the image determines its unordered pair and Y=h_F+h_G−Q. This proves global injectivity without any nativity, residue, or rank restriction. The inverse-cap ledger already gives n₁+2n₂=2e₂ and e₂+n₁+n₂≤U (one separate unique B-witness per actual type-two edge), so 3e₂≤U+n₂≤U+T₃₃₃.

**The five positive shores.** Write P,M for the positive and negative sites of Y. For p∈P let d_P(p) be its number of positive neighbors and z_F(p),z_G(p) count its neighbors in the respective caps that are not in M. All cap intersections are in M. If i(p) counts its neighbors in the five intersection sites, the two four-neighbor counts give
```
z_F(p)+z_G(p)+i(p)=2−d_P(p)
```
because the equation A Y=−4Y−2·1 gives 6+d_P(p) neighbors in M and every one belongs to a cap. All five intersection sites have no neighbors in M (each lies in both independent caps whose union contains M); the same equation gives exactly two neighbors in P apiece. Thus Σ(z_F+z_G)=2−2e(P). The two positive payer sites of F both lie in F⁺. Their four-neighbor subsets on F⁻ intersect in two sites by the physical Fano-plane incidence table, so the union contains six sites, of which at most five are Y-negative. This demands at least one z_F incidence from these two payer sites. G independently demands at least one z_G. Equality forces e(P)=0 and both cap-zero incidences unique, each sourced by a payer site of its own line.

On translating Y to Y−F one removes those two old positives and adds the two zeros in F⁻. These new positives are nonadjacent to each other by the shore coclique, and to all remaining old positives by the unique-incidence conclusion. The same applies to Y−G. Finally the positive shore of h_F−Y is precisely M outside C_F, contained entirely in C_G, hence independent, and symmetrically for h_G−Y. The two witnesses are distinct by the bijection and are not endpoints of type-two edges by the inverse-cap ledger. The five fields are genuinely distinct.

**Reproduction.** `python3 verify.py` checks the finite set inequalities, charge/norm identities, physical 7-point Fano incidence, unique-direction obstruction, and the edge/witness stock algebra. The reduction from a hypothetical graph to those checks is the proof above.