# Rank-free isolated-negative keys for the complete genuine 226 family

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), let b be a signed-unit charge-two field of norm 26, so it has two positive vertices P and 24 negatives. Its positive pair is nonadjacent. Its far negatives (seeing neither positive) are exactly the isolated vertices in its negative shore; write F_b for them. If c is the number of negative vertices among the two common neighbors of P, then |F_b|=8+c. All quantities below concern the whole physical graph, not a fixed positive pair, rank, or palette.

**Theorem.** The map b↦F_b is injective, including the c=0 and c=1 cases. Moreover, any nine isolated negatives of a field determine it among *all* genuine 226s, with no other mark. In particular if n_i counts the fields with c=i, there are n_1+10n_2 different physical nine-site keys: all nine for c=1 and all ten ways to mark nine out of ten for c=2. The n_0 complete eight-site keys are distinct among themselves. No claim of disjointness from the **eight**-shadows of the other types or of a tight bound from the total number of independent sets is made.

## Geometry and counting conventions

Use the [positive-pair structure](https://github.com/mxym/math/blob/659ffdf4b32261ba1a2baa1a83e78409fcca55f2/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/u226-positive-pair.md): P={p,q}, the two common neighbors H={h,z} are nonadjacent, and these four sites form an induced square. Its four edge-triangle partners L are distinct and negative; none sees the opposite root of its edge. The ten other neighbors at each corner v form V_v, inducing five mate edges. All four such ten-sets are disjoint, and the remaining W consists of 51 vertices seeing no square corner. Nothing here requires independence of the four leaves when c=0. The equality d_neg−d_P=4b+4 shows that a far negative sees none of the negative support and hence no support at all; a negative site near P has one or two negative neighbors. Each common *zero* hat has four far-negative neighbors. At c=0 the two hats partition F_b into four neighbors each. At c=1 use z for the zero hat: F_b has four sites at V_z and five in W. At c=2 the ten are all in W. For c>0 all such W negatives avoid L; so do all far negatives in any type, because L is negative.

For any independent F⊆F_b write B(F) for the sites outside F with no neighbor in F. It contains precisely the parts of b's support outside F, **plus possibly other sites**. More generally for any second mother containing F among its isolated negatives, its entire residual support also lies in B(F). In a target bin of n available sites receiving m incidences from F, the sum of binomial(degree,2) is at least g(n,m), obtained by balancing the n degrees. The sum of the actual contributions of all target bins is exactly 2 binomial(|F|,2), since F is independent. In the bins below, a zero degree always consumes at least one unit above the bin minimum per such site: for a baseline with mean between a and a+1, use the nonnegative integer defect (d−a)(d−a−1)/2; at integer mean a one can equivalently use (d−a)²/2, whose total is integral. At mean 2 the latter charges a zero two units; at mean between 1 and 2 the former charges one.

For two fields with common isolated F, let k=26−|F|, h' the overlap of their k-element residual supports, and e the number of opposite-sign coincidences. Their half-square-distance is
~~~
s = k−h'+2e,       k−h'≤|B(F)|−k,       0≤e≤4.
~~~
Any e>0 makes a double entry in the neutral difference. At squared norm ≤24 this is impossible: orient a positive double, subtract its station d_v and obtain absolute charge one of norm at most 24+23−28=19, below 21. If e≥3 at least two doubles have the same sign. On orienting these positively, they lie at the two nonadjacent positive roots of one mother. For the neutral difference f subtract their station sum D_P; the new charge is −2, norm 2s+50−56=2s−6, and its value at each selected root is −1. A charge of −2 has sum +22, so norm less than 22 is impossible and norm 22 requires all entries 0,+1. Norm 24 is also empty for either sign, by the [charge-two 24 argument](https://github.com/mxym/math/commit/659ffdf4b32261ba1a2baa1a83e78409fcca55f2). Thus e≥3 is impossible at s≤15.

## The complete nine-set of a c=1 mother

Put F=F_b. Besides F, the 17 occupied sites are P, the negative hat h, L and five negative tips in each of V_p,V_q. A far negative in V_z sees z and its own mate in V_z, and two tips in V_h (it is nonadjacent to h and sees neither P nor L); it sees one tip in each of V_p,V_q in addition to the common neighbor z of itself and the respective positive root. A far negative in W sees two tips in each of the four corner zones. All those contacted tips are zero. Consequently the targets, in the order z, the five zero tips of V_p, the five of V_q, all ten tips of V_h, the six unselected V_z tips, and the other 46 W sites, have this incidence table:
~~~
(n,m) = (1,4), (5,14), (5,14), (10,18), (6,14), (46,62).
min   =    6       13       13        8       10       16.
~~~
The last incidence count follows by subtracting the others from 9·14. The grand minimum 66 leaves six excess among 72 witnesses. Each extra blind site outside the 17 occupied sites costs at least one, hence |B(F)|≤23. Against any other mother containing F, k=17 and s≤6+2e. At e=0 this violates the nonzero neutral minimum 14, and e=1,2 or e≥3 are ruled out by the two corrections above. This also excludes extension to a different c=2 mother.

## The complete eight-set of a c=0 mother

Here F=F_b consists of four neighbors of h in V_h and four of z in V_z. Besides F the field occupies 18 sites: P, L and six negative tips in each of V_p,V_q. In each positive-root zone every one of the four zero tips has precisely two F neighbors: the two blocks of four each induce a bijection onto these four tips by their second common-neighbor labels at the root (a repeated label in a block would supply a third common neighbor with the hat). Each zero hat sees four. Each reverse V_h,V_z has six non-F tips, receiving four mate incidences from the same sides of F and eight from the other sides, by codegree two with the opposite hat. A reverse-zone tip can see at most three of F, since only one mate is possible inside its own V and at most two F-neighbors lie in the other hat's neighborhood. All remaining incidences go to W. Thus
~~~
targets           hats, separately     V_p,V_q zeros      V_h,V_z non-F       W
(n,m)                 2×(1,4)            2×(4,8)             2×(6,12)       (51,64)
minima                    12                 8                    12              13
~~~
The total is 45 versus 56 available, leaving 11. For W the exact excess is the sum of (d−1)(d−2)/2, so a blind costs one and a degree-four site costs three.

If another c=0 mother with this same F uses the same hat pair, their two common neighbors recover P. Its four zero tips in each positive-root V are exactly those seeing F, the others being negative. The remaining negatives are L and F, hence the field is identical. If just one hat were shared, the replacement for the other would have to contain the same complementary four F-neighbors as the old hat, contrary to codegree at most two. Thus two different mothers require two new hats, each seeing four F. They cannot be in the occupied 18, either F block, or the zero tips of a positive-root zone (degree exactly two); in reverse zones its maximum is three. Both new hats consequently belong to W. They use six excess witnesses, leaving at most five more blind sites, since all bins charge each extra blind at least one. This gives |B(F)|≤23 *under the competing-hats hypothesis*. Here k=18 and s≤5+2e. Again e=0 violates the neutral minimum and any e>0 contradicts the translation bounds. There are no different mothers of c=0 with this same F.

## Any nine of ten at c=2

The whole ten-set already gives a [direct graph-theoretic inverse](https://github.com/mxym/math/commit/58f268b89581e256f2eae2c6da5a4bce1783b650). Remove any one far negative t, leaving F of size nine. Besides those nine the residual support consists of the old 16 occupied sites and t itself. Each of the nine F sites sends two edges to each V and six to W. In the positive-root zones only six tips are eligible, in the others ten; in W use the 41 sites outside the original ten (the omitted t is blind). Thus the minima are
~~~
2g(6,18)+2g(10,18)+g(41,54)=36+16+13=65.
~~~
Out of 72 witnesses at most seven are excess, so at most seven further sites are blind and |B(F)|≤24. If another field also contains the nine sites as isolated negatives, then k=17, s≤7+2e. For e=1,2 the neutral norm is at most 22 despite a double. For e≥3 use the two-root correction above, since s≤15. The only possible nonzero difference is consequently an e=0 Fano, s=7, with |B(F)|=24 **and every vertex of B(F) occupied by one or both mothers**: each has 17 residual support sites and the union has 24.

Let D be the exterior 15 blind sites of this Fano. The [Fano geometry](https://github.com/mxym/math/commit/e3967acf397abde42eb85f1161c44bf72d200dd2) gives D independent, and each of the 70 bright exterior sites sees three D points: it sees one site in either chosen Fano shore and four in that shore's union with D, a Hoffman 22-set. All F are in D, since no site of F can see any of the two mothers' supports. As D is independent, D outside F belongs to B(F); by exhaustion of B(F), all 15 D sites are occupied. They are outside the difference support, so all are occupied **in both fields, with identical signs**. The private positives of either mother lie on the Fano and miss D. The pair cannot share both positives by the [common-positive Fano theorem](https://github.com/mxym/math/commit/e3967acf397abde42eb85f1161c44bf72d200dd2). If it shares none, all 15 D are far negatives in both. If its one common positive lies in D the other 14 are far negatives. If that positive is bright, at least 12 of D are far negatives. In all cases this exceeds ten, the maximum possible number in a genuine 226. This eliminates the last possibility, without any palette assumption.

Run python3 -IB verify.py for the integer budgets, deletion bounds and short-difference cases.
