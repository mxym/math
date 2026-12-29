# The shortest actual same-positive-pair 226 fiber over a 022 direction

Zhang, Yongxian

Let G be a hypothetical strongly regular (99,14,1,2) graph. A genuine 226 is an integral field b of charge two and norm 26: there are two +1 and twenty-four −1 sites, and (Adj+4I)b=−4·1. For two distinct such fields sharing their **entire positive pair**, let s be half their squared distance, equivalently the number of their private negatives per side. In every rank and palette s≥11. At s=11 their actual difference is an unoriented genuine 022 with both shores independent.

For one fixed unoriented 022 axis X, let m count unordered pairs of actual 226s of this kind differing by ±X. This counts pairs, not fields, and does not hold their positive pair fixed across the fiber. Write F,D,N,L20 for whole-graph counts of unoriented genuine 014 (Fano), ordinary 016, 018, and 020 axes. Then
~~~
m ≤ 38,
24m² − 99m ≤ 44F + 22D,
35m² − 110m ≤ 66F + 44D + 22N,
binom(m,2) ≤ F+D+N+L20.
~~~
An axis with an internal edge contributes zero. At D=0,F≤10 the cap is 6, and at D=0,F≤2 the cap is 4. In particular the **whole-graph number of shortest (s=11) unordered same-positive-pair 226 pairs** is at most 6L22,ind on the L+226 support, where L22,ind counts actual unoriented edgeless-shore 022 axes. Larger-distance pairs are not included. These are necessary physical supply bounds, not a claimed exclusion of that support.

**Private shores and exact deficit.** Write P for the common positives, R for common negatives, and A,B for the two private s-shores. Their signed difference is unit and neutral, with equal internal edge counts e on each shore, and cross degree 4+d(x) at a shore site of internal degree d(x). Outside the shores let k be the common number of neighbors in A and in B. Write W for the total of binom(d(x),2) on the two shores. Counting A-to-exterior edges and common neighbors of pairs in A gives
~~~
sum_ext k = 10s−4e,   sum_ext binom(k,2)=s(s−7)−9e−W.
~~~
Indeed the internal A-middle pairs use W_A, the B middles contribute 6s+8e+W_B, and total supply is s(s−1)−e. The same sum identities give sum_ext binom(k−1,2)=s²−19s+99−5e−W, using the polynomial binomial x(x−1)/2 even for negative x. In the field whose negative shore contains A, every negative site has equally many negative and positive neighbors; sum over A to obtain sum_R k = sum_P k−2e. With Z the exterior complement of P and R, |P|=2 and |R|=24−s, the exact identity is
~~~
(s−9)²−2 = 7e+W
   + sum_P binom(k−2,2) + sum_R binom(k,2) + sum_Z binom(k−1,2).
