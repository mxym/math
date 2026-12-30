# A twelve-position binary word never has an eight-hit vertex

Zhang, Yongxian

Let A be the adjacency matrix of any putative SRG(99,14,1,2). If O is a set of twelve vertices with A1_O even, **every vertex has at most six neighbors in O**, including vertices of O itself. Moreover an internal six-hit, if present, is the only six-hit anywhere. Neither assertion uses a rank restriction, a lattice palette or any field family.

Write d_x=|N(x)∩O| and τ_x=d_x/2, and e=e(O). At any a∈O, all its neighbors have τ≥1. From A²=12I−A+2J we obtain
```
Σ_{x∼a}(τ_x−1) = 4−τ_a.
```
Double-counting common neighbors of pairs in O also gives
```
Σ_x d_x(d_x−2)/2 = 48−e.
```
Indeed Σ d=168 and Σ binom(d,2)=132−e.

No vertex can have d>10 by the first formula applied to any of its contacts. If d_x=10, its ten contacts must be internally isolated and have no other neighbor of degree at least four into O. Hence x lies outside O, and the other two O vertices are isolated as well by evenness. No other four-or-higher hit can avoid all ten of the contacts, but the second formula requires another eight units beyond the forty spent at x. Contradiction.

Suppose now d_x=8; write S=N(x)∩O and B=O minus S. No other eight-hit can coexist, nor any six-hit: the two neighborhoods on twelve vertices would intersect, but the shared a∈O would spend at least 3+2>4. Thus all other degrees are 0,2,4. There are exactly m=6−e/4 four-hits in the whole graph, not just outside O.

**External x.** Every s∈S has internal degree zero or two, since its neighbor x already spends three units. The induced edges in S form a matching (the whole neighborhood of x is a matching). Let a count these edges. Each of their 2a endpoints sees exactly one point of B; among unmatched S sites let p count those with two B neighbors, the rest having none. Write b=e(B). Thus
```
e=3a+2p+b.
```
The total number of incidences between S and all four-hits is 8−(2a+p), by summing the remaining per-site units on S. So if w_i is the number of B-neighbors of the i-th four-hit,
```
Σ w_i=4m−8+2a+p=16−a−p−b.
```
Each of these four-hits sees at most two S (its common neighbors with x), hence w_i≥2. The p unmatched two-contact vertices counted earlier are not four-hits. Count their pairs of B-neighbors in addition to those of all four-hits, using the global λ/μ budgets of the six pairs of B:
```
p+Σ binom(w_i,2) ≤ 12−b.
```
This does not add any separate contribution from B itself: a four-hit lying in B is counted exactly once. Since binom(w,2)≥2w−3, substitution gives b≥8+a+2p. But four vertices have at most six edges.

**Internal x.** All eight contacts of x in O have positive even internal degree, hence exactly two by the per-site formula. Each spends all its high-neighbor budget on x. Every four-hit must therefore see all four B sites, so there is at most one such hit by μ≤2. On the other hand internal degrees total at most 8+8·2+3·4=36: for each site of B other than x it has at most two neighbors in S (by codegree with x), is nonadjacent to x, and sees at most two other sites of B. Thus e≤18, contradicting m=6−e/4≤1. This completes the proof.

**Six-hit incidence.** No site of O neighbors three six-hits; one shared between two is isolated in O and sees no further four-or-higher hit. If x∈O is a six-hit then each contact has positive internal degree, so none of its six contacts can see a second six-hit. Any other six-hit would see exactly the six remaining O sites, including x. But x itself has 4−3=1 available unit, less than the two spent by a neighboring six-hit. Thus x is the only one, and x has precisely one four-hit neighbor. Generally if b_6 counts six-hits then the number of four-hits is 12−e/4−3b_6. In particular b_6≤4. Equality forces e=0, no four-hits, and each of the twelve O-sites belongs to exactly two of the four six-hit neighborhoods. Every pair of the four six-hits has exactly two common O-neighbors (twelve shared incidences over six pairs, each with cap two); therefore the four are independent. But for any one of the four, its six O-neighbors have τ=0 and its other eight neighbors have τ≤1 because the four are independent and there is no four-hit. This gives a neighborhood τ-sum at most eight instead of the required (Aτ)(x)=12−3=9. Thus equality is impossible: **there are at most three six-hits**.

**Four-direction application.** For the four-direction 226-square sum W of charge four, W≤1 and AW=−4W−8. If the twelve odd positions form O then all positives lie in O. Any site with W≤−4 requires neighbor sum ≥8, impossible when at most six neighbors are even eligible for value +1. Thus no −4 pole occurs, irrespective of how many positive sites lie in the word. A value −3 is not ruled out. If present it lies in O, has degree four or six on O, and in the six case is the only six-hit as just shown.

Run `python3 -IB verify.py` for a standard-library audit of all integer degree budgets in the two eight-hit cases and the extremal six-hit count.
