# Double-ended 337s with one and the same 026 anchor: an all-graph ticket at both relative signs

Zhang, Yongxian

This is for the actual four-family excess account, not the separate 016/020 excess-over-two account. At each anchored real slot fix **one** eligible oriented neutral representative once for all. A 337 with both ends representing the same *unoriented* line is counted just once in this note. By the [016/018 exclusion](../2026-12-23-four-color-no-same-neutral-line-016-018.md) its anchor must be a genuine unit 026. No assumption on rank, on absence of a marker or on other anchors is made. These are upper prices, not a proof that such 026s are impossible.

Let the 337 be b, with positively valued nonadjacent roots p,q and two common neighbors (the hats). At p orient the unit 026 u positively. Its four neighbors Q of value −1 are independent, and all other neighbors of p have u=0; b is zero on Q and −1 on the other ten. Analogous facts hold at q after orienting positively there. Set d_i=(3I−A)e_i and D_Q=Σd_x. The identities d_i·v=7v_i+2c for charge c, d_i²=23 and d_i·d_j=2−7A_ij (distinct i,j) fix all normalizations. An integer charge-c field sums to −11c. With b or u at the ends, record the physical mate set of Q in the neighborhood matching of p.

**Unlike signs.** Write u(q)=−1 and d=b·u. Both hats have u=0 and b=−1: each has to be either the opposite sign to both roots, or zero at both, and only the latter is possible. In particular q has no neighbor in Q. For the complementary mixed ticket
~~~
K=u−b+d_p+D_Q,   K²=46−2d,   K(q)=−2,
W=K+d_q,         W²=49−2d.
~~~
Here K has charge 2 and equals −1 at p, +1 on Q, −1 on its four mates and 0 on the other six neighbors. Indeed D_Q is 3 on Q, −1 on its mates, −4 at p. At q it vanishes. The norm expansion uses D_Q²=116, d_p·D_Q=−20, u·D_Q=−28, b·D_Q=24. W has charge 3; its value at q and all four Q sites is +1. On N(p) its only positive sites are still exactly Q because no hat lies in Q. The five specified positives are independent. Hence its norm is at least 33+2·5=43; exchanging ends replaces d by −d and proves |b·u|≤3.

Choose the real end with d≥0 (break a zero tie by a fixed vertex order). Thus one b issues exactly one W. Put j=number of sites of strictly positive W; by the integer mass bound, 5≤j≤8−d. For fixed W each candidate p specifies a four-set in its support of size j, with at most two common elements for any two p: any two graph vertices have at most two common neighbors. Two different roots cannot issue the same four-set. For j=5 the maximum is one; for j=6 the complementary pairs must be disjoint (at most three); for j=7 the complementary triples meet in at most one (at most 21/3=7); at j=8 each triple lies in at most one four-set (at most 56/4=14). Each p fixes Q=N(p)∩{W>0} and the frozen representative u. The vector u+d_p+D_Q−W then equals b−d_q, with a unique −2 at q and all other values ≥−1. Thus p uniquely recovers b. In particular
~~~
number with opposite anchors ≤ U343* + 3 R345 + 7 R347 + 14 R349.
~~~
R3k counts *actual integral signed* charge-3 fields of norm k, not just unit fields, and the coefficient can instead be applied at the physical positive-site count j. U343* counts only genuine units with five independent positives, four adjacent to an actual negative p, with its remaining fifth positive q not adjacent to p. In the extremal case W is unit since norm equals 33+10; q's hats cannot be mates of Q because W would have a −2 at such a hat. The five positive sites determine p (two candidate four-sets in five meet in at least three) and q without any orientation multipliers.

