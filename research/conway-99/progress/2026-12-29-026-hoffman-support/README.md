# How a maximum independent set must meet a genuine 026
Zhang, Yongxian

Let the graph have parameters (99,14,1,2). Let C be any independent 22-set; it need not be original-native or in a common lattice extension with our field. Let f be a genuine neutral 026: it takes +1 on a 13-set P, −1 on a 13-set M and zero elsewhere, and Af=−4f. The two shores have the same number e of internal edges (sum the eigen-equation on either shore), while W is the **sum over both shores** of the numbers of internal wedges, a vertex of internal degree j contributing binom(j,2). Write p=|C∩P|, m=|C∩M|, s=p+m, and d for the sum of the respective internal shore degrees at those s vertices. No transitivity assumption.

**Conclusions.** An e=4 field meets every such C in **at least 3 and at most 10 support vertices**. An e=3 field cannot avoid C, and if C is disjoint from support then **5e+W≤13**. More generally the sharp two-group integer-moment necessary condition below applies for all C and all e. If C sees equally many points of both shores and no genuine 024 exists, it sees at most four per shore; for e=4 only the possibilities (2,2), (3,3), (4,4) survive. These are necessary profiles, not existence assertions.

Each zero vertex has the same number h of neighbors on either shore. Put Q(n,L)=n binom(floor(L/n),2)+(L mod n)floor(L/n), the minimum sum of binomial second moments for n nonnegative integers summing to L. At a signed point of internal degree i its opposite degree is 4+i. Counting P-to-zero edges and common neighbors of pairs of P therefore gives
```
# zeros=73,   Σh=130−4e,   Σbinom(h,2)=78−9e−W.
```
Indeed the positive pairs have 156−e common-neighbor slots, of which the negative shore takes 78+8e plus its internal wedges, and P takes its own wedges. Outside each 22-coclique the 77 external vertices all have four neighbors in C (the degree first and second moments are 308 and 462). On C, the P neighbor total is 4(13−p). Its signed points contribute 4m+d. Thus **L=52−4s−d** is the sum on the 22−s zeros in C, leaving sum 130−4e−L on the 51+s others. In particular
```
Q(22−s,L)+Q(51+s,130−4e−L) ≤ 78−9e−W.
```
For s=0 the two terms are 38 and 27−4e, since e≤4. The old e≤4 ceiling itself also follows directly: Σ binom(h−1,2) =21−5e−W, where this is the integer polynomial (h−1)(h−2)/2, nonnegative also at h=0. If e=4 the latter count is 1−W. For every nonnegative integer h the polynomial dominates both h−2 and 1−h. Summing over the zeros of C, with the whole graph's defect as upper bound, gives
```
7+W ≤ 2s+d,        3s+d ≤31−W.
```
For every internal degree i, i≤1+binom(i,2), hence d≤s+W. The two displayed inequalities imply 3≤s≤10, without case enumeration.

**The balanced endpoint.** If p=m=k, put x equal to the restriction of f to C, zero elsewhere, and put z=3f−(3I−A)x. Then z vanishes on C. Since x sums to zero and A²=12I−A+2J, z is an integral neutral −4 eigenvector. As C is independent, x^T Ax=0 and
```
||z||²=9·26−21||x||²=234−42k.
```
Indeed (3I−A)²=7(3I−A)+2J, and f·(3I−A)x=7||x||². Nonnegativity gives k≤5. If k=5, its norm is 24, and z is a genuine unit 024: any coordinate of magnitude at least two can be made positive by sign; subtraction of the site field d_i=(3I−A)e_i (cost 23, charge 1) then yields a charge −1 label of cost ≤24+23−28=19, below the established cost-21 charge-one minimum. Thus without genuine024, k≤4, and the lower e=4 bound implies k≥2. This statement does not require absence of other types. The cost-21 floor and the fixed-coclique projection were established in [the graph field dictionary](../../unpublished-neighbor-sieve/affine-witness.md) and [the full 22-site fiber](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-22site-fibers.md).

**Reproduction.** `python3 -IB verify.py` checks all signed splits p,m and all integer upper-relaxation budgets e,W,d, in addition to the short proof. It does not assume a particular graph exists. No rank-38 four-family contradiction is asserted.
