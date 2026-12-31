# A 026 carrying a mixed 016/018 split: at most five 018 splits, with matching red pairs

Zhang, Yongxian

Let the original station rank be 38 and suppose no genuine 024 is present. Nothing else is assumed absent; in particular genuine 020, 026, 121 and 226 may occur. Fix one orientation of a genuine neutral 026 line h which is the sum of an ordinary 016 and a true 018. Let n be the number of unordered splits of this same oriented h into two true 018s; let b count their pairs with transverse costs (16,30), called red. Then:
* n≤5, and every red vertex has degree at most one.
* If n=5 there are no red pairs. Up to relabeling and interchanging the two daughters independently at each split, all doubled midpoint products off the diagonal are **+3**. In particular there are five genuine 018s with all products +8.
* Globally, writing x₄ for unoriented absolute-product-four mixed 016/018 pairs, a₅ for unoriented absolute-product-five pairs of 018s, T for unoriented genuine 026 axes, and B for the number of physical unoriented (16,26,30) boxes,
~~~
      a₅+3x₄ ≤ 8T,      2B+3x₄ ≤ a₅+3T,      2a₅+B+6x₄ ≤ 16T .
~~~
The last two count each red box at its unique norm-26 axis. These are joint inventories, not a nonexistence proof for rank 38.

**Mixed owner and intersections.** Orient h=a+d with a²=16 and d²=18; then a·h=12. Every x₄ pair has a genuine h by the [mixed angle-four theorem](../2026-12-29-mixed-016-018-angle4-forces-unit026/). For two such decompositions with distinct ordinary parents let c=a·a'. By the [ordinary angle spectrum](../2026-12-28-all-rank-016-product-three-excluded/) and absence of 024 one has |c|≤2: product four would give a true 024. Then h−a−a' has squared norm 10+2c, positive and at most 14. Its only possibility is a Fano at c=2; its product with a would be −6, excluded by the [full mixed Fano class theorem](../2026-12-24-fano-mixed-class-excluded/). Hence x₄ counts different owners. A signed daughter is forced once its line and h are fixed by the positive product with h. The same orientation convention on NN gives a₅=Σn over genuine owners by [genuine angle-five transfer](https://github.com/mxym/math/commit/57fc6cf06ec17515ad3cf1c3b2c071cc56e03244).

For an NN split h=b_i+c_i, the products of a with b_i and c_i sum to 12. Both are at most eight: a mixed ten is excluded by the above Fano-class theorem, a nine would give an ordinary 016 difference at product seven with a, and any larger product violates the nonzero neutral minimum 14. The smaller is thus at least four. Four would make d·b_i or d·c_i equal to nine, impossible by [the rank-free 018 angle-nine exclusion](../2026-12-24-018-A2-twelve-edge-excluded/) (coinciding lines also cannot have product nine). Five gives a neutral difference of norm 24. Every such short difference is unit, as a double shifted by its signed station would give charge of magnitude one and cost ≤19<21. Thus both mixed products are six.

**Four dimensions.** Put u_i=(b_i−c_i)/2. All u_i are orthogonal both to h and a, with squared norms 23/2. On the [nondegenerate six-dimensional residue quotient](../2026-12-20-rank38-337-seven-common-pair.md) the ordinary form has square determinant: the published normalization by two differs by a square determinant in even dimension. The orthogonal basis h, a−(6/13)h of the marked plane has squared lengths 26 and 136/13, respectively 5 and 4 mod seven. The orthogonal complement is therefore nonsingular of dimension four and nonsquare determinant. By the odd finite field classification it can be represented by diag(1,1,1,3). Midpoint residues have norm one there; halves are legitimate modulo seven.

By the [red/blue 026 theorem](../2026-12-31-neutral026-no024-with-red-pair/) the actual values 2u_i·u_j are ±3,±7 for distinct splits; thus their finite products are ±2 or 0. They represent distinct projective points (a repeated line has product ±1). Red edges correspond to zero. Their components are cliques of size at most three. A red triangle switches to all three products negative: if their product were positive, switch until all are +7; then b_i−b_j and b_i−b_k are ordinary norm-16 lines of product eight, impossible.

**All residues and all lifts.** Choose a largest red clique of size c=1,2,3. The c unit, mutually perpendicular representatives have nonsingular identity Gram, so an isometry takes them to the first c standard vectors by Witt extension. All other lines have blue product with every anchor. The checker enumerates all 175 projective norm-one points, taking the sign with the first nonzero entry in {1,2,3}. On the initial 56/26/8 possible points it adds points in order, accepting exactly blue or red pairings, complete red components, and red degree ≤c−1. No bound on the counts of the components is imposed. With c=1 the six-point domain is already empty. With c=2 the only six-point case has red edges; c=3 stops at five.

For orders three through five, each orientation of a red product ±7 is enumerated. A blue product is forced by its residue (finite 5 gives +3 and finite 2 gives −3). Quotient a signed real matrix by every permutation and midpoint sign, by making the first row positive for each permutation; no entry is zero. For each real type form the exact integer field Gram on h,a,b_i. Besides their prescribed pairings the NN block is (13+L_ij)/2, where L_ii=23, L_ij=2u_i·u_j. Signed linear combinations of genuine neutral integer fields are neutral integer fields. Reject on finding one with 0<norm²<14 or norm²=24, or a pair of norm-16 fields whose absolute product is outside {0,1,2,16}. The value 16 allows coincidence of lines. This short search needs to find just **one** forbidden combination, not a full enumeration of short vectors. The survivors are only upper bounds:
~~~
size    signed Gram types   surviving types by number of red edges
3            5              0:2, 1:2
4           13              0:2, 1:4, 2:2
5           13              0:1 (all +3)
~~~
No triple containing two red edges can occur. Every set of at least six containing red includes a five with red; a pure blue six was already excluded. At a mixed owner, n≤5, 2b≤n, 2n+b≤10. At every unmarked owner the cited red/blue theorem gives n≤8, 2b≤n+3, 2n+b≤16. Summing gives all three statements, without treating dormant genuine axes as split.

Replay: `python3 -IB verify.py` (standard library, no downloaded input).
