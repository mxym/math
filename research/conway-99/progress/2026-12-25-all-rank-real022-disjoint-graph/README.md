# A global bound on the number of disjoint pairs of actual 022 axes

Zhang, Yongxian

Let a prospective SRG(99,14,1,2) have n chosen **unoriented genuine 022** fields: two opposite signings of any field are counted only once. Make two vertices adjacent when the supports of the corresponding fields are disjoint. The number of edges satisfies
```
D=0 at n=0;  D ≤ floor(n²/3)+floor((n−1)/3) at n≥1.
```
This is a theorem for *every chosen subfamily*, at all ranks, without a palette or Fano hypothesis. The criterion is physical disjointness, stronger than real orthogonality or vanishing of a finite inner product. For example on the [seven-family rank-38 face with respective true 022 inventories at most 334 and 223](https://github.com/mxym/math/commit/dd2f7c89dab0fddf2b9e5c728959e7a7b), the two bounds are **37,296 / 16,650**, in place of the ceilings 55,611 / 24,753 that count every pair of axes. These are bounds for pairs, not a closure of that face and not a substitution for a lower bound on single 337 exchanges.

## A support must pay at least four sites to change

Write the field as a vector with entries 0 or ±1, eleven of each nonzero sign and graph eigenvalue −4. Its support indicator reduces to the field modulo 2, so every vertex has an even number of neighbors in the support. The symmetric difference of any two supports retains this parity. For any nonempty even-neighbor set of size m, with e internal edges and d(x) its number of neighbors at x, the graph parameters give
```
sum_x binom(d(x),2) = m(m−1)−e.
```
For x outside the set, binom(d(x),2)≥d(x)/2 since d(x) is even. Summing only over exterior sites costs at least (14m−2e)/2. Hence m(m−1)≥7m and m≥8. Equal-sized different supports must therefore differ in at least four sites in each direction.

Nor can one support represent two unoriented 022s. Otherwise both half-sum and half-difference would be nonzero integral neutral −4 eigenfields, and their squared norms sum to 22. For completeness, every nonzero integral neutral field has squared norm at least 14: at norm at most 12, the total positive mass and total negative mass are both at most six. An entry of magnitude two would require neighboring mass at least eight of the opposite sign. Consequently all entries are signed units. If there are p≤6 points on each shore, each point sees at least four on the other shore. Counting pairs of positives sharing a negative gives 6p≤2 binom(p,2), impossible. The squared norm is even since the entries sum to zero. This proves the required support injectivity without invoking assumptions on the rank.

## Why four disjoint axes force a degree bound on the whole graph

Let the disjointness graph have n vertices and minimum degree δ. If it contains no four-clique, Turán's inequality gives δ≤floor(2n/3). Otherwise fix four disjoint supports, leaving **eleven** graph sites unused. Every other field intersects at least one of these four supports. Let G consist of those adjacent to exactly three of the four axes, and write t=|G|. A field in G meets only the remaining support among the four, and has at least four sites outside it by the preceding argument. All four or more must lie in the *same* eleven-site remainder, regardless of which support the field met. Three such fields therefore cannot be pairwise disjoint. The subgraph on G is triangle-free, so at t>0 one of its vertices has internal degree at most t/2. It has precisely three neighbors in the four-clique and at most n−4−t among all the other vertices. Counting also from the clique gives
```
4δ ≤ 12+3t+2(n−4−t) = 2n+4+t,
δ  ≤ 3+t/2+(n−4−t) = n−1−t/2    (t>0).
```
Eliminating t yields 6δ≤4n+2. If t=0 the first inequality already implies δ≤(2n+1)/3 since n≥4. The argument applies to all induced subgraphs: at each step remove a vertex of minimum degree and repeat.

On a graph of size i the deleted degree is at most floor((2i+1)/3), and at i=1 it is zero, not one. For i≥2 the integer cap equals floor(2i/3) plus one precisely when i=1 mod 3. Summing i=1 through n yields the stated formula because the sum of floor(2i/3) equals floor(n²/3). At n=1,2 one gets 0,1; at n=4 the result permits all six edges, rather than silently excluding a four-clique. No sample selection or numerical optimization is being used.

The [rectangle charging theorem](https://github.com/mxym/math/commit/f7f5f73090df385021ce0e126c259897dbdd8094) charges each width-22 pair of distinct antipodal sign-lines to its unique pair of disjoint 022s; a U with three sign-lines already spends three such pairs. The present theorem constrains that aggregate supply. It does **not** assert that every disjoint pair is used or has a possible positive root pair.

Run `python3 -I -B verify.py` for the exact integer checks.
