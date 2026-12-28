# A pentagon paid at nonedges forces exactly five Fano lines in the entire graph

Zhang, Yongxian

Assume the rank-38 fourth entry, including both surviving +125,+230 supports (regardless of 228). At a fivefold physical 016 square, consider the [mixed 5-cycle case](https://github.com/mxym/math/commit/42ab6f323670f1f3b60726800374ae6f9d96a5f6) and suppose each of its five red pairs has its two opposition sites **nonadjacent**. Then the whole graph has exactly five unoriented genuine Fano lines. Their light pairs, with an explicit choice of signs, have scalar product −2 at successive indices and +2 otherwise. In particular, on any candidate with total Fano population F≠5, each mixed fivefold square must spend at least one red pair whose two opposition sites are adjacent. This is not an exclusion of the entire fivefold mode or of either palette.

Let f_i, i mod 5, be the five ordinary fields, oriented alike on the same square and indexed around the red cycle. Their off-diagonal Gram values are 2 at cyclic neighbors, 4 at the other pairs. Write x_i,y_i for the opposed shared sites of f_i and f_{i+1}, with f_i(x_i)=+1, f_i(y_i)=−1. Both f_{i+1} signs are reversed. By hypothesis x_i is nonadjacent to y_i. Put d_z=(3I−A)e_z and
```
F_i=d_{x_i}−d_{y_i}−f_i+f_{i+1}.
```
The station difference has squared length 42, since d_z²=23 and the product at two distinct nonneighbors is 2. The source difference has squared length 28, and their product is 28 by d_z·f=7f(z). Thus F_i is an actual integer neutral of squared length 14, a genuine Fano; equivalently this is the established [nonedge-opposition Fano transfer](https://github.com/mxym/math/commit/7c0df399a84cfdd0f50989c4565c2e98bfd6f91c). There is no arbitrary independent sign choice in this formula.

Every station d_z pairs to a multiple of 7 with every actual integral neutral field. Thus
```
F_i·F_j ≡ (f_{i+1}−f_i)·(f_{j+1}−f_j)  (mod 7).
```
For distinct indices the latter is −16 at cyclic neighbors and 2 at distance two. In neither case is it zero modulo 7, so no two Fano directions coincide up to sign. Distinct physical Fanos without genuine 026 have actual products ±2 or ±4; their four residues are distinct. Hence F_i·F_j=2S_ij, where S_ij=−1 at distance one and +1 at distance two.

For any sixth distinct Fano H let t_i=H·F_i/2∈{−2,−1,1,2}. The source differences telescope: ΣF_i=Σ(d_{x_i}−d_{y_i}). Pair with H and reduce modulo 7 to obtain Σt_i≡0. We also use the [rank-free obstruction to an incoherent triangle with one heavy edge](https://github.com/mxym/math/commit/9d02c84c56f0b55fabde690c186d2289bd8c14ae). If |t_i| differs from |t_j| then exactly one of the triangle's three products is heavy (absolute value four): F_i,F_j are light. Necessarily S_ij t_i t_j>0. No one of the 4⁵ integral choices satisfies these two tests, as the attached exhaustive 20-line checker verifies. Thus all Fanos are precisely the five already constructed.

By the [actual 123 difference-root theorem](https://github.com/mxym/math/commit/912c2417379dd031cdf13f07fecbe7c7936226d0), each edge-opposition pair spends two distinct positive-edge-bearing genuine 123s, and those bills cannot repeat across pairs. A red pair can share only one entire square, so for F≠5 the total number of mixed fivefold squares is at most E123/2. Keeping the existing five-pair payment as well gives M5≤min((N_Be+N_Bn)/5,N_Be) in that case; this is a simultaneous bound, not an additive withdrawal from the same bank.

Run `python3 -IB verify.py` (standard library only).
