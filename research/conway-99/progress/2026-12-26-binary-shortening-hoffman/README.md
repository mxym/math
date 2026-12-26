# Shortening on actual small footprints: the 7/22 Hoffman alternative, and binary support ≥24 in dimension eight, ≥27 in dimension ten

Zhang, Yongxian

Let C be an even k-dimensional binary subcode of ker(A mod 2) for any hypothetical SRG(99,14,1,2), punctured to its live vertex set U of size n. This strengthens the [rank-free twelve-dimension footprint profile](https://github.com/mxym/math/commit/64d4a48e7f0bd4588981075e1d163eca909a9d9d):

* At k=7, n=22, U is necessarily a 22-point Hoffman **independent** set. In particular the previous edge cap of 22 drops to zero. The full indicator of U is in C, and on U its nonzero weights 8,10,12,14,22 have populations 21,42,42,21,1 respectively.
* At k=8, n≥24 (was 23); at k=10, n≥27 (was 26).
* At k=9, n=25 no weight-2 or weight-3 dual word is possible. At k=8, n=24 there are likewise no weight-2 dual words.

### Two elementary observations

A weight-t dual word is a t-subset F⊆U whose t coordinate evaluations sum to zero. Shortening all t sites costs at most t−1 dimensions and confines the shortened code to U\F. If this rank exceeds the dimension whose endpoint restriction is being cited, choose a subspace of the required dimension. At an endpoint with lower bound n−t, that subspace uses *all* of U\F. All single-coordinate evaluations on U are nonzero. Every actual neighborhood footprint N(x)∩U is itself a dual word, so if weights 1 through t−1 are forbidden every nonisolated vertex of the graph induced on U has induced degree at least t.

Suppose deleting t points F leaves an independent graph, and every nonisolated induced vertex has degree at least t. Any nonisolated vertex outside F then sees all of F. If t≥3, there can be at most one such vertex, or two would share ≥3 neighbors. There would be at most t+1 nonisolated points; if any exist, they necessarily form a clique of size t+1. A clique of size four is impossible since an adjacent pair has only one common neighbor. Thus U is independent. In the variant t=2, at most two outside points can see both deleted ones. If the two points in F are adjacent they have at most one common neighbor, so there are at most three edges. If they are nonadjacent there are at most four edges. Either way e(U)≤4.

Write q_x=|N(x)∩U|. For any a,
```
Σ_x q_x(q_x−a) = 2n(n−1)−2e(U)−14(a−1)n.
```
In particular this equals 2n(n−22)−2e(U) at a=4 and 2n(n−29)−2e(U) at a=5. If all nonempty footprints have size ≥a, it must be nonnegative.

### The levels in order

1. **Seven/22.** Weight two would leave six dimensions in 20 sites, forbidden by the published 21-site lower bound. A three-word would leave five dimensions on exactly 19 sites, independent by the published profile. Applying the t=3 cover observation forces all of U independent. In the other case there is no three-word; the a=4 equation again forces e(U)=0. Equality implies each q_x is 0 or 4, since U has 22 independent sites and attains the eigenvalue bound. Explicitly the same a=4 equation now has sum zero and no footprints of size one or two; if t=3 in the first proof, to justify q=4 independently use the centered indicator: e(U)=0 attains the spectral lower bound n(n−22)/11, hence A1_U=4·1−4·1_U. Thus 1_U itself is an even binary kernel word. If not in C, adjoining it would give eight dimensions on 22 sites, impossible already by the old 23-site minimum.
2. **Eight/23.** A two-word would leave seven dimensions on 21; a three-word would leave six on 20. Neither is possible. A four-word would leave five on exactly 19 independent sites, forcing U independent by the t=4 observation, incompatible with the independence bound 22. Thus all nonempty footprints have size ≥5, violating the a=5 equation with n=23.
3. **Ten/26.** A two-word would leave nine dimensions in 24 (previous lower bound 25); a three-word would leave eight in 23 (now forbidden). A four-word would leave seven on exactly 22 independent sites by step 1, likewise impossible by the t=4 observation. All nonempty footprints would have size ≥5, contradicting n=26.
4. **Nine/25.** A two-word would leave eight dimensions on 23 sites, now forbidden. A three-word would leave seven on 22 independent sites, also impossible by the t=3 observation and n>22. **Eight/24.** If there were a two-word, the remaining seven dimensions would be supported on 22 independent sites. The t=2 observation forces e(U)≤4, whereas the spectral lower bound gives e(U)≥ceil(24·2/11)=5.

### What the seven-dimensional equality case requires

Because C contains all ones on U and has distance at least eight, complements are present, and the only weights are 0,8,10,12,14,22. Equal-count complementary weights and B_2=0 determine the spectrum stated above (verifier). The 77 outside points give distinct four-point blocks; every pair of independent U-sites lies on exactly two of them. Choose the first generator row to be 1_U, so the column labels are (1,y) for 22 distinct y∈F₂⁶. Every actual block is an affine plane (four distinct vectors summing to zero). The spectrum gives 112 possible dual four-words, of which 77 must be actual blocks. This precisely constrains the equality case; it does **not** prove a design or graph realizing it.

Run `python3 -I -B verify.py` (standard library).