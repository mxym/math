# A forced positive dot-nine pair on the sparse rank-38 face

Zhang, Yongxian · 2026-12-20

This is **conditional** on the native unit-support set being contained in
{(0,18),(0,24),(1,27)}, not just on one member of each of two hitting sets.
Here N_s counts **signed** neutral integral −4 fields of squared norm s.
On this face N16,N20,N26 vanish (the only nonunit contribution to N26
would require the excluded unit type (1,21)); N18,N22 consist of unit fields.
We use the established unit/short-field dictionary for SRG(99,14,1,2)
and the established two-marking-per-seed lemma for N16=N20=0.
These assumptions refer to the actual graph, not a continuously feasible theta vector.

**Scalar budget.** In the native notation W000=1. The nine general short-shell
relations, with the nine unwanted unit types set to zero, imply
3W018−W022−105 = 7W014/2 + W335/2 + (W123−99−7W014)/4.
Each term on the right is nonnegative. Here W018=N18/344 and W022=N22/344.
Consequently, with n=N18 and D=110880−9n,
N22≤3(n−12040), or D+3N22≤2520. Also D≥0 by the two-per-seed bound.
The 24 keys, 9 rows and exact rational multipliers are reproduced
by shortface_verify.py; shortface_extract.py regenerates them from the
published shared-norm-18/rank36_three_types.short_equations routine
(the routine's nine identities precede its rank-specific population test).

**Oriented doubled seeds.** A positive root x and four of its 14 neighbors,
from distinct edges of its seven neighbor pairs, make a seed Q. There are
99·C(7,4)·16=55440 seeds. An 18-field f consists of two independent shores
of 9 points, joined 4-regularly. At each positive root x, f chooses its four
negative neighbors Q. In a seed shared by two different fields f,g, they overlap
in two of the six pair-centers (the unique further common neighbor of each
pair in Q), and each uses four of the six. The remaining four non-root positive
points of each marking have exactly one neighbor in Q. These established
seed rules give f·g=7 or 9. In the latter case, besides x, Q and the two
joint centers, there is exactly one joint positive singleton and one joint
negative away from Q. There is no opposite-sign overlap. Indeed f−g has norm
18 or 22 and is unit on this face.

Call f *near* if each two same-shore points have one or two common neighbors
in the opposite shore. The counts of shore pairs with zero common neighbor
agree on the two shores: the first and second moments of their common neighbor
counts agree by regularity and tr((BBᵀ)²)=tr((BᵀB)²). Any non-near f therefore
has two positive roots whose seed cannot be doubled (the other uncovered
positive point sees no Q). The singleton seed count is at most D: an empty seed
costs two, a singleton one. Hence at most D/2 signed fields are not near.
There are at least 9n−D oriented doubled positive-root incidences and at most
18(D/2) have a non-near endpoint. Thus at least 110880−11D incidences
(x,f,g), **in that order**, have f,g near.

**Fix an oriented difference h=f−g of norm 22.** Its positive and negative
shores of size 11 are independent: an adjacent same-shore pair would give a
forbidden (2,30) unit field by shifting twice (reverse signs if necessary).
Thus it is 4-regular between shores. For each of its 77 zero sites y, put
a(y)=|N(y)∩P_h|=|N(y)∩N_h|. Double counting gives Σa=110 and
ΣC(a,2)=2C(11,2)−11C(4,2)=44; hence Σ(a−1)(a−2)/2=11.
Each a=0 point contributes 1, so at most 11 sites can be x: both f and g have
the same four negative neighbors at x and no positive neighbors there. This
is the first bound, independent of the following per-root count.

**At most seven reconstructions at fixed h,x.** The 84 distance-two points of
x are the unordered pairs of nonmate neighbors of x. The 22 nonzero points
of h give 11 red and 11 blue edges on the 14 neighbors of x; denote their
underlying simple graph by H. At each parent the two color degrees coincide,
say d_i (apply Ah=0). For any qualifying candidate Q, among its six edges two
are red, two blue and the remaining two, J_Q, are the jointly chosen centers.
For fixed Q, (f,g) are uniquely determined: f-positive consists of x, J_Q
and all red edges meeting Q; f-negative consists of Q and all blue edges
avoiding Q; g=f−h. This follows because every private positive of f or g
sees Q, and its private negatives cannot see Q. In particular at each q∈Q,
the four f-positive neighbors are x, its incident J_Q and its incident red
edges, giving d_q=3−deg_J(q)=deg_{H[Q]}(q). There are four internal and
eight leaving edges of H; H[Q] is a square or a triangle with a pendant edge.

For distinct reconstructions Q,R let l=f_Q·f_R. We have f_Q·h=11, hence
f_Q·g_R=l−11. None of these are equal or antipodal (the roots and the
four negative neighbors determine their seed, and all share the positive
root). Their inner product is at most 11 by minimum norm14, and 10 gives the absent norm16. For l=11, the difference is a unit 7+7, 4-regular norm14 field. Every same-side pair then has exactly two common neighbors in the opposite shore, by 7 C(4,2)=2 C(7,2); every exterior point has height at most one. The root x sees 4−r private negative neighbors in f_Q−f_R, so r≥3; r=3 gives l≥14 from the identity below, and r=4 repeats Q. This excludes 11, hence l≤9. Apply the short-field classification also to the sum f_Q+g_R, which has coordinate 2 at the common positive root. Its squared norm is 36+2(l−11). A value at most 24 is impossible because those short fields are unit, and norm 26 is absent on this face. Thus l≥7. The value 8 would give a norm-20 difference f_Q−f_R, also absent. Hence l∈{7,9}.

For I=Q∩R, r=|I|, direct counting gives
l=r+C(r,2)+2 Σ_{i∈I}d_i−2e_H(I)+e_H(Q\R,R\Q).
For clarity, the red edges meeting both and the blue edges avoiding both
together contribute (number of H edges meeting both) minus one:
each R has six red edges meeting it and six blue ones meeting it, whereas
there are eleven blue edges in total. The shared root cancels the minus one,
and the shared zero centers number C(r,2)−e_H(I).
If r=3 then Σd_i−e_H(I)=4 (all four edges of H[Q] meet I), impossible.
If r=0 and l=9, the norm18 difference f_Q−f_R at its zero x would have four
positive and four negative neighbors, contrary to height≤3. Thus disjoint
candidates require l=7.

Fix one Q0, order the masks of its incident 8 edges going outside its four
points (columns on 10 freely permutable points). This gives 139 square and
85 paw patterns without any assumptions about unfilled outside adjacencies,
mate pairs, or red/blue labeling. For each other R of overlap at most two,
try every unknown outside-outside edge within R; require four edges in R,
internal degrees agreeing with d where known, and the above l test against
Q0. For two such partial R check all required present/absent bits and d's
are consistent and their l interval includes an allowed value (unknown
cross-edges are considered free). Every true simultaneous family gives a
clique in this superset and contains Q0. The two independent implementations
give for family upper bounds 1 through 7 the histogram
[1,2,38,102,47,30,4]; no larger value. See verify_difference77.py
(standard Python) or c++ -O3 -std=c++20 difference_bound.cpp -o mult && ./mult.

**Global consequence.** An oriented h contributes at most 11·7=77 ordered
incidences. Changing h to −h reverses the order and is already counted by
N22. Hence the number of ordered dot-nine near-to-near positive-root
incidences is at least
110880−11D−77N22 ≥ 46200+(44/3)D ≥ 46200.
One cannot simply subtract N22 from the number of doubled seeds.

The [replay pack](replay.tar.gz) has SHA-256 `bc578d0ef91f8eb1079576d6a9e8ec9eb7e919f7efdf8c8c84949b60bd4a0cd7`. Reference for the [native coordinates](../../unpublished-neighbor-sieve/shared-norm-18/original_site_populations.py): the global two- and three-site
certificate may alternatively be used for n≥12040, but is not required here.
