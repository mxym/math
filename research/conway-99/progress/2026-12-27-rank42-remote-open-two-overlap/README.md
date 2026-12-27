# Remote-endpoint open pairs exclude the entire neutral two-overlap t=4 case

Zhang, Yongxian.

**Result.** On the selected rank-42 determinant-49, no-Fano N333=412, (M,S)=(0,1), E=C=212, (u,m,n,r)=(35,1,36,7) face, a neutral anchor p with four ordinary neighbors cannot have exactly two of them in the ordinary negative shore F=f(C). This excludes the whole two-overlap case (independent or not), not the remaining one-overlap/disjoint cases, the other t values, or the entire graph.

## Remote-endpoint lemma

This argument does not use the small spectrum, the signs, the mod-seven model, or the numbers of sites. Split a hypothetical SRG(99,14,1,2) into physical X and ordinary O. Fix p in X, C=N(p)∩O, U=N(p)∩X, and put R=X−({p}∪U). For an induced ordinary involution f let F=f(C), I=C∩F, Z=C∪F, Y=X∪Z, W=V−Y. An open pair consists of two nonadjacent vertices of Y with exactly one common neighbor in Y; its second common neighbor is a unique outer witness in W. Write R_Y for the number of such pairs.

For j∈C let S_j=(N(j)∩Y)−{p}, m_j=|S_j|, and define
```
G_j = Σ_{v∈S_j} |N(v)∩R| − m_j(m_j−1).
```
At least G_j actual open pairs have endpoints j and y∈R. Indeed, for y∈R write k_y=|N(y)∩S_j|. On neighbors of j the sum of k_y is ≤2e(S_j) since such y belong to S_j. On nonneighbors of j, k_y is its full common-neighbor count with j inside Y (y is not adjacent to p) and belongs to {0,1,2}. At most binom(m_j,2)−e(S_j) of these nonneighbors can have k_y=2: their associated pairs in S_j are nonadjacent since they already have common neighbor j, and no pair can be associated twice since μ=2. Subtract those two losses from Σ_y k_y=Σ_{v∈S_j}d_R(v). This proves the claim even if its right side is negative.

For any L⊆C, the [named-endpoint transfer](https://github.com/mxym/math/commit/cd5542ef5b012549496763a1fbffc50bcf8a1f43) gives the following additive price:
```
R_Y ≥ |W| + |{z∈W : N(z)∩(C△F)≠∅}|
          + Σ_{j∈L} G_j − clash(L),
clash(L) = |{z∈W : N(z)∩F is a singleton in I∩L, N(z)∩F ≠ N(z)∩C}|.
```
At z, the p-centered pair has named set N(z)∩C, with both endpoints in N(p). The additional reflected pair is counted only when the named sets differ and has named set N(z)∩F. None of the new pairs (j,y) can be the p-centered one since y∈R. A reflected pair collides only if its named set is exactly {j}. Only then is j in I; at most one previously selected reflected pair is counted at a given z. The three endpoint sets L=C, I, C−I suffice for the certificate.

A stronger variant, not needed for the numerical exclusion, weights G_j twice for j∈L−I. In those private singleton-name bins the actual new (j,y) pairs are distinct from the entire p-centered price in the same bin. Transport the **bin counts**, via (z,{j})↔(f(z),{f(j)}); the bijected bin names are F-private, where no p-centered pair has that name. Already charged reflected copies in those bins correspond to the p-centered copies in the C-private bins. Thus each excess copy in a private singleton-name bin is available twice; this does not posit a permutation of physical points or a canonical image of any individual pair. The optional nine-vertex validation checks both versions.

## Single certificate for the seven spectra

The [upstream reduction](https://github.com/mxym/math/commit/bcb8595c8da99b6041d353ad2900f56a72f8683c) already excludes the edge case and forces, in the independent case, B(p)=2 and seven possible (e_Y,T_Y):
```
(143,14) (144,14) (144,15) (145,15) (145,16) (146,16) (146,17).
```
For v≠p, with h=d_X, c=d_C, we have d_R=h−2+c: the common-neighbor count with p is d_U+c=2−[v adjacent to p]. For L=C,I,C−I the sum defining G_j is consequently linear in the old site census: sum (h−2+c)d_L on Y−p and subtract Σ_L(h_Y−1)(h_Y−2). In the first two rows the collision flag at an outer site is precisely (d_F,d_I,d_C)=(1,1,2). The third has no collision. Our proof uses only the conservative, undoubled inequality. The previously valid full collection of site and spectrum columns is imported with its original numerical order unchanged. The appended equality says that all station counts and both unit-total spectral selectors sum to 99+1+1. One integer separator strictly excludes all seven formal spectra simultaneously. No sample-specific adjacency pattern or special heavy-site assumption is required.

The verifier runs a separate nine-vertex rook-graph enumeration (also λ=1, μ=2); at fixed p it checks 635 induced-ordinary involutions and 3,511 L subsets, including 160 proper/noninvariant instances and 48 private-doubling improvements. This is a test, not the proof of the general lemma. For the actual order-99 case there are 468 physical and 52 union-spectrum selectors and 3,898 total columns checked exactly, with strictly positive priced RHS 922. No optimizer is called.

Run `OPENBLAS_NUM_THREADS=1 python3 -I -B verify.py PATH_TO_ALL_MINUS4_SIX_AT_LEAST33 PATH_TO_FULLSTAR_OPEN_LADDER PATH_TO_NEUTRAL_TWO_OVERLAP`. Use the first two dependency directories specified in the upstream two-overlap README; the third is that published package. Only NumPy and SciPy sparse arithmetic are required.