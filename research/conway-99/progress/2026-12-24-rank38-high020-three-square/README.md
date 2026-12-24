# Three-square high-four 020 roots cannot admit an outside 016 split

Zhang, Yongxian

This strengthens the [double-axis bound](https://github.com/mxym/math/commit/8ce1eb440e4c6249ee1e39c170a3395c3052e4e9). All root geometry is rank-free; the rational ledger at the end is specific to rank 38. A split is of a fixed orientation D=f+g into two genuine 016 fields. A paid/unanchored root means the selected L28 receipt as in the preceding paper. In the physical mother theorem it suffices to assume that p is *outside both* f and g.

At a height-four 020 root p, the seven neighbor pairs are matched. Write the four positive parents as Q=(q0,q1,q2,q3) and the four negative mates as M=(m0,m1,m2,m3). The 12 outer 020 sites are the six positive pairs (mi,mj) and six negative pairs (qi,qj). Every point in a shore has four opposite-020 neighbors, so its six-by-six unknown far/far cross matrix F has row and column degree two. All sites in each shore are independent. The two true 016 sources at an outside root use two entire axes each, by the [real 020 type-one exclusion](https://github.com/mxym/math/commit/8ce1eb440e4c6249ee1e39c170a3395c3052e4e9). In a prescribed half-partition label its axes 01 versus 23. On each remote shore f uses the inner pair 01, never 23, and two of the four mixed pairs. Two different splits in the same partition must use complementary subsets of those four, independently on each shore. These are necessary, never treated as sufficient.

Every six-by-six 2-regular bipartite graph is the union of two disjoint perfect matchings (alternate around each component). The verifier exhausts the 67,950 different matrices, discarding any where an outer vertex and the near mate of one of its two parents already have too many common neighbors; concretely, for a remote row ij, its two opposite neighbors cannot both contain index i or both contain index j (such a near *same*-polarity vertex has its mate as one common neighbor with this remote row). Two rows ij,kl also have their prescribed |{i,j}∩{k,l}| near common neighbors, plus the intersection of their two cross rows. Impose the same conditions on columns. The 998 remaining labelled matrices give 56 orbits under simultaneous S4 of the four matching axes, not arbitrary permutations of six rows. 

For each candidate f,g front in the preceding certificate, take all actual C8 support matrices agreeing on the six common canceled sites J (three of each sign). Test their compatible embeddings as there, preserve both orders of the axes in each half, and supply each F agreeing with both private cross submatrices. On the 33 sites p, its 14 neighbors, all 12 remote sites of D, and all six sites J, **every** edge is now known: pairs with a near site have their fixed parent incidences; within support(D) the two shores and F prescribe everything; and every J site belongs to both sources, so all its incidences to support(D) or J are specified. Discard inconsistent edges, any violated host 1/2 common-neighbor upper bound and any violation of either exact spectral condition A+4I ≥ 0 and 27I−9A+J ≥ 0 on this principal submatrix (positive semidefinite). These follow from the SRG spectrum on the constant vector and its orthogonal complement. The verifier uses integer symmetric Schur reduction: eliminate a positive pivot by fraction-free elimination, reject a negative pivot or a zero pivot with a nonzero trailing row, skip an entirely zero trailing row. No numerical spectrum is used.

Collect all feasible simultaneous choices of the two three-of-six subsets by the *actual F*. Across its three half-partitions, a nonempty front without a complement contributes at most one split, one with a complement at most two. Of the 56 F orbits the numbers at these upper capacities are
```
0:46,  1:6,  2:2,  3:1,  4:0,  5:0,  6:1 .
```
The single last F just has three K2,2 blocks: a row for any pair ij meets the column for the same pair and the one for its complementary pair. This three-square matrix is invariant under all four-axis permutations.

**Every split on the three-square matrix is itself impossible.** For the prescribed near halves 01 and 23, normalize all four permutations within the two halves and all 48 signed permutations of the three inactive axes. Sorting canonical (complete f signs, all far/far edges on the 33 sites) gives 28 actual candidate mother orbits; the fixed F and sign of f recover g. For any missing far site x its two parent neighbors i,j are known and comprise a different nonmatched near pair. There are 66 such sites. Candidates for its neighbors among the 33 are obtained by allowing every subset of the 18 remote sites in this mother and its fixed parents i,j. Each of f,g and D vanishes at x. Thus each of their two signed shores has the same neighbor count there, at most two: this is the 016 height bound, and the 020 bound on every other outside zero when p already has height four (see preceding paper). The candidate must obey the physical 1/2 common-neighbor upper bound between x and each mother site s, applied to the already fixed mother adjacency and its neighbor subset. A pair in the mother with no residual common neighbor cannot occur in a column. No conceivable extension has been discarded.

A mother site i has residual degree 14−deg_mother(i); two different sites i,j have residual common-neighbor number 2−Aij−|N_mother(i)∩N_mother(j)|. Write these 561 entries as b, diagonals included. A candidate column for x has pair incidences c_x (including diagonal); an extension would choose exactly one column per parent class x and sum all 66 to b. In each of the 28 cases the verifier supplies a sparse signed integer row w, and checks
```
w·b < sum over x  min(w·c_x).
```
No optimizer or graph search is needed to replay the strict inequality. All 28 have positive margins: 26 margins one, two margins two. Each case has 2,200 to 2,421 total possible columns. Thus the three-square F admits no outside split at all.

Consequently any actual paid L28 direction has at most **three** 016 splits (not six); this uses no absence of 018, 020, or 026. In the existing high-four stock row of [the unrestricted two-partner ledger](https://github.com/mxym/math/commit/a329cef8932b077f4d8756fdfbe796b0377eb45a), replace the capacity of a paid 020 direction by three, leaving ordinary 020 capacities untouched. The companion certificate checks the exact 140-coordinate plane 
```
T*+(498134/62737)N018 ≥ 50492042/1459,
T*=2(8N016+9N018+N026+B)−110880−L28−L27.
```
In particular there are at least **34,608** actual E26-or-M receipts on the full no018/no026 face, with 020 allowed. This is still a demand, not a supply contradiction.


Independent cold replay: `python -I verify-census.py`, `python -I verify-columns.py`, and `python -I verify-140.py DIR` using the pinned atlas/unres. All three passed: the exact capacity histogram, all 28 three-square mother orbits with margins 26×1 and 2×2, and the complete 140-coordinate price. Exit 0.
