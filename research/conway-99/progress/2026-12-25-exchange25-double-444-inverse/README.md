# A physical pair of 444 sets pays at most three double exchange-25 supports (or one at intersection 22)

Zhang, Yongxian

Let U range over **distinct unsigned** fifty-site supports of actual co-positive exchange-25 pairs, with **two distinct positive pairs** on U. The [unrestricted two-pair theorem](https://github.com/mxym/math/commit/fcb0e7315d2aa20449a4742b74b47ba4cfc099c7) makes these its only positive pairs. The attached two genuine 444 sets are different, have intersection 26 (a green 016 link) or 22 (a red 018 link or a square). Across the entire graph a fixed pair at intersection 26 is attached to **at most three** such distinct U; a fixed pair at intersection 22 to **at most one**. No rank, missing-marker, pruning, upper bound on the number of signings, or factor counting roots in every shell is used. In particular the number of double unsigned supports is at most 3 times the number of actual unordered 444 pairs meeting in 26 plus the number of actual unordered 444 pairs meeting in 22. Counting distinct signing lines would be different.

Write Q for a 0/1 genuine 444 support, a 44-set obeying A Q=8·1−4Q, and D=3I−A with D²=21I−7A+2J. For endpoints b,b' of an exchange at P, Q=D1_P−b−b' is the genuine support of the [physical 337/444 flag](https://github.com/mxym/math/commit/4b1f979ce36bea1038c8a752f8a3e2d20eead2fc). Since b+b'=2·1_P−2·1_C−1_U, we have 1_U=Q+(I+A)1_P modulo two. Thus fixed actual Q,P already determine U. On a double U choose consistently oriented endpoints and put x=1_P−1_R, f=b_P−b_R, g=Q_P−Q_R=Dx−2f. This formula is independent of the chosen common signing. The [physical two-pair classification](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md) has the following three cases.

| type | Dx squared | Dx·f | f squared | g squared |
|---|---:|---:|---:|---:|
| anticomplete, green | 84 | 28 | 16 | 36 |
| anticomplete, red | 84 | 28 | 18 | 44 |
| two pairs linked as a square | 140 | 56 | 32 | 44 |

Indeed f is neutral and Dx·f=7x·f. At the roots f equals x in the independent cases and 2x in the square; Dx equals 3x or 5x there. Hence in each case g equals x on the four roots S and distinguishes P from R. The table gives |Q_P intersect Q_R|=44−g²/2 and g is unit as a difference of sets.

### Equality in a parity minimum

Fix the two ordered sets and let G be the **unsigned** support of g (G is also used below for its indicator). For every associated four-root set S, (I+A)1_S is congruent to G mod 2. Distinct U give distinct S because S together with g fixes P and R, and Q_P,P fix U. For two distinct S,S' their symmetric difference L is nonempty and (I+A)1_L is even. Every v in L therefore has an odd number d of neighbors in L. Each of its 14−d exterior neighbors needs a second neighbor in L; all other members of L together have just 2(|L|−1)−d common-neighbor incidences with v. Thus |L|≥8. Equality is forced since each root set has size four: S,S' are disjoint and the exterior demand exhausts the common-neighbor incidences. Each interior neighbor of v has no L-neighbor besides v. Every vertex of L has odd internal degree, so L induces a perfect matching. A square root group cannot have another record. Otherwise S,S' are independent and are linked by a perfect matching.

The SRG identity gives (I+A)²=13I+A+2J. The inner product of the two nonnegative integral closed-neighborhood vectors on S,S' is therefore 4+32=36. On G both vectors are odd and positive. Thus if |G|=44 there cannot be two records. In the remaining |G|=36 case, if there are at least two records then on each site of G every closed-neighborhood vector is exactly one, and off G two different ones have disjoint support. For independent S the total number of open incidences is 56 and the six nonadjacent root pairs have exactly 12 common-neighbor incidences. The 32 sites of G outside S each have one neighbor in S; off G all incidences are even. It follows that twelve off-G sites each have two S-neighbors, and no other off-G site meets S (24 remaining incidences, 12 pairs). Thus

    (I+A)1_(S_i) = G + 2·1_(T_i),   |T_i|=12,

with the T_i pairwise disjoint outside G. Exactly four T_i sites are in both 444 sets: (I+A)Q_P=8·1−3Q_P gives scalar product 26 at S_i, and the 18 sites of G inside Q_P contribute 18. The other eight T_i sites are outside both 444s, a set of size 37. There are at most four records at this point.

### Root signs and the fourth-record obstruction

Write x_i for the sign of g on S_i, zero elsewhere. At a point of G outside S_i its unique S_i neighbor is t. From 2f_i=Dx_i−g we see that f_i=−g at this point exactly when t has the same g sign, and otherwise f_i=0. Write L_i for the former sites. On S_i, f_i=g. Off G the support of f_i is contained in T_i; its four nonzeros there are the two caps of P_i and two of R_i: a T_i site sees exactly two S_i roots, and Dx_i is nonzero exactly if they have the same sign. All four caps are distinct by the absence of triple/quadruple hits. Hence |L_i|=16−4−4=8.

In the perfect matching between S_i and S_j let t count same-sign edges; t=0,2 or 4 and s=x_i^t A x_j=2t−4. Since 2(f_i−f_j)=D(x_i−x_j), D² gives squared difference 42+7s/2. The corresponding products f_i·f_j are 2,−5,−12. Off G they do not overlap. On G opposite signs in the two fields occur only at the endpoints of the t same-sign matching edges; thus f_i·f_j≥−2t, excluding both t=2 and t=4. Every matching therefore switches g sign. The real product 2 now says |L_i intersect L_j|=2, with identical f colors there. All L_i miss all root groups.

Applying A to G+2T_i=(I+A)S_i gives

    d_G(v)+2 d_T_i(v) = 8+12·1_(S_i)(v).

With at least two groups, every v lies outside at least one, hence d_G(v)≤8. As g is a genuine neutral eigenfield, at any signed v the number of neighbors with opposite g sign exceeds those with the same g sign by four. Choose v in L_i intersect L_j. Its two distinct same-sign root neighbors force d_G(v)≥8, hence equality; it misses T_i and T_j. In f_i this signed site must have four neighbors with the opposite f_i sign. Exactly one of these is in S_i, and none is in T_i, so three are in L_i with g sign opposite to v. The same holds for j. Only one other common L-site is even available since their two-site intersection already includes v. This forces at least **five** neighbors in G outside all root groups. But v also has one neighbor in each S group. Four groups would require at least nine G-neighbors, contradicting d_G(v)=8. This proves the advertised cap three. At three records each pair's two common L-sites are necessarily opposite in g and adjacent, since the two required triples then have only five places.

These are inverse counts of actual unsigned supports for an actual 444 pair, not estimates for the number of 444 pairs themselves. No graph realizing the three-record equality is supplied. Run `python3 -B verify.py` for the supplementary exact arithmetic; the geometric arguments above provide the covering proof.
