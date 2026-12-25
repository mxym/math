# Global charging of green / co-parent 036 overlaps to actual 018s

Zhang, Yongxian

This removes the restriction to the rank-38 seven-family palette in the [previous disjointness theorem](https://github.com/mxym/math/commit/77881cac3dbe68e96f4f19296a3e9c0c09199da2). At every rank, each overlap receipt between a green 036 and a pair of 016 parents of a common 032 produces an actual signed-unit 018. A single unoriented 018 pays for at most four receipts if its two shores are independent, and at most two otherwise. In particular, the two 036 inventories are **entirely disjoint on both large branches without true 018**, whether or not a true 026 occurs.

Write D for the true 016 line count, U for the true 036 line count, P for the sum of binom(m_g,2) over generating-032 fibers, and L0,L1 for the actual unoriented 018 populations with zero or one edge on each shore. Then

    P <= 9(U−20D) + 4L0 + 2L1.

Here 20D is a population of distinct physical green 036 lines. The coefficient nine on the other 036 lines is the previous [global matching inverse](https://github.com/mxym/math/commit/f687988a00f9759e645cbae65b32e472bd38586f). On the seven-family face the sharper separately proved coefficient four remains available. No whole branch of the Conway problem is excluded by this inequality.

## The overlap core

Use D0=3I−A and orient a common receipt a as

    a=D0 v−2b=f+h−g.

The [green construction](https://github.com/mxym/math/commit/56e2de3f7d914fa33ff2618896f8f0e50a29b1a0) specifies the green source b, four independent roots with signed indicator v (two positive and two negative), and four hats. On the 16-site b core, a=b on the roots, zero on the hats and −b on the other eight sites. Each green line has only one source/root choice, up to simultaneous sign. The two parents f,h agree wherever they meet a, and each has product ten with it; b has product −4. The three sources are distinct, lie in the same oriented residue class, and have ordinary products two by the [all-rank exclusion of angle five](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513). The [common-032 parent theorem](https://github.com/mxym/math/commit/524ff9eb401d09047d6a16c640b4b41c0a1e8749) gives exactly one positive and one negative site common to f,h, never opposing, both selected in g. It does not assert that b is a parent at g.

The full, explicitly labelled 16-site calculation below proves that b,f,h all share the same positive green root p and negative green root n; **every pair intersects only in p,n**. No absence of 018, shell assumption, or restriction on the ranks or candidate graphs is supplied to this calculation.

1. Fix the oriented [canonical 016 deck](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701) for b. Let A,O be its sites at which f agrees or disagrees. Then |A|=2+|O|. The identity f·v=2, obtained by taking the product with a and using D0f=7f, implies that exactly two roots are in A and none is in O. The other agreements must be hats since f never opposes a. Thus |O|≤4. Generate all such subsets for all twenty root choices; all orientations and all labels of b's two shores are included.
2. Embed A union O as an induced sign-preserving intersection in a second copy of the canonical deck for f. Both same-sign f shores are independent. Every same-sign f pair already has at least one common neighbor in the f core. For embedded pairs, count their common neighbors in each whole core, subtracting the common-core contribution once. This cannot exceed one for adjacent or two for nonadjacent pairs. These are only necessary conditions and discard no true gluing. Both of f's canonical half-decks for the choice g are tried. Write x for f on the selected sites and zero elsewhere, so D0x=g+3f. Since b·g=b·(f+h−a)=8, we have b·x=2. On the intersection, g=f on the selected sites and zero otherwise. There h=a+g−f must take compatible unit values, agreeing where it meets either f or a; at most one shared positive and one shared negative are possible. There are 568 resulting root/projection records on the labelled b core: 80,384,104 for zero, one, two oppositions respectively; none for three or four.
3. Try every pair **with replacement** of projection records at the same four green roots. This is important because genuinely different parents may have precisely the same projection onto b. Enforce the common one-positive/one-negative intersection bound and the selection signs; 2,816 pairs remain. On the full b core g=f+h−a must agree with both specified selections and be signed-unit: 272 pairs remain. Finally, at a selected g site the actual g neighborhood is of opposite sign; at a g site outside a parent there is exactly one positive and one negative neighbor in that parent, the opposite-g-sign one selected and the same-sign one unselected. These are the exact established [local parent rules](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701); only the neighbors already seen in the b core are used. The 80 surviving labelled pairs all have zero oppositions and identical projection with just one positive and one negative green root. The 80 are necessary local records, not constructed graphs.

## The actual 018 and its inverse

Put S=b+f+h and w=S−D0(e_p−e_n). The roots p,n are nonadjacent. Thus S²=60, D0(e_p−e_n)²=42 and S·D0(e_p−e_n)=42, so w²=18. The roots cancel. At every other site the three sources are disjoint, and the adjustment is +1 for seeing p, −1 for seeing n. Any p neighbor cannot be positive in a source and any n neighbor cannot be negative. Thus w is an actual signed-unit 018.

Both p and n are **blind** to the support of w. Each source provides four negative neighbors of p, and the three four-sets are disjoint because the only common negative n is not adjacent to p. Its two common neighbors with n lie in none of the three cores: a bipartite 016 core has no common neighbor of a positive point and a negative point. These exactly account for all 14 neighbors of p. At the twelve negative sites the +1 adjustment cancels; at the two shared neighbors the two adjustments cancel. The argument at n is the sign reversal.

Fix one orientation of w. This fixes the common oriented source residue since [w]=3[b] and the station quotient has exponent seven. For any rooted ordered pair (p,n), S=w+D0(e_p−e_n) determines its three sources uniquely: the product of S with a source in this residue class is 20 for a member, six otherwise. For any two possible source triples having j members in common the squared difference of their sums is 84−28j, since the coherent source Gram is 14I+2J.

All possible ordered root pairs at this w form a matching of blind vertices, even after forgetting directions. Indeed:
* If two different pairs share the positive endpoint, the squared difference is 42 if the two different negative endpoints are nonadjacent and 56 if they are adjacent. The former is not 84−28j; the latter forces j=1. But the shared source would have both adjacent vertices on its independent negative shore. The same argument excludes a common negative endpoint.
* If two pairs share one endpoint in opposite roles, their difference is D0 applied to a vector with coefficients 2,−1,−1 up to sign. The doubled station is nonadjacent to both of the others. Its squared norm is 126 or 112, exceeding 84. Reversing the same unordered pair would give 168, likewise impossible.

A fixed triple and its roots pay for at most **one** overlap receipt. For a fixed choice of the green source, the other two sources share at most one designated 032 g, which determines a; green construction injectivity then fixes v. If two distinct green roles i,j were possible, let g_i and g_j denote their common 032s. The third source k is a parent of both. If g_i and g_j are distinct, their orientations here are the designated orientations at k and g_i+g_j=f_k. But each has product eight with source f_i: for g_i by the green-source equality above, for g_j by parenthood. This would give f_i·f_k=16 instead of two. If g_i=g_j, subtract D0 v_i=S+f_i−g_i and its j counterpart. Then D0(v_i−v_j)=f_i−f_j of square 28. The two v's share exactly the roots p,n with the same signs and their other sites are disjoint. Their difference has two positive and two negative entries, ordinary square four, and adjacency quadratic form at most four (at most two same-sign unordered edges). Consequently its D0-image has square at least 21·4−7·4=56, also impossible.

Finally, let an actual 018 have e internal edges on either sign shore of nine (the two edge counts agree by the eigenfield equation), and let k_y count neighbors on one shore at a zero y, the same on either shore. With W the sum of binom(d,2) for all induced degrees d on its two signed shores, elementary edge/neighbor counting gives

    sum_zero k_y = 90−4e,
    sum_zero binom(k_y,2) = 18−9e−W,
    sum_zero (k_y−1)(k_y−2)/2 = 9−5e−W.

For the second identity, the 36 same-shore pairs have 72−e total common neighbors counted with multiplicity; internal contributions are binom(d,2) on that shore and binom(4+d,2) on the opposite one. Here there are 81 zeros. The last sum is nonnegative and includes one at each blind site. Therefore e=0 or 1 and the blind count is at most 9 or 4 respectively. The physical root-pair matching then has size at most 4 or 2, as claimed.

Run `python3 -B verify.py` (Python 3.10+, standard library only). It performs the complete labelled check with no group-quotient, numerical solver, external data or timeout. This is an inventory constraint, not a resolution of the full graph problem.