~~~
Every term on the right is nonnegative. Nonzero neutral norm is at least 14 and [the Fano transverse theorem](https://github.com/mxym/math/commit/e3967acf397abde42eb85f1161c44bf72d200dd2) excludes s=7 for these same-positive-shore 226s. The identity forbids 8,9,10. For 11 it forces e=W=0 and the three exterior sums add to **exactly two**. Thus P has k=1,2,3,4 (1 and 4 cost one unit); R has k=0,1,2 (2 costs one); Z has k=0,1,2,3 (0 and 3 cost one). No other outside role is allowed.

**A common sparse baseline.** Fix one of the two orientations of X once and for all; in every pair take b to have A negative. Let D0 be the entire set of exterior sites with k=0. Set
~~~
w=b+1_A+1_D0 = 1_P+1_(D0 outside R)−1_(R outside D0).
~~~
The added vector is fixed for this X; it need not be an actual field. The map from pairs to w is injective: subtract the fixed baseline and take the other field b±X. Set r2=#(k=2 in R), z3=#(k=3 in Z), h=#(D0 outside R), and p_i=#(k=i in P). The deficit says h=2−p1−p4−r2−z3; the number of ones in R is k(P)−2r2. The outside degree sums at s=11 are 110 and 44, so with n_i the k populations:
~~~
n4=p4,  n3=p3+z3, n2=44−3n3−6n4,
n1=110−2n2−3n3−4n4, n0=11−n3−3n4.
||w||²=15−n0+2h=8+p3+p4−2p1−2r2−z3 ≤10.
~~~
Only P and a different field's bright negatives can oppose. Thus if w_i,w_j have d opposed sites there are at most four. Their difference is an actual neutral integral field, of squared norm ≤20+2d. If d=1 or 2 this is ≤24; a double of either sign translated by the signed station field d_x=(3I−Adj)e_x gives an absolute-charge-one field of norm ≤24+23−28=19, below 21. If d≥3 then the norm is ≤28, and among at least three doubles two have the same sign. Orient these both +2. Subtract their two station fields; the result has charge −2 and norm ≤28+46+2(2−7adj)−56 = 22−14adj. If they are adjacent this is impossible. If nonadjacent, equality is necessary: the resulting charge −2 norm-22 field consists only of +1 or zero (its sum is +22), yet its value at either marked site is 2−3=−1. Hence **no two signs oppose anywhere**. This is a statement about the full fiber at X, not just a previously selected pair.

Two distinct pairs therefore give different w with a signed-unit neutral difference of norm 14,16,18 or 20. If the two positive pairs happen to be the same, the w share their two positives so the squared distance is at most 16; their b fields differ at half-distance at least 11 by the preceding theorem, impossible. For a fixed unoriented secondary short axis Y occurring as w_i−w_j, orient it. In any realization of this orientation, the two endpoints have **fixed coordinates on supp Y**, because the sign at each occupied site is common to all fiber members. Away from supp Y the two endpoints have the same entries and at most (20−14)/2=3 nonzero sites. If another realization of Y existed, its corresponding endpoints would differ on at most 6 exterior sites, with no opposed signs, giving neutral norm at most 6. Hence the realization is unique. This proves the binomial stock bound **within a fixed X**. No uniqueness across different primary X's is asserted.

**Nine finite radius bounds.** Flip each coordinate once, according to the common sign where occupied, to view w as a binary support vector. Pair distances are unchanged. If the sorted k values on P are u,v∈{1,2,3,4}, the program ranges over all r2,z3 consistent with the exact deficit. Its five group weights (k=0 through 4) are
~~~
l = (h, u+v−2r2+p1, r2+p2, p3, p4).
~~~
The first two have different interpretations: h is the number of holes in D0, whereas the k=1 group contains both bright negatives and any bright positives of that degree. For each of the nine physical population candidates n the checker supplies a rational center t, constant on degree groups after the sign flips. Every permitted profile has squared radius no greater than
~~~
rho(n) = max_l sum_i [l_i−2t_i l_i+n_i t_i²] ≤ 75/11.
~~~
This is a rational witness, not an appeal to optimizer convergence. No candidate distribution is presumed to be a graph. Exact rows and the respective integer caps are:
~~~
(n0,n1,n2,n3,n4)   rho                   cap
 5,38,32,0,2        120/19                 10
 6,36,32,2,1        221/36                  8
 7,33,35,1,1        15733/2429             13
 7,34,32,4,0        101/17                  6
 8,30,38,0,1        5053/760               19
 8,31,35,3,0        4747/744               11
 9,28,38,2,0        1920/293               15
10,25,41,1,0        1038/155               23
11,22,44,0,0        75/11                  38
~~~
Sum unordered squared distances. The centroid identity gives an upper bound rho(n)m²; every distinct pair costs at least 14. This yields m≤floor(7/(7−rho)). Relative to cost 18, the only refunds are 4 per actual 014 and 2 per 016. Relative to 20 the only refunds are 6,4,2 respectively for 014,016,018. Each actual axis of the relevant type can be refunded at most once at the fixed X by the uniqueness argument. Substitution of 75/11 proves the stated quadratic inequalities and their integer consequences. Run python3 -IB verify.py for the complete finite arithmetic.
