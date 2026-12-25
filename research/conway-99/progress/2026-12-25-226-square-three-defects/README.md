# All ranks: the three defects of a square-marked 226 and its opposite 337 overlap range

Zhang, Yongxian

Let g be any genuine 226 in a hypothetical SRG(99,14,1,2) whose two positive sites H are nonadjacent and whose two common neighbors P are both negative. The following holds **at every rank**, without any marker absences, and does not require a family of 337s. The leaf set of g has exactly three units of departure from a balanced four-corner degree pattern. If a genuine 337 b is positive on P and negative on H, its negative support and that of g must have **between 1 and 16 common vertices inclusive**. There are further restrictions below. No graph or sharp realization of one of the retained integer histograms is asserted.

Write M for the four distinct triangle caps of the square on P,H; A for the 20 vertices seeing only the P diagonal, B for the 20 seeing only H, and D for the 51 seeing neither. These are the usual 95 exterior vertices. The two sites of P are nonadjacent, since otherwise they would share both H-sites despite λ=1. Each exterior site sees at most one of each diagonal by μ=2. For any short field of charge q use (A_graph+4I)g=−2q·1, sum(g)=−11q and D_X=(3I−A_graph)1_X.

At a negative vertex of g, its number of g-negative neighbors equals its number of H-neighbors. Each of the two negative roots P needs two g-negative neighbors, forced onto its two cap sites: any A-neighbor which was g-negative would have no negative neighbor. All four caps are therefore negative with their unique negative neighbors in P; there is no negative A-site. At each positive H the number of negative neighbors is eight, including the two P and its two caps. Thus there are eight negative B-sites B₋ (four per H), each of degree one within the negative set. They form a matching, since no other negative sites can be their mates. The ten remaining negative sites D₋ are in D and isolated in the negative graph.

Put L=M∪B₋. Its 12 sites span four edges. Its degree d(y)=|N(y)∩L| at P,H,M,B₋,D₋ is respectively 2,6,0,1,0. Every L-site meets precisely one H. At an exterior site y all common-neighbor places with the two H vertices total 4−d_H(y); each adjacent P consumes two places. Consequently d(y)≤4−d_H(y)−2d_P(y), giving maxima 2,3,4 on A,B₀=B\B₋,D₀=D\D₋. By A_graph²=12I−A_graph+2J the d-sums on these three parts are 20,20,104 and the sum of d² there is 336. For example P versus L gives 48−4=44 two-step walks, of which 24 land at the H vertices with multiplicity, leaving 20 at A. H versus L gives 48−12=36, leaving 20 at B₀ after subtracting eight at P and eight at B₋. Over all 99 sites the corresponding sums are 168 and 424.

**One graph field accounts for the small defect exactly.** Set V=D_L+2D_P+D_H+2·1+3g. The projector identity (3I−A_graph)²=7(3I−A_graph)+2J, the marked square counts and the row equation for g give V²=80 and sum(V)=−66. Write V² here for the squared Euclidean norm. V equals +1 on P, −2 on H, −1 on M, 0 on B₋, and −1 on D₋. On A,B₀,D₀ its value is respectively −d, 1−d, 2−d. Thus Σ V(y)(V(y)+1)=14, eight already spent at P,H. If a_i,b_i,d_i count degree i on A,B₀,D₀ respectively, the three remaining defect units give
~~~
a₂ + b₀+b₃ + 3d₀+d₁+d₄ = 3.
~~~
Together with the finite populations and first moments this leaves exactly **35 integer histograms** prior to any further restriction. Equivalently on A the usual degrees are 0/1, on B₀ they are 1/2, and on D₀ they are 2/3, with at most three exceptional vertices (a degree-zero D₀ vertex uses all three units). This holds for the physical marked 226 itself.

**Opposite genuine 337.** Let k be its number of common negatives with g, ℓ its number of negatives in L and a its number on M. All common negatives lie outside the square. Summing the 337 row equation on P and H gives 16 negative incidences in M∪A and 8 in M∪B. Thus its full negative counts on (M,A,B₋,B₀,D₋,D₀) are
~~~
a, 16−a, ℓ−a, 8−ℓ, k−ℓ, 9+a−k+ℓ .
~~~
Since A_graph 1_{N_b}=6·1+A_graph 1_P+4b, sum of d over the exterior b-negatives is 64−4ℓ, after removing the two negative H vertices. Also V·b=44+3k−7ℓ, so V−b has charge three and squared norm 29−6k+14ℓ. The histogram test does not assume converses to these identities: for each of the 35 possibilities, it tries every a, choosing the specified number of sites in each part and checking the required integer degree sum. M,B₋,D₋ have fixed degrees. The set of possible ℓ after this necessary test is:

| k | ℓ | k | ℓ |
|---|---|---|---|
| 0 | none | 9,10 | 5,6,7 |
| 1 | 1 | 11 | 6,7 |
| 2 | 2 | 12 | 6,7,8 |
| 3 | 2,3 | 13,14 | 7,8 |
| 4 | 2,3,4 | 15,16 | 8 |
| 5 | 3,4,5 | 17–22 | none |
| 6 | 3,4,5,6 | | |
| 7,8 | 4,5,6 | | |

At (k,ℓ)=(8,4) or (10,5) at least two of the four cap sites are negative in b. For the [rank-38 tight family](https://github.com/mxym/math/commit/ac6cd687495b0b63d7d3b79a20cc7a2b88f43b3b), k=1,3,8,10 depending on source multiplicity and whether matched; the 226 identity and the table themselves are rank-free.

Replay with Python 3 standard library: `python -I verify.py`. The small subset-sum computation is done by exact integer bitsets with no relaxation or optimizer.
