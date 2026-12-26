# Binary footprints of real minus-four spaces: six dimensions need 20 live coordinates, seven need 21

Zhang, Yongxian

For any hypothetical SRG(99,14,1,2), an even binary subcode of ker(A mod 2) of dimension six has support at least 20; in dimension seven it has support at least 21. If dimension seven has exactly 21 live vertices, those vertices induce at most 18 edges. These conclusions concern the **joint binary support**, not just the real container or a single word.

In particular, they apply to the binary reductions of a rational k-dimensional space of whole-graph −4 fields supported on a set S. Intersect it with Z^99, obtaining its saturated integer lattice L. If 2z belongs to L with z integral, then z belongs to L, so L/2L injects into F₂^99. This proves that the binary dimension remains k. The eigen-equations reduce to A x=0 and every word is even because those integer fields have zero coordinate sum. If one only knows that a real k-space is supported on S, the whole solution space of those support-constrained rational linear equations has a rational basis; choose k rational basis vectors. No claim about reduction of an arbitrary irrational basis is needed.

### The local distance and footprint price

Fix a point of the support of a nonzero word. Each of its 14 neighbours must see at least one other point of the support by parity, and each other support point shares at most two such neighbours with the first point. Thus the binary distance is at least 8. The Griesmer bound puts the lengths at least 17 and 18 for dimensions 6 and 7 respectively. For completeness, puncturing the support of a minimum word of weight d gives a residual code of dimension k−1 and distance at least ceil(d/2): for another word, choose its better translate by the minimum word on those d coordinates, with at most floor(d/2) ones therein. Induct on k.

Let U be the actual joint support, n=|U|, and puncture all identically zero sites. Write B_j for the number of weight-j words in the dual of this *length n* code. In particular B₁=0. For every one of the 99 vertices x, let q_x=|N(x)∩U|. Its footprint is a word of the dual because it pairs evenly with every primal word. A weight-2 or weight-3 footprint can occur at most twice: choose any two of its vertices, which have at most two common neighbours in the whole graph. Summing over all 99 vertices, without assuming U independent, gives
```
Σ q_x = 14n;
Σ q_x(q_x−1) = 2n(n−1)−2e(U);
Σ q_x(q_x−4) = 2n(n−22)−2e(U).
```
Only q=2,3 have negative contributions in the last equation (q=1 is impossible). Hence
```
8 B₂ + 6 B₃ ≥ 2n(22−n)+2e(U).
```

### A short exact weight-distribution calculation

For the even primal code put a_w=# words of weight w (8,10,…). We have Σa_w=2^k−1 and Σw a_w=2^{k−1}n since all coordinates are live. With K_j(w) the binary Krawtchouk coefficient of x^j in (1−x)^w(1+x)^{n−w}, character orthogonality gives
```
2^k B_j = choose(n,j) + Σ_w K_j(w) a_w ≥ 0.
```
Indeed summing (−1)^{v·c} over primal words gives 2^k precisely for dual v and zero otherwise. The supplied rational certificates use just these linear equalities/inequalities and a_w≥0. No numerical solver, table of optimal codes, or claim that a formal distribution is realized is needed.

* Dimension 6: length 17 is already impossible. At lengths 18 and 19 the exact caps on 8B₂+6B₃ are respectively 36 and 80, less than the footprint demands 144 and 114.
* Dimension 7: length 18 is impossible. At lengths 19 and 20 the caps are 10 and 52, less than 114 and 80.
* At dimension 7 and length 21, no dual word of weight 2 exists: equal nonzero coordinate functionals would leave their common kernel a six-dimensional subspace confined to 19 sites. With B₂=0 the last rational certificate proves B₃≤14.

For this length-21 endpoint, let a be the number of degree-three footprints. Then a≤28, and q=1,2 are forbidden. If e(U)≥19 then 3a≥42+2e(U)≥80, so a∈{27,28}. Further, Σ_{q≥5}q(q−4)≤84−80=4, hence there are no such footprints. Now 294=Σq=3a+4 times an integer forces a≡2 mod 4, impossible for both 27 and 28. Thus e(U)≤18.

### Direct container consequences

For any 35-site B with seven real −4 directions, a 117-edge triangle-free container has **at least 22 binary-live sites**. Otherwise the preceding results force exactly 21, contributing at most 18 edges, and each of the remaining 14 sites has at most seven B-neighbours (the full neighbourhood is seven disjoint edges). This covers at most 18+14·7=116 edges.

More generally write R for the graph of nonadjacent pairs with one common B-neighbour, Θ for the internal triangle edges, and D for the diagonal odd-degree indicator. Then B²=D+R+Θ mod 2, and every reduced −4 word lies in ker B. If a vertex has odd B-degree and is isolated in R and Θ, its coordinate is identically zero. In the triangle-free 117-edge case let d_i be the degrees, Δ=Σ(6−d_i)_+, and H be the total square defect defined in the [one-triangle proof](https://github.com/mxym/math/commit/ccd97a8b13eb6a6b072505f51163c85b6ddcb155). Of the 24+Δ degree-seven vertices at most 2H can be incident to R, since the R-degree at a maximum vertex is the incident square-defect sum. At most 13 of the 35 vertices are binary-silent. Therefore 2H≥11+Δ, and in particular **H≥6**. This does not by itself eliminate the full edge/triangle sector.

Run `python3 -I -B verify.py` (Python standard library). It checks the complete tiny dual-price table rationally and the endpoint congruence. There is no search file.