**Like signs.** Now u(q)=+1. A hat is either u=0,b=−1 or u=−1,b=0; there are at most one of the latter by the [true 026/337 transport](../2026-12-20-unit-26-37-transport.md). Such a bad b individually corresponds under that theorem to the marked, real 026 path at (p,hat,q), on a different unoriented line from the anchor (the path endpoints have internal edges, the anchor's roots do not). Do not add a second bad-field stock to this one. All b-negative sites in the support of u are far from both roots. Write t and l for their counts in the positive and negative u shores, h=t−l. Then d=2−h and
~~~
X=b+u−d_p−d_q,   charge(X)=1,   X²=37−2h.
~~~
The p,q entries of X are −1, both hats are +1, all the 24 other neighbors are zero. Far from the two roots, X=b+u. So all its positives are units (exactly 13−t of them: the hats and the other 11−t far u-positives missing the b negatives); the only doubles are the l negative doubles. In particular X is not assumed to be unit. Given (u,X) the negative doubles of X−u=b−d_p−d_q are precisely p,q, which recovers b.

Each of the l far negatives in u's negative shore sees a root-zero somewhere: otherwise its two common neighbors with each root are b-negative, and its b-negative degree is exactly two, forcing those same two neighbors to have three common neighbors p,q and this site. Every such incidence uses a distinct internal edge of u's negative shore, since the far and near endpoints are disjoint. Thus l≤e≤4; h≥−4, and h≤8 by the charge-one minimum 21 (see the [short-shell cost bounds](../../unpublished-neighbor-sieve/short-shell-moments.md)). The possible X costs here are odd from 21 to 45.

At a fixed h, bin actual b by (X, unordered two hats). The hat pair recovers the two roots as its only two common neighbors. For a given X count any potential bin using a pair of positive unit sites with two common neighbors of value −1 whose remaining 12 neighbor values are zero. A negative site has only one pair of positive neighbors when it qualifies; hence the number of physical bins per X is ≤ half the number of such qualifying negative sites, rounded down. There is no factor for root or hat ordering.

Write N_h for the number of these bins *available*, and A_h for the number of actual like-sign fields at this h. Distinct b,b′ in one bin have anchors u,u′ in the same positive-root orientation, and u−u′=b′−b is a signed-unit neutral switch because the b positives are identical. Therefore the neutral anchors never have opposite signs at any shared support site. Every split shares the following fixed sites and signs: p,q and all positives of X other than the hats have u=+1; its l negative doubles have u=−1. That yields at least 13−t+l common sites. Consequently the actual co-positive half-distance r=26−u·u′ satisfies
~~~
r ≤ 13+h = (63−X²)/2 ≤ 21.
~~~
Moreover b and b′ share **neither** actual slot: sharing a slot would give them the identical frozen 026 representative there, hence identical oriented u and then b=b′. From each nonempty bin select one b and pair all other members to it. These pairs are all distinct (a b has exactly one bin). They have equal positive pair and no common slot. In particular the total at issue at h is ≥ max(0,A_h−N_h), and for any cutoff k the union over h with 13+h≤k is charged at most once to the measured co-positive, no-common-slot stock of radii ≤k. These receipts are *not* the shared-slot short pairs of the previously published cross-root basis. The separation is true even for bins at different costs.

**Combination with actual R−B.** Write C=R−B−R_N+T_tree+b_0 as in the [cross-root surplus basis](../2026-12-24-cross-root-basis-surplus.md). Each b here belongs to C: an edge between two anchor vertices is never a reserved forest parent of a nonanchor. Set O=number of opposite double-026 fields, A=Σ A_h. For actual selected keys, E and J denote the short and long payments at nonanchors; M_other includes all selected anchored payments except the two for each of these same-line central fields. Then
~~~
2 C = E+J+M_other+2 O+2 A,
O ≤ U343*+3R345+7R347+14R349,
Σ_{h:13+h≤k} max(0,A_h−N_h) ≤ E_no-common-slot,co-positive,≤k .
~~~
Thus these are alternative joint upper receipts for the genuinely repeated-line part of M; they are not an extra free term in the lower demand. One can keep the h bins or take k=21 and replace A by ΣN_h+E_no-common-slot,co-positive,≤21. The data do not imply a rank-wide contradiction.

For the neutral-only term in the same four-family ledger (no pruned/retained switch in mid-formula), let P26 count retained 026 record appearances, n the number of underlying true 018 lines, O18 their occupied slots for the full 018 set, and a_i the 018 angle-i pair counts under the linked [same-slot 018 contact convention](../2026-12-24-rank38-six018-slot-determinant.md). For the unpruned neutral ledger, 016 slots are unique and disjoint from 018 slots. Consequently R_N≤P26+min(18n−O18,C018), with the [new blind-charge theorem](https://github.com/mxym/math/commit/4a4e8f4cca345aba9a68040726cc1d07a6fb0797) giving C018≤a7+2a10+min(2a8,K,a8+L), K=333L0+128L1, L=20L0+4L1 for the indicated independent/one-edge genuine 020 lines. Relative to just the old min(2a8,K) the exact drop in this *angular upper bound* is max(0,min(a8−L,K−a8−L)); it vanishes if 018 is absent and need not reduce the ultimate minimum. No achieved global population values are assumed.

Independent exact arithmetic replay checked the three orientation/hat cases, all Gram norm formulas, signed mass bounds, the four-set packing capacities 1/3/7/14, and the neutral-ledger cut. The reconstruction and no-common-slot arguments were independently checked. The joint prices constrain selected physical same-line central receipts; they are not a claim that such double-ended fields are impossible.
