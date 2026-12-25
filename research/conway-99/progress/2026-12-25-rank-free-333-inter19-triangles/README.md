# Real equilateral intersection-19 triangles: an all-rank eight-cell gate and an endpoint demand

Zhang, Yongxian

Let Γ be any strongly regular graph with parameters (99,14,1,2). Let T₁,T₂,T₃ be 33-sets each inducing degree two and seen six times by every outside vertex. If their pairwise intersection sizes are all 19, then
```
10 ≤ |T₁∩T₂∩T₃| ≤ 17.
```
This assertion assumes no rank, absence of markers, or symmetry of Γ. We do not assert realizability of the eight remaining integers.

## Whole graph, not a local sample

Put t=|T₁∩T₂∩T₃|. Use eight cells in this order: the common cell K, the exterior O, the three singleton cells A_i (only in T_i), and the three double cells B_i (in both sets other than T_i). Their sizes are (t,57−t,t−5,t−5,t−5,19−t,19−t,19−t), giving the starting range 5…19. Let n_i denote these sizes. A vertex in cell w has integer neighbour counts h_j in all eight cells, summing to 14, with 0≤h_j≤n_j−[j=w]. In each T_i the sum is exactly 2 or 6 according as w belongs to T_i or not. Selecting h_K,h_B1,h_B2,h_B3 from 0…6 recovers the other entries uniquely; this covers every actual vertex. A cell containing no vertices supplies no columns.

Let X(w,h) count such vertices. For every ordered pair i,j the graph satisfies the edge reciprocity equality; for i≤j it satisfies the second equality below because A²=12I−A+2J.
```
Σ ([w=i]h_j−[w=j]h_i) X(w,h) = 0,
Σ (h_i h_j+[w=i]h_j) X(w,h) = 12[i=j]n_i+2n_i n_j .
```
Take orbits of each displayed row under permutations of the **set labels** 1,2,3 (no graph automorphism is invoked). For the second row sort i,j after permutation; for the first keep them ordered. Each distinct labelled pair occurs once per orbit. The exact integer row combinations in dual.jsonl have minimum coefficient zero on the complete histogram domain and the following strictly negative right sides:

| t | number of columns | integer right side |
|--:|--:|--:|
|5|5|−29,952|
|6|52|−131,580|
|7|146|−81,174,000|
|8|256|−36,727,560|
|9|368|−360,720|
|18|121|−15,973,116|
|19|17|−401,544|

Thus nonnegative X cannot exist for any of these seven layers. No bound on the number of edges inside a switch, or special absence of a short lattice shell, enters this proof.

## How many such triples are required on the selected rank-42 endpoint?

Only in this section assume the [N=412, (M,S)=(0,1) endpoint and signed-sector spectrum](https://github.com/mxym/math/commit/e7decc2f3b99480a1afae017de665fb3720a699b). Write J₁₉ for the number of actual unordered pairs of 333 sets with intersection 19, τ for the number of distinct equilateral intersection-19 triples, and W for the number of unordered pairs of 19-neighbours at a specified centre whose opposite pair has intersection 5 (summed over all centres). Then
```
3τ ≥ 7J₁₉ − 44·412 + W .
```
For example J₁₉=3,882 would require at least 3,016 different actual equilateral triples satisfying the above eight-cell gate. The value 3,882 here is a conditional stress test, not a graph incidence theorem.

Use r_T=⅓1−1_T. These centred native charge-three fields have squared norm 22 and satisfy r_U·r_T=|U∩T|−11. All m neighbours U of a fixed T at overlap 19 have the same signed residue as T: 8≡1 mod 7, and among the eight norm-one directions of the anisotropic plane only its identical direction has product +1. Each signed sector has n_i+24≤79 sets including T, so m≤78. Products at the same signed residue and the physical intersection spectrum show that any two neighbours have overlap 5,12, or 19. Put d_U=r_U−r_T, a neutral norm-28 integer field of residue zero. For different neighbours d_U·d_V equals |U∩V|−5, and d_U·r_T=−14. Thus for integer s and X=E₁₉−E₅, the excess of opposite 19-pairs over 5-pairs within this chosen neighbourhood,
```
‖Σ d_U+s r_T‖² = 28m+14·binom(m,2)+14X−28ms+22s².
```
This is the centred form of a genuine native field: after shifting the constant, its raw charge is 0 or ±3 according to s mod 3. A nonzero neutral representative has squared norm at least 22; the minimum charge-three squared norm is 33 at this endpoint, and centring removes 11. Hence if nonzero the displayed even integer is ≥22 and congruent to s² mod seven. For s=0,…,6 mod seven its exact necessary minima are respectively 28,22,32,30,30,32,22. A zero vector would have 3|s from its integral coordinates, and 22s−14m=0 by taking its product with r_T; we allow cost zero in this case. For each 0≤m≤78 the checker selects the best bound among s=0,…,54 and verifies 2X≥7m−88, using integrality of X. Sum over the 412 centres. Every equilateral triple contributes three positive incidences and the negative incidences sum to W; Σm=2J₁₉. This is a necessary demand, not an upper bound on τ or an exclusion of N=412.

Run from this directory: `python3 -I -B verify.py`. Only Python's standard library is required. The complete integer certificates are checked against regenerated physical neighbour patterns; there is no optimizer, floating point, sampling or network access in replay.
