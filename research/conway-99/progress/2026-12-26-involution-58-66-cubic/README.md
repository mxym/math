# Cubic orbit traces: induced involutions on 58 and 66 sites force respectively 15 and 16 even native directions

Zhang, Yongxian

For any induced involution f in an SRG(99,14,1,2), define its even native span as the span of P(e_i+e_f(i)) over its sites, where P=(27I−9A+J)/63 is the real −4 projection. **Every such involution on ≥58 sites has even native dimension ≥15; every such involution on ≥66 sites has dimension ≥16.** There is no complement-edge, native-pair, modular rank, or global symmetry assumption. This improves the unconditional 63-site threshold and supplies another independent-dimension threshold. It does not claim that any such graph exists or is impossible. For each lower threshold it suffices to check that even size and the next odd size: discard transpositions and pairs of fixed points to reach one of those two cardinalities without increasing the dimension.

The second-moment ledger is the [published 63-site proof](https://github.com/mxym/math/commit/349f21e7405ba88245e39a6c389a2044d3e05cc9). Notation: N paired/fixed sites O, n=99−N complement S with e internal edges, c transpositions, a adjacent transpositions, q=c−a, F=N−2c fixed vertices with t edges to S and e_F internal fixed edges. Let b count K₂,₂ contacts between transpositions, C the sum of their common S-neighbors, e_O=693−14n+e. Complete contacts involve only disjoint pairs of **nonadjacent** transpositions. The old ledger gives
```
C=2c−a−(14F−t−2e_F)/2−4b,
X=28N−27c−9a,  s₂=63X−[2nN+45(14n−2e)+81t+162C]/2.
```
Here X,s₂ are the trace and square trace of G=63P compressed to the ordinary even orbit space. Apply the earlier pair/fixed capacity inequalities, e≤floor(n(27+n)/18), X²≤k s₂ for contrary dimension bound k. At k=14 use a≤28 from the cited earlier 29-paired-edge obstruction. At k=15, a≤33 comes simply from the sizes 66/67. No assumption about possible SRG field inventories is involved.

## The cubic bound for the entire orbit space

Let L be the compression of A_O to the orthonormal orbit basis, v the vector of square roots of orbit sizes (vᵀv=N). Then G=9(3I−L)+vvᵀ. Set J₂=Σ_{i∈O}(3−deg_O i)². With p=N−c orbit coordinates, and tr L=a,
```
s₃ =729[27p−27a+9 tr L²−tr L³] +243J₂+27N(3N−2e_O)+N³.
(63X−s₂)² ≤(63k−X)(63s₂−s₃).
```
The last line is Cauchy on the eigenvalues weighted by 63−λ (all λ∈[0,63], pad zeros). If Q is the permutation matrix of f on O and B the S-by-O adjacency, then
```
z₂=tr(Q A_O²)=12F−2a+2N−t−2C,       tr L²=e_O+z₂/2,
tr(Q A_O³)=24a−z₂+4e_O−tr(B Q A_O Bᵀ),
tr L³=3T_O+tr(Q A_O³)/2.
```
Indeed A_O²=12I−A_O+2J−BᵀB, and the even-sector trace is half of the ordinary and permuted traces combined. The nonnegative last leakage is at least 2d_A, where d_A is the sum over adjacent transposition pairs of their single endpoint degree into S: each crossing incidence costs once through that pair's vertical edge. The full S-degree sum on transposition representatives is d_*=(14n−2e−t)/2. For a given d_A, bound J₂ below by balancing degree squares separately on F fixed sites (total t), a adjacent swaps (total d_A, twice), and q nonadjacent swaps (total d_*−d_A, twice); the summands are (d−11)². Minimize the **joint** lower price 243J₂+729d_A, not two incompatible estimates. An exactly known complement triangle count satisfies T_O=231−7n+e−T_S and 3T_S≥2e−7n by the seven matched edges in each vertex neighborhood.

## The adjacent-swaps subgraph

The a adjacent transpositions form a simple quotient H on the perfect matchings between pairs. Its triangle edges are disjoint, since mismatched endpoints already have both common neighbors in the two adjacent pairs; each triangle of H must lift to two untwisted graph triangles. If H has m edges and h triangles its compressed Gram is 18I−9A_H+2J. Apply the three moment inequalities of the 29-pair proof now at the observed a and contrary k. Each H degree is at most 13, and ≤2(m−3h) H degrees are odd, by deleting the edge-disjoint triangles. The minimum squared degrees at fixed even/odd populations is the balanced same-parity minimum, exactly computed. Bound the actual H domain further by 2h≤T_O≤2h+7(N−2a). Let L'=N−2a. If e_R and t_R count respectively edges within those remaining vertices and from there to S, then
```
2m=e_O−a−14L'+t_R+e_R,
e_F+4b≤e_R≤e_F+4b+2[binom(q,2)−b]+2qF,
max(t,14n−2e−26a)≤t_R≤min(14n−2e,t+28q−8b).
```
These are relaxed ranges; outside the complete contacts at most one matching connects any two swap pairs. Both descriptions must hold for the same actual graph.

## An extra bound from twisted quotient triangles

For any tuple there is a second rigorous upper bound
```
tr L³ ≤40a−3d_A+3T_O +3 floor(e_F/3)+12 binom(q,2).
```
Here are all contributions. Each adjacent swap has diagonal 1. The diagonal/self-edge and diagonal times squared off-diagonal terms in tr L³ sum to a+3(13a−d_A+f_A), where f_A counts fixed attachments to adjacent swaps; an attachment has quotient weight √2. Exactly f_A ordinary triangles use a vertical edge, as its common O-neighbor must be fixed. Thus 3T_O in the off-diagonal estimate initially loses 3f_A, canceling that term. All-fixed triangles contribute six each to tr L³ instead of three; there are at most floor(e_F/3). A triangle with two fixed vertices and a transposition cannot occur (the fixed edge would have two common neighbors).

For three distinct swapped orbits a matching cycle has one or both possible matching orientations on each cross edge. The untwisted choices lift to two actual triangles each, exactly accounting for their contribution in 3T_O; a twisted choice makes a surplus six. Two adjacent transposition vertices in such a triangle must have an untwisted product: the mismatched two endpoints already have both common neighbors, so cannot gain an intermediate one. Hence charge a twisted choice to a pair of nonadjacent transpositions present in its triangle. If those two are connected by a single matching, each twisted product uses a new common witness for each of the mismatched endpoint pairs; each has at most two common witnesses. A one-fixed/two-swap triangle can occur only on two nonadjacent transpositions (the neighbors of a fixed site form a matching). Its surplus is also six per single matching, and its fixed site uses the same mismatched endpoint common-witness budget. If the chosen swap pair is in a full K₂,₂, no fixed neighbor can attach to both. The other contacts of a three-orbit triangle are single matchings: full K₂,₂ contacts are disjoint. Now each third orbit giving a twisted choice also gives an untwisted one, using two common witnesses across the four genuine edges of that K₂,₂; there can be at most two such third orbits in all. Thus the aggregate number of surplus sixes is at most twice the number of nonadjacent-swap pairs, even with several admissible places to charge a triple. This accounts for every off-diagonal term. Use both cubic upper bounds, each with the same physical d_A where necessary.

## Exact all-adjacent endpoint

If q=0, let γ=(14F−t−2e_F)/2 be the number of fixed attachments. Each adjacent pair has at most one fixed neighbor. The matched pair attached to a fixed neighbor already consumes its local matching edge, so no other triangle containing a fixed site and a swapped vertex occurs. Consequently
```
e_O=a+2m+2γ+e_F,    T_O=2h+γ+T_F,
tr L³=a+6m+6γ+6h+6T_F .
```
Integer T_F ranges between zero and floor(e_F/3). To bound J₂ still more sharply put δ_i=deg_H i+1_{i attached}, whose sum is 2m+γ. Among the δ_i the number of odds differs from γ by at most 2(m−3h), again by deleting all H triangles. Balance the squares of δ_i across allowed odd counts and use 2Σ(δ_i−2)² for the swap contribution to J₂. This final parity is relevant at N=66.

`python3 -I -B verify.py` is a complete integer, standard-library replay. After the first cubic and H pairing filters respectively 84,0,8,0 tuples remain at N=58,59,66,67. The twisted bound leaves 30,0,7,0. Exact all-adjacent caps leave zero in all four domains. No lower bound on a noninteger numerical eigenvalue is used.

Independent standard-library cold replay passed all four cardinality endpoints 58,59,66,67, with final survivor count zero in every case. The 58 and 66 paired-subgraph/twisted stages were respectively 84→30→0 and 8→7→0.
