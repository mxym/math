# A tight 21-source 022 placement: an actual 22nd source or a missing station

Zhang, Yongxian

Assume rank 38, no genuine unit 026 or 024, and a subset of 21 actual 337 sources with the same positive pair P and short score exactly four. The [tight-fan theorem](https://github.com/mxym/math/commit/48f6494d2fca4a2bcd46e8db0ca96440145503f4) and [leaf gate theorem](https://github.com/mxym/math/commit/ac6cd687495b0b63d7d3b79a20cc7a2b88f43b3b) leave two native matching placements. Here we consider **(000;022) only**. Nine sources are in the three groups of size three, four in an unmatched group of size four, and the other eight, E, fill the two completely matched groups of size four. Let m(y) count the sources of E negative at site y.

* On each of the ten dark negative sites of the genuine 226, **m(y) ≤ 2**, even if the original 21 are only a subset.
* On any of the 41 ordinary dark sites, m(y)=5 produces a **new actual 337 on the same P**, not one of the original 21. Its radii against these 21 are exactly nine 21s, four 17s, five 18s, and three 11s. This 22-set has short score exactly **19**, and the full positive-pair fiber has score at least 19. There can be at most one such site.
* Consequently if the 21 sources are the entire fiber, or if the entire fiber has score at most 18, every ordinary dark site has m(y)≤4; its five negatives cannot all be supplied by E.
* The elementary caps on the six outer classes M,A,G,Z,T,D0 respectively are **2≤m≤6, 3≤m≤8, 0≤m≤3, 0≤m≤5, 0≤m≤2, 0≤m≤5**. The D0 upper bound is four only under the preceding condition. No global exclusion of either placement follows.

## The field and the actual inverse

Use D=3I−A_graph and D_X=D1_X, with sum(u)=−11q, (A_graph+4I)u=−2q·1. Thus D_y²=23 and D_y·u=7u(y)+2q. Let H be the two common neighbors of P; H is opposite P in a square. With b_i our 337s the genuine 226 is g=9D_P+D_H−5·1−Σ b_i, positive precisely on H and negative on P. Define
~~~
w = −8·1+15D_P+D_H−2Σ b_i+Σ_(i in E) b_i
  = 2·1−3D_P−D_H+2g+Σ_(i in E) b_i .
~~~
This is a physical integer field, not a combination of line multiplicities in the moment relaxation. It has charge two, square 48, w·g=−4, w(P)=+1 and w(H)=−1. Its products with every source in the three successive roles are 10, 14 and 20. These identities follow by direct multiplication: on (1,D_P,D_H) the Gram has diagonal (99,50,50), off-diagonal (−22,−22,−20); its column on any b is (−33,26,−2). The source Gram is 37 minus the exchange radius, which is 19 across groups, 21 within a group, 14 on each of the four matched pairs and zero on the diagonal.

As before, M consists of the four square caps, A sees P but not H, G and Z see only H and are respectively negative and zero for g, and the dark sets T and D0 meet neither pair and are respectively negative and zero for g. The numbers of b-negatives at each such site are (14,14,5,6,4,5). Direct substitution gives
~~~
w(y) = (4,5,1,3,0,2)[class of y] − m(y).
~~~
There is no value ≤−4: w+D_y would have charge three and square ≤23, less than its absolute coordinate sum 33. Similarly no value ≥4 is possible by w−D_y of charge one. If w(y)=−3, b'=w+D_y has square 37 and charge three, hence is a genuine signed-unit 337. For completeness: for an entry ≥2 subtract its station to reach square at most 20, below the charge-two minimum 22. An entry below −2 yields a square below 44 by adding the station; at −2 equality requires the charge-four translate to be 0 or −1 everywhere, whereas at this site it is +1. This also proves signed-unit status without auxiliary shell data. If y sees H, this translation would lower a −1 there to −2, so it is impossible. Likewise w(y)=3 gives charge-one square-21 u=w−D_y: at a negative double adding its station costs ≤20<22, at a positive double subtracting its station costs ≤12 below the established nonzero neutral minimum 14 (for entry 2 the square is exactly 12, not zero; for larger entries it is negative). Thus u is signed-unit, and a positive triple cannot see P, since a P site would rise from 1 to 2. These give the stated bounds on M,A,G,Z.

For a dark y with w(y)=−3 both P coordinates of b' remain +1, hence are its entire positive set, and both H coordinates remain −1. It differs from all 21: b'·b_i=10,14 or 20 plus 6−7[i negative at y], in particular at most 26<37. Its g-product is w·g+4+7g(y)=7g(y). Because g and b' have opposite positive pairs and both are negative on the other's positives, their product is −4 plus the number of common negatives, hence cannot be −7. This **forbids a negative triple anywhere on T**, even in a proper 21-subset.

If instead y is ordinary dark, exactly five sources are negative there, all in E. The preceding dot products give the stated radii; exactly the four 17s, five 18s and three 11s contribute 1,1 and 2 respectively to the weighted count. Together with the known four units on the original 21 this is 19. Moreover g·b'=0 means precisely four common negative sites. If such y exists then w=b'−D_y shows every other site has value ≥−1; in particular the marked site is unique for this fixed 21-set. We do not assert injectivity across different positive pairs or different 21-subsets.

Run `python -I verify.py` (standard library only).
