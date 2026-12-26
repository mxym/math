# At most ten ordinary fixed sites, and genuine antisymmetric +3 modes, on the two remaining 35-site edge layers

Zhang, Yongxian. Take the selected rank-42 determinant-49 no-Fano, N333=412, (M,S)=(0,1) face of the [true station frame](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a). At E=C=212, u=34, m=1 and real defect rank seven, specialize to the two remaining pairs of edge/triangle counts (117,0),(118,1) in the 35 exceptional sites S. The other 64 ordinary sites O have the true reciprocal involution f, an automorphism only of the graph induced on O.

**Conclusion.** The number F of ordinary sites fixed by f belongs to {2,4,6,8,10}. On O there are at least 27 two-cycles; the whole graph has at least two linearly independent real (equivalently rational) +3 eigenvectors supported entirely on O, antisymmetric under f. More precisely their dimension in the antisymmetric ordinary coordinate subspace is at least (64−F)/2−25. This says neither that f extends to a whole-graph automorphism nor that either layer has been excluded.

### An actual diagonal budget

Write D=3I−A, Δ=G−8D−J where G=QQᵀ is the frame of 110 actual unoriented norm-22 axes, so tr G=2420 and tr Δ=2420−8·297−99=−55. If a is the number of adjacent transposition pairs on O, its diagonal contribution to tr Δ is 3F−2a. Each exceptional i has squared column norm 23+ε_i, charge one. Here the four radial families have ε_i in {0,6,8,10,12} (the argument also works up to 18); there is one ε=0 signed-unit column, and all but at most five sites are regular, ε_i=6. By the [true charge-two minimum](https://github.com/mxym/math/commit/5d4970e88b89f03dcd18ab790810e0c231c65710), ||Δ_i+d_i||²=50+ε_i+14Δ_ii≥28. Thus Δ_ii≥−2 (and ≥−1 at the sole extra).

If a regular i neighbors any fixed ordinary y, then Δ_i(y)=d_y(i)=−1. If Δ_ii were −2, u=Δ_i+d_i would have charge two and square 28, and u_y=−2. But u+d_y then has charge three and square 28+23+2(7·(−2)+4)=31, below 33 by integrality and coordinate sum −33. Hence Δ_ii≥−1 at all such regular stations. Let v be the number of exceptional points touched by at least one fixed ordinary point. The resulting exact necessary budget is
```
3F−2a+max(0,v−5) ≤ 14.
```

### Fixed-set incidence counts

Put T₀=(64−F)/2 (number of transposition pairs), c=|E(fixed ordinary sites)|, q the number of edges from the fixed sites into S, and m=14F−q−2c the number of edges from fixed sites to moved ordinary sites. The q-neighbor values of all ordinary sites are in [2,7] by the [exterior-tail theorem](https://github.com/mxym/math/commit/e857ca4a8fd09195b099cef4b08621b3a46e94d9); the checker harmlessly relaxes the fixed total to 0..8F. The m edges come in pairs. The two vertices of any moved pair have the same fixed neighbors, at most 2 (at most 1 if adjacent). Thus 0≤m≤4T₀−2a. Every nonfixed ordinary edge is paired, except a transposition edge, giving 203+e≡c+a (mod 2). Also the number of outer triangles is 231−7|S|+e−t=e−t−14=103: if no ordinary points were fixed these triangles would all occur in pairs. F is nonzero even.

For integers n,q≥0 let bal(q,n) denote the minimum sum binom(x_i,2) on n nonnegative integers of sum q (balanced counts). For n=0 keep only q=0. The squared inner degree sum at least 2bal(2e,35)+2e gives an upper bound M_out≤2870−2e−2bal(2e,35)−2e on the squared outer degree sum, by 1_SᵀA²1_S. The ordinary degrees total d=490−2e. Hence 2bal(q,F)+2bal(d−q,64−F)+d≤M_out. The induced fixed graph has 2c≤F(27+F)/9 by the centered +3 spectral bound. A fixed site's neighbors in S belong to v touched points; every pair of touched points has at most two common neighbors. So bal(q,F)≤v(v−1).

Finally sum the common-neighbor counts over every unordered pair of fixed ordinary vertices. The exact price is F(F−1)−c. Fixed sites contribute at least bal(2c,F); moved sites contribute at least 2bal(m/2,T₀), since both members of a pair have the same fixed neighbors; the v touched exceptional sites contribute at least bal(q,v). These three disjoint populations give
```
bal(2c,F)+2bal(m/2,T₀)+bal(q,v) ≤ F(F−1)−c.
```
All constraints concern one fixed set in the same graph. Enumerating the five small integers (F,a,c,q,v) leaves the following counts of formal relaxations, not graphs:
```
(F=2,4,6,8,10)   117/0:  555,5683,18373,18344,2333
                   118/1:  479,5067,14462,14340,1583
```
Nothing remains at any other F.

### A strict spectral upper bound on odd native-station directions

On the graph's entire 44-dimensional real −4 eigenspace, D acts as 7I and K=Δ²−D²=(G−56I)²−49I. G has no action outside this eigenspace. At rank K=7, its 37-dimensional kernel inside this space splits into G-eigenvalues 63 and 49; let b be the multiplicity of 49. On im K let B=G−56I, integral in a saturated lattice basis. Consequently tr B=14b−303 and tr B²=212+49·7=555, so b=18…26 by Cauchy. For the missing endpoint b=26, put H=B−7I. Then tr H²=44. As in the [integral physical Gram construction](https://github.com/mxym/math/commit/8eefcdb7747ee48d4a49826f4d3b2c8deee5a5be), K restricted to its saturated image is LG₀=B²−49I with rank modulo 7 at most two, where G₀ is the integral Gram of seven neutral integer fields. (Rank at most two also follows directly by saturation and rank K modulo seven.) G₀ has even determinant: its integral diagonal entries are even, since each neutral integer field has sum zero, and an alternating matrix of odd order is singular modulo two. Hence det(B−7I)det(B+7I)=det(LG₀) is a nonzero even integer; both factors have the same parity and are both even. Over F₇, rank(B²)≥2rank(B)−7 implies rank(B)≤4, so 7³ divides det H. On the other hand B is real self-adjoint in the lattice metric. Therefore
```
0 < (2·7³)² ≤ (det H)² ≤ (44/7)^7 < (2·7³)²,
```
a contradiction. The bound b≤25 uses rank seven and E=212, not the values of e,t or a claim that the graph's modular rank is seven.

For any ordinary swapped pair x,f(x), its true difference d_x−d_{f(x)} lies in the G=49 space, by Gd'_x=56d'_x+7d'_{f(x)} for centered stations. There are T₀ independent coordinate differences e_x−e_{f(x)}. Their images under 3I−A therefore span at most b≤25 dimensions, leaving at least T₀−25 independent coordinate combinations killed by 3I−A. Those are genuine +3 eigenfields, all supported on O and odd under the actual involution there. For both displayed layers T₀≥27 proves the claim.

Run `python3 -I -B verify.py`; standard library only.