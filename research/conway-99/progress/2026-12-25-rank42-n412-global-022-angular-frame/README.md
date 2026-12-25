# A whole-inventory angular demand from the 110 actual 022 fields

Zhang, Yongxian

Assume the selected rank-42, determinant-49, no-Fano, G333=412 endpoint with (M,S)=(0,1), no 222 and one extra 123. This is a bound on **all** 110 genuine, unoriented 022 axes, with no hypothesis about angle nine, any particular common blank, or the number of edges on a shore. Denote by D_j the number of unordered distinct axis pairs of absolute inner product j. Then
```
D6 + D7 + D8 ≥ 128,
3D5 + 5D6 + 7D7 + 9D8 + 11D9 ≥ 5438 − 2ab ≥ 3926.
```
The two orthogonal pairs of residual lines contain respectively a,a and b,b axes; a+b=55. These are necessary inventories, not upper bounds or an exclusion of the endpoint.

## Inputs and the actual sector geometry

The [signed sector identity, §3](https://github.com/mxym/math/commit/4e9f2e1081a3a3d8e1e36f8f0980f466936a93fb) at h=0,p=1,B=0 gives four unoriented neutral sectors of sizes 27.5±α. In the coordinate chart of its checker the ordered representatives (1,2),(1,5),(2,1),(2,6) have signs +,−,−,+ (up to changing α to −α). Orthogonal pairs therefore have the same size. Neutral signed opposite populations agree, so these are counts of actual axes, not twice that number. The [center and angle results](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) give genuine unit axes with square 22, absolute inner products at most 9 for distinct axes, and the anisotropic residue plane. The graph parameters are (99,14,1,2), with negative eigenvalue −4 of multiplicity 44. We also use absence of the genuine 125 and 127 shells, and that charge one has square at least 23.

In the original plane chart c the congruences on a field g of charge A read 6c²=9g²−11A² and, between neutral fields, 6c·d=9g·h (mod 7). Divide by nine and take an orthonormal basis for the form (6/9)c·d; (1,2) and its perpendicular have norm one for it. Write ρ for the resulting linear, physically normalized neutral residue. Its norm-one circle up to sign consists of
```
(1,0),(0,1)       and       (2,2),(2,−2).
```
Charges and neutral residues add; station fields and the all-ones vector have zero auxiliary residue. For example 9d_i²−11=196, and anisotropy forces zero. Charge-one g has g²−23 ≡ ρ(g)² mod 7 with the same normalized chart, since 11/9≡23. Choices of common orthogonal coordinates do not assume any graph automorphisms. Orient each axis once in the four written directions; the frame and the demand are invariant on changing its sign.

## Each orthogonal sector pair needs many actual high contacts

For either orthogonal sector pair let n be its population, n=2a or 2b. Its physical Gram matrix is
```
G = 21 I + diag(J,J) + 7L.
```
Here L is a symmetric signed simple adjacency: within a sector the products are −6,1,8 (with diagonal 22); between the two sectors they are −7,0,7. Thus precisely the off-diagonal angles 6,7,8 are its actual edges. Across the two different orthogonal pairs none of those three angles occurs. All axes are neutral −4 eigenfields, so rank G≤44. On ker G the Rayleigh quotient of L is at most −3. By the variational principle L has at least m=max(0,n−44) eigenvalues ≤−3. Its zero trace, square trace 2E, and Cauchy for the remaining n−m eigenvalues give
```
2E ≥ 9m + 9m²/(n−m) = 9nm/44     (n>44).
```

Two elementary degree refinements are needed for the integer total. Let d_i be degrees and P the orthogonal projector onto the spectral subspace of L for eigenvalues ≤−3, of dimension r≥m. Because (−LP)_ii≥3P_ii while P is a projector,
```
3P_ii ≤ ∑_(j~i) |P_ij| ≤ sqrt(d_i(P_ii−P_ii²)).
```
Thus m≤∑ d_i/(9+d_i). Secondly delete all vertices of degree at least four; interlacing loses at most their number of eigenvalues ≤−3. A signed, connected subcubic remainder can contribute such an eigenvalue only at exactly −3, only when the entire component is cubic, and with multiplicity at most one. Indeed its absolute adjacency has spectral radius at most three and strictly less in a noncubic connected component by Perron–Frobenius. At equality a signed −3 eigenvector has absolute values proportional to the positive Perron vector; its signs are uniquely determined after choosing one entry, by equality in the triangle inequalities on each edge. A remaining cubic component uses at least four originally cubic vertices. Consequently m≤∑ g(d_i), with g=0 for d≤2, g(3)=1/4, g=1 for d≥4. For d=0,...,109 direct rational arithmetic gives
```
d/(9+d) + (3/143)g(d) ≤ (21/286)d + 5/143.
```
Combining the two inequalities yields E≥(146m−5n)/21. Taking both integer ceilings in each block and minimizing their sum over a=0,...,55 gives **128**. At a=27 the separate lower bounds are 57 and 71; a=26 gives 44 and 84. This does not identify how that count splits among 6,7,8.

## A true charge-one field at each of the 99 physical vertices

Put F=Σ_axe q qᵀ; then F1=0, tr F=2420 and F is supported on the real −4 eigenspace. With station d_v=3e_v−1_N(v), the true field
```
Δ_v= F e_v − 8d_v − 1
```
has charge one: the all-ones vector has charge −9. The station pairing on neutral fields gives (F e_v)·d_v=7F_vv. Using d_v²=23 and d_v·1=−11 gives
```
∥Fe_v∥² = 112F_vv −1395 + ∥Δ_v∥².
tr F² = 135212 + ∑_v (∥Δ_v∥²−23).
```
On the other hand, cross-pair absolute products are 2,5,9 by their residues and the angle bound. Starting from off-diagonal baseline squares 1 in the same sector, 0 in the perpendicular sector and 4 across the two orthogonal sector pairs gives
```
tr F² = 59180+28ab +14W,     W=3D5+5D6+7D7+9D8+11D9.
```
This second expression counts both off-diagonal orders. It already gives more than the rank-only bound tr F²≥133100, without requiring D9>0.

## The nonnative mod-seven columns cost at least 96 more square units

Put φ(v)=ρ(Δ_v)=Σ_q q(v)ρ(q). Let R have columns ρ(q) and Q physical columns q. Modulo seven QᵀQ=RᵀR. The equal sector sizes give RRᵀ=(a+8b)I=55I=−I. The 99-by-two matrix Φ=QRᵀ has rows φ(v); ΦᵀΦ=(RRᵀ)²=I, so its columns are independent. All eight projective linear forms h(v)=t·φ(v) give nonzero graph fields over F7 with A_graph h=3h and Σh=0. The latter follows either from neutrality or from 14−3≠0 mod 7.

We prove that **every** such nonzero mod-seven eigenfield has support size s≥12. For p in its support S write d_p for its induced degree here only and b_y for the number of support neighbors of y. Every support vertex has induced degree at least one since 3h(p)≠0. No exterior vertex has exactly one support neighbor, since its sum must be zero. Counting common neighbors of p and the other s−1 support vertices gives exactly
```
∑_(y~p,y outside S) (b_y−2) + ∑_(y~p,y in S) (d_y−1) = 2s−16.
```
Both sums are nonnegative. In particular s≥8 and d_p≤2s−15 by using any support neighbor of p. At an exterior vertex with exactly two support neighbors their values are opposite. Put t_p=# of support vertices with value −h(p); each such vertex has at most two common neighbors with p. Thus
```
2t_p ≥ 30−2s−d_p + ∑_(y~p,y in S)(d_y−1).
2M ≥ s(30−2s)+∑_p d_p(d_p−2),       M:=Σ_p t_p.
```
For s=8,9 the first inequality forces every occurring sign to have at least 7,5 opposite occurrences respectively, impossible. For s=10 the second gives M≥45 since d(d−2)≥−1. Unless all values are from a single antipodal pair, the maximum is at most 40 (the split 9+1 into magnitude classes); each class of size k contributes at most 2 floor(k²/4). With one class ±c, the equation at every occupied vertex requires its signed induced-neighbor count to equal ±3 mod seven, so d_p≥3. This makes 2M≥130 but M≤50. For s=11 the second requires M≥39 and the first requires every value to have an opposite, since d_p≤7. One class alone must have counts 9:2 or 2:9 because their difference is odd and zero modulo seven; it gives M=36, too small. With multiple classes all have size at least two. Other than 9+2 every such partition has M≤36, attained at best by 8+3. The size-two class in 9+2 must itself have opposite values, and Σh=0 forces the nine counts in the large class to be 8:1 or 1:8. This gives M=18 including the small class, also impossible. This exhausts s≤11.

Let u be the number of nonzero vector rows φ(v). Each such row occurs in seven of the eight scalar supports; hence 7u≥96, so u≥14. Each individual projective line of φ-values contains at most u−12 rows, by applying its perpendicular form. Of the eight projective lines in the normalized anisotropic plane, four have nonzero **square** norms and four nonsquare norms. Indeed the square norm lines are precisely the norm-one circle modulo sign. A nonnative charge-one field costs at least 6 beyond square 23 since 125 and 127 are absent, and its square has the same parity as its coordinate sum −11. On a square-norm line the cost cannot equal 6, a nonsquare modulo seven, hence is at least 8. At most 4(u−12) nonzero rows can lie on nonsquare lines. Therefore the excess over all 99 physical fields is at least
```
6u +2 max(0,u−4(u−12)) ≥96     (u≥14).
```
This remains valid irrespective of the cost at zero residue. Substitution and integer rounding now give W≥ceil((135212+96−59180)/14)−2ab=5438−2ab; ab≤27·28=756 yields **3926**.

Run `python3 -I -B verify.py` for exact replay of the degree and global bounds, mod-seven residue lines, and exhaustive verification of all scalar histograms of size at most eleven against the necessary conditions. No optimization solver or sampled graph is used.
