# A genuine 125 and an orthogonal 022 have at most five common negative sites

Zhang, Yongxian.

Let a be genuine 125, y a genuine 022 with a·y=0, and orient y arbitrarily. Their negative shores have intersection I of size at most five, at all ranks and all palettes. When five are attained, there is an explicit five-token constraint below.

Write D_S=Σ_{s∈S}(3I−A)e_s. If |I|≥3 it is independent by the [three-site negative-intersection lemma](https://github.com/mxym/math/commit/3d2ce621c392e47246540d39a83c8283016c5305): a+y+D_S at three common negative sites has charge 4 and squared norm 56−14e(S)≥44. Choose four of I for S. Then u=a+y+D_S has charge 5 and norm 47+116−96=67. Its whole defect Σ_x u(x)(u(x)+1)/2 equals (67−55)/2=6. At each of the four chosen sites, independence gives u(x)=+1; each remaining common negative has u(x)=−2. Both cost one, so |I|≤6.

If equality six held, no defect remains at any of the 93 sites x outside I, for **every** choice of four sites S. Hence a(x)+y(x)−|N(x)∩S| belongs to {−1,0} for each such S. If d=|N(x)∩I|, the possible intersection sizes range from max(0,d−2) to min(4,d). Their difference is ≤1 only for d=0,1,5,6. At most one site can have d≥5: two such sites would share at least four neighbors in I, violating the maximum codegree two. Thus outside I the number of pairs of I-neighbors, counting multiplicities, is at most 15. In fact it is 30, as each of the 15 independent pairs has two common neighbors, both outside I. This excludes six.

**Endpoint ledger for five.** Put g(k)=k(k+1)/2, h(x)=a(x)+y(x) and d(x)=|N(x)∩I|. Across the five possible I-minus-one four-sets, the four chosen sites plus the remaining common negative consume five tokens each time. Exactly five remain in total, giving the sharp identity
[
 \sum_{x\notin I} [(5-d(x))g(h(x)-d(x))+d(x)g(h(x)-d(x)+1)]=5.
]
In particular, a site with h(x)=−1 and d(x)>0 has d=1 (cost four); at most one such site exists. Similarly a site of degree five, if present, is unique, has h=2, and consumes all five. Then every other site outside I has h=d−1 if 0<d<5. No endpoint existence is asserted.

Reproduce with `python3 -IB verify.py`. This result is not a full palette or graph exclusion.
