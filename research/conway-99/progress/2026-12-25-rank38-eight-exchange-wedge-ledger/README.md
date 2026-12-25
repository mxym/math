# Physical eight-exchange squares: signed-output injection and a full rank-38 wedge ledger

Zhang, Yongxian

Fix a nonadjacent positive pair P in a hypothetical Conway graph. Use **all** true 337 fields at P when a completion is asserted. Let H8 be their simple radius-eight exchange graph (r(a,c)=||a−c||²/2); d(v) its degrees, W8=sum_v binom(d(v),2), E_j the number of actual unordered source pairs of radius j, and N the number of genuine short pairs (r≤18). H8-edges carry physical signed-unit 016 differences and genuine 230 midpoints by the [symmetric midpoint theorem](../2026-12-20-conway-337-common-pair-midpoint/README.md). In particular this study does not add an eight-exchange term on the seven-marker face without 230.

At rank 38, with **no** color assumption,
~~~
 W8 ≤ 24E9+22E10+12E11+8E12+5E13+3E14+E15+2E16.
~~~
Without true 018, at rank 38,
~~~
 W8 ≤ 9E10+6E11+4E12+E13+E14+E15+2E16.
~~~
Without both true 018 and true 020, **at any rank**,
~~~
 W8 ≤ E11+E12+E13+E14+E15+2E16;
 2(N−E8) ≥ sum_v [d(v)(d(v)−1)−floor(d(v)^2/3)];
 2(N−E8)+2E24 ≥ sum_v [d(v)(d(v)−1)−floor(d(v)^2/4)].
~~~
All are fiberwise and can be summed over the 4158 different P (each actual pair has one P). The left wedge demand is measured directly or lower bounded by balancing the degrees with sum 2E8. The coefficients bound physical two-step multiplicity; one cannot add W8 to N as if the physical pairs were disjoint. No entire rank or palette is excluded.

## Genuine four-cycle versus an actual rectangle

