# Eleven observed positive sites cost at most three genuine 026s without 018; three visible edges identify the field in every rank

Zhang, Yongxian

Work at any rank. Let Q be an actual set of eleven vertices. An oriented genuine neutral 026 has thirteen entries of each sign. If there is no true 018, at most **three** different 026s can be positive on Q; at most **two** if Q spans any edge. With **every palette**, if Q spans three or more edges there is at most **one**. Thus in the rank-38 no-018 entrance with B=G337≤5000 there must be at least **5,028,040 distinct physical eleven-sets** lying in a positive shore. These are necessary packing constraints, not an exclusion of the entrance.

We use [twelve positive pins identify one field](https://github.com/mxym/math/commit/f3bacc48288c6fbb08b2a8b91aed0e7ee76417a3), the [026 shore/edge classification](../2026-12-20-unit-26-37-transport.md), and the [rank-free absolute-product cap four for distinct ordinary 016s](https://github.com/mxym/math/commit/a71ca16304148ea382621e65b70d710c59a7c05d).

**Two integer squares.** Suppose m distinct fields are positive on Q and set v equal to their sum. Put e=the number of edges on Q, w=sum of binomial(degree,2) on Q, and t(x)=the number of physical neighbors in Q. Over the 88 sites outside Q the following are exact, using the signs on Q, the four-eigen-equation and the pair-codegrees 1 or 2:
```
Σt=154−2e,    Σbinom(t,2)=110−e−w,    Σv=−11m,    Σtv=−m(44+2e).
```
The last formula sums Av=−4v on Q and subtracts the internal Q edges. The integer (v+t−1)(v+t−2) is nonnegative at every exterior site; adding gives
```
||v||² ≥ 11m²+55m−88+(4m−2)e+2w.                           (1)
```
For m=2 write r=||y−z||²/2, so ||v||²=104−2r. Expanding the other nonnegative integer gives the exact slack
```
Σout (2v+t−1)(2v+t−2) = 108−8r−14e−2w.                    (2)
```
In particular r≤13. The twelve-pin uniqueness implies Q is exactly the intersection of the positive shores of y,z; their two private pairs are disjoint.

**The Fano distance never occurs.** A nonzero neutral difference has cost at least 14. When r=7, f=y−z is a Fano unit with seven points on each shore and no internal edges. Outside its support the common positive set is Q and the common negative set is W. Inside its support the midpoint (y+z)/2 is +1/2 on four private positives E and −1/2 on the other ten points. For a support site x, the midpoint eigen-equation and the four opposite support neighbors give
```
d_Q(x)−d_W(x)=4−d_E(x)−4[x in E].
```
Sum over the fourteen sites and divide by two. With h(x) the number of neighbors on either Fano shore at outside x, this gives Σ_Q h−Σ_W h=12. But all Fano-zero sites have h≤1 and |Q|=11. Hence always r≥8.

**Three and four sources.** Assuming no true 018, a pair either has r=8 (an ordinary difference) or r≥10: at cost 18 the neutral difference must be signed-unit by the charge-one norm floor. Join pairs at r=8. For two edges ij,ik their oriented differences have product 16−r_jk, bounded above by four. The two ordinary differences cannot be signed copies: equality would identify two sources, or put one of the equal-norm sources strictly between the others. Consequently every two-step endpoint pair has r≥12 and the graph of tight edges is triangle-free. For three sources the three r values sum to at least 28; for four the six sum to at least 56. This last count can be checked on the 64 labeled graphs on four points by assigning weight 8 on edges, 12 at distance two, 10 otherwise. Then ||v||²=26m²−2Σr. For m=4 it is at most 304, violating (1) even with e=0. For m=3 it is at most 178 and violates (1) if e≥1. Any larger family contains the relevant forbidden subset.

**Three edges give full uniqueness even with 018 present.** By (2), e≥4 gives r≤6; at e=3 only r=8 remains. The ordinary f=y−z is unit with two independent eight-point shores. Denote the seven common negatives by W (there are six private negatives per source). The four private positives outside Q are zero in the other field, hence have v=1. The two in each source are nonadjacent, being in one ordinary shore. In (2) the entire slack is 2−2w≤2. Each exterior station therefore has 2v+t in {1,2}, with at most one exception at 0 or 3. In particular at most one private positive has t>0. Choose the source y whose two private positives both have t=0. Its positive shore spans exactly the three edges of Q. Thus its thirteen negatives span three edges, with total negative internal degree six. A common negative has v=−2, and hence t≥5 except when it is the lone exception, with t=4. Its own-shore degree is at least t−4. Therefore exactly one of the seven W is exceptional, and the others have exactly t=5, own-shore degree one; the exceptional one is isolated with t=4. Their entire positive-neighbor quotas 4+degree=t are exhausted on Q. All six remaining negatives of y are isolated and have v=−1, whence t≥3. They have room for at most one further positive neighbor each. The two private positives of y are isolated and require eight incidences to negatives, all outside W; only six are available. This contradiction proves uniqueness.

**Packing the actual eleven-sets.** In the absence of 018, count multiplicity at most 3, 2, 2, 1, 1 for Q with respectively 0,1,2,3,4 edges. For a 13-shore of e edges and u path components, delete every possible pair of its sites and sum the reciprocal caps. The eight values for (e,u)=(0,0),(1,0),(2,0),(2,1),(3,0),(3,1),(4,0),(4,1) are respectively 26,211/6,115/3,221/6,99/2,158/3,66,131/2. Each is at least 26+37e/6−3u/2. Let T count unoriented true 026s, E their one-shore edge total, W the total number of path components over both signs. Distinct eleven-sets therefore number at least 52T+37E/3−3W/2. Write R for the count of opposite-capped isolated edges over both shores. Since 2E≥R+2W, this implies at least 52T+37R/6+65W/6. The [actual 026 stock](https://github.com/mxym/math/commit/68ad2ab2fdbce3918e92b4db62d50534132aef26) and [opposite-capped edge price](https://github.com/mxym/math/commit/4435a373446660f907fae44576a603251b3c3da7) give T≥84,912 and R≥99,343 when B≤5000 in the second rank-38 entrance. Take the integer ceiling. No count of formal pins or possible host graphs is substituted for the actual supports.

Run `python3 -IBu verify.py`; Python standard library only.
