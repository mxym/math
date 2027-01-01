# Both ends of the (10,2,8) ordinary edge have load at most nineteen

Zhang, Yongxian

Assume a hypothetical SRG(99,14,1,2) of station 7-rank 38 with **no ordinary light pair** (two ordinary 016 axes sharing a full square with absolute scalar product two). Fix a physical edge pq with exactly ten ordinary axes through it. Suppose exactly two of the ten are peripheral on pq and there are eight different full squares through pq among the ten. Then

    mₚ ≤ 19,      m_q ≤ 19,

where m counts all ordinary axes at the point. The assertion does not require that any other field family be absent. It does not exclude the edge, nor does it apply to all ten-occupant edges.

## The ten axes

Use the [ordinary through-block rules](../2026-12-28-rank38-ordinary-016-cap142/), the [fivefold incidence rule](../2027-01-02-fivefold-ordinary-edge-packing/) and the [signed common-edge test](../2027-01-02-ordinary-coedge-cap-thirteen/). View the ten axes positively at p and negatively at q. At p they use four-tip blocks containing q. Of the other three tips, three are full labels on pq in a central block, two in a peripheral block. The two private tips, one in each peripheral block, are different and occur nowhere else among the ten.

The eight full labels carry eight triples and two pairs. Each pair of labels is used together at most once. Exactly 28−24−2=2 pairs are unused, and they form a matching since the eight labels are drawn from six mate classes. At each vertex the number of selected two-element blocks has the parity of its used degree. The four vertices outside the matching have degree seven, so they exhaust the four ends of those two-element blocks. Thus after renaming we have two disjoint missing pairs on one four-set and a perfect matching of two-element blocks on its complement. The two four-sets have label loads three and four, respectively. The remaining 24 edges decompose into triples. Trying every triangle covering the least currently unused required edge gives eight decompositions.

Replay the [full four-anchor Gram test and 72-station cancellation constraints](../2027-01-02-ordinary-eleven-two-peripheral/) at ten occupants. We use the same C++ kernel with argument 10, not its eleven-axis input list. The cancellation lower bound here is 8·10−72=8; each axis has at most eight cancellations. This leaves 160 labelled Gram matrices. Permute labels within the two load classes, sort the ten blocks and take the least transported Gram word among the permutations minimizing the sorted block list. There are nine representatives, all with the same block list. A Gram word gives the lower triangle of the actual Gram matrix; use 2 on the diagonal modulo seven.

## How far another line can go

In each of the nine cases the Gram matrix has rank six modulo seven. The ten axes thus span the six-dimensional mod-seven form used in the anchor proof. For clarity, if B indexes a basis and M denotes the Gram matrix, let Q be the inverse of M[B,B]. A new line through p, oriented positively there, has a column of products t on B, norm tᵀQt=2 and full product row tᵀQ M[B,:]. The verifier checks the basis reduction and inverse and tries all entries of t in {0,1,2,4,6}.

The new line cannot use q. Let j be the number of tips it shares with one old block. The following are necessary residues of their product:

| j | residues |
|:--|:--|
|0|6,0,1,2|
|1|0,1,2|
|2|4|

A repeated triple is impossible. At two common tips the square is forced and the no-light hypothesis applies. At one common tip the common-edge rule applies. At zero, p is the only common positive, since a second forces shared tips. There is at most one common negative, since two force a square whose two common positives must include p, putting those tips next to p. There are at most two cancellations: two with the same orientation would, after reversing one axis, force a common square and product four with no cancellations, impossible since p would then cancel. This gives the interval [−1,2]. In particular **a further negative agreement remote from p is allowed**, and the residue 2 has not been discarded at j=0.

Use labels 0 through 7 for the full tips, 8 and 9 for the private ones, 10 and 11 for the two remaining exclusive tips, 12 for the mate of q, and 13 for q itself. At the twelve exclusive tips try every perfect matching avoiding pairs within the ten triples of tips other than q. There are eight such matchings. For each matching keep every nonmate four-set avoiding q that passes the product test against all ten old blocks for some one of the nine Gram matrices. A block must have a private pair, so also discard a four-set if every pair has already occurred. Taking the union over Gram matrices only enlarges the options. Each matching leaves 107 possible four-sets; the checker exhibits a permutation carrying that set system and the old used-pair set together to the first representative. It need not identify the old Gram matrices: below we use only these two sets.

## The remaining full-pair budget

Suppose ten additional lines can be selected at p. The original ten use exactly 40 distinct tip pairs: ten through q, and three per block away from q, all different by nonrepetition of triples. The originals have ten private pairs, leaving **30 distinct full pairs**. Any additional block must choose its private pair outside the old used set. Since the whole star has s+2m≤84 and m≥20, there are at most **14 new full pairs** available. The argument is valid on a selection: a pair designated private in the real star stays private and a full one remains full.

For each optional four-set v and each pair j within it not used before, let X(v,j) be the indicator of selecting that additional block with private pair j. Let Y(p) denote use of a new pair p as full on the selected blocks. The following binary relaxation is sufficient:

* At least ten blocks are selected. At most fourteen Y entries are one.
* At p, the private indicators sum to at most 1−Y(p).
* The number of selected blocks using p as full is at most a(p)Y(p). Here a(p) is the smaller of five and the matching number of the complementary pairs v minus p for the optional v containing p. Indeed two chosen complements cannot share a tip, and a full square has at most five occupants.
* For each third tip, the number of these full uses involving that tip is at most Y(p). Finally each triple occurs in at most one selected block.

These give 456 inequalities in 572 block-role and 42 full-pair variables. The certificate is a binary split tree of depth six with 29 leaves. At each split the indexed indicator is fixed to zero in the first child and one in the second. At a leaf take the supplied nonnegative integer combination of upper bounds. Its left side, even minimized independently over the remaining binary variables, exceeds its right side. All 4,914 nonzero coefficients are checked, with minimum margin two. Thus even this relaxation is impossible. Since the choice of endpoint was arbitrary the bound applies at both.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. The only upstream source required is the pinned finite.cpp of the eleven-axis proof; its directory may be specified as `--up PATH`. No optimizer or precomputed graph catalogue is needed for verification.