Take a,c with two distinct common 8-neighbors b,d. Write r=r(a,c), s=r(b,d). All fields take the same +1 at P and only 0 or −1 elsewhere. The established [physical 016 angle bound](https://github.com/mxym/math/commit/4bb935c3e54cd4da7ce2c55e4407d96ceafb1f89) gives 9≤r,s≤16 at every nonreturning two-step walk: at its middle vertex the different swap vectors have nonnegative inner product at most seven. The two opposite legs a−b and d−c have product r+s−16≥2. If the lines differ the product is at most seven, hence r+s≤23. If they agree the two oriented vectors coincide, so r=s=16 and a+c=b+d. Nonnegative coordinatewise products at a show the two incident legs are support-disjoint. Conversely if a,c with r=16 have one middle b, the 016 differences on the two steps are disjoint; d=a+c−b is another true 337 at P. Thus every used radius-16 diagonal has exactly **two** middles (necessarily the complementary pair), a radius-15 diagonal at most one. In the nonrectangular case r,s≤14. A radius-14 diagonal has at most two middles, since any two must have radius nine and a triangle of those is impossible: two different genuine 018s at one of its vertices would have inner product nine, [already excluded in every rank](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d).

For a nonrectangular square the signed integral F=a+c−b−d is neutral, perpendicular to both diagonal differences, with square 64−2(r+s). In particular sums 23,22,21,20 produce **genuine** 018,020,022,024 fields respectively. A neutral field of square at most 24 with an entry of magnitude ≥2 would shift once by the signed original site D_x to charge ±1 and square at most 24+23−28=19, below 21. For a fixed physical a,c the assignment from these unordered pairs of middles to their **unoriented** F is injective. If b+d=b'+d' with a different pair and diameter s≤14, the two orientations divide the switching support into complementary nonzero parts, so r(b,b')+r(b,d')=s. Both summands are at least nine, impossible. Opposite signs of F are ruled out as follows: outside supp(a−c), a=c and any nonzero value of F has prescribed sign. There is such a site: on the 2r discrepant sites the total Hamming distance from b to a,c is exactly 2r; outside them b must flip 16−r>0 sites, each with the forced sign for F, with no cancellation by d. Thus, for example, in the link of a given genuine diagonal, its co-middle pairs of sum 23 individually spend different genuine 018 lines even when there are some. These are per-diagonal receipts, not a once-per-graph allowance.

## Rank-38 colored link computation

Use the [six-dimensional native rank-38 model](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775), scaling the bilinear form so charged source labels x have x²=2 and x·y=(r(x,y)−19) mod 7. The six-dimensional determinant is square, unchanged by the scalar normalization, so use ordinary dot product on F7^6. Set a=(1,1,0,0,0,0); for r=9 through 13 choose the first norm-two c with a·c=r−19, c≠±a. These span two dimensions: c=a is incompatible with these residues and c=−a cannot admit a label b with b·a=b·c=3. Witt extension gives one ordered pair orbit, also when its span is degenerate. A middle has b²=2 and the two products 3. For r≥10, distinct middles have distinct finite labels, since s≤23−r≤13, while equality would require s≡0 mod 7. For r=9 first delete one endpoint of each pair of middles at mutual radius fourteen, leaving a family with s=9,...,13 only. The checker counts the maximum in the resulting relaxation:

| r | full rank 38 | without 018 |
|---|---:|---:|
|9, after deletions|24|not present|
|10|22|9|
|11|12|6|
|12|8|4|
|13|5|1|

For each edge take the unique permitted s (between 9 and min(13,23−r)) congruent to b·d+19 modulo 7. Triangles of s=9 are forbidden. Without 018 also delete s=9 and r+s=23, using the signed-output theorem above. The original finite sets for r=9..13 have 336,343,350,385,350 vectors, respectively. Independent triples a,c,b with the same fixed Gram lie in one orbit under the ordered-anchor stabilizer by Witt extension. The only possible dependent b arises at r=12: it is (3/2)(a+c), and has product 2 with every other putative middle, so no permitted neighbor. Thus a maximum positive-degree representative can be fixed for the exact finite branch-and-bound. Greedy independent color classes give valid upper bounds on the remaining candidate clique; common red neighbors of a chosen red edge are forbidden. These integers are maxima in finite relaxations, **not** realized candidate graphs.

Every r14 pair charged by the r9 deletion is charged at most once across the whole graph: its two purported common middles are the original r9 endpoints, and r14 admits at most two middles. Thus the r9 summand is at most 24E9+E14, with the separate direct r14 summand at most 2E14. Without 018 a r14 diagonal has at most one middle. Summing the other table entries proves the ledgers displayed above. In the last absent-color case one does not need a finite chart: any two diagonals ≥11 of a nonrectangular square would sum to 22 or 23, producing one of the forbidden fields.

## Disjoint switches, real cubes, and true N

Continue without true 018 and 020. For one v form a graph J_v on its d(v) incident unoriented 016 lines, edges meaning disjoint supports. All orientations are chosen to start at v. Any disjoint subfamily can be switched in every combination: on disjoint sites the actual charged linear field retains the same two positives and 35 negatives, so every corner is genuine. Four disjoint switches would give a radius-32 source pair, impossible. In fact for any a,c at P,  ||a+c−D_P||²=94−2r; it has charge four and hence squared norm at least its sum magnitude 44. Thus r≤25. J_v is K4-free and has at most floor(d(v)^2/3) edges. If it has t_v triangles, deleting at most t_v edges makes it triangle-free, so it also has at most floor(d(v)^2/4)+t_v edges.

Every triangle gives a full physical 3-cube, counted at eight vertices; its four body diagonals have radius 24. Each such diagonal belongs to at most one all-eight cube in this absent-color case. Normalize at the same endpoint. Two partitions of its 48 switched sites into three oriented 16-site blocks have the same sign on every overlapping coordinate. Two different blocks across these partitions can overlap in at most five sites: overlap 8 or more is forbidden by the true 016 angle cap, and overlaps six and seven give intervening actual single-toggle sources at r=10 and 9. A block not identical to any of the three opposite blocks could cover at most 15 of its 16 sites. Hence the partitions coincide. Consequently sum_v t_v≤2E24 across actual diagrams, not 8E24.

Each edge of J_v is a wedge with remote ends at distance 16, which in the full fiber always has its unique second middle. All remaining wedges have a unique pair of physical remote endpoints in these missing colors. Thus N−E8≥W8−(1/2)sum_v |E(J_v)|. Substitution proves both genuine inventory bounds. No use is made of an unproved prohibition on three-cubes.

Run with assertions and a standard C++17 compiler:
~~~
c++ -std=c++17 -O3 verify.cpp -o /tmp/conway-h8-wedges && /tmp/conway-h8-wedges
~~~
