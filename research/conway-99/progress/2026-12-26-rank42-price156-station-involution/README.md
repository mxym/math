# At the N412 price-156 endpoint the station frame is involutive off at most 28 sites

Zhang, Yongxian

Assume precisely the selected determinant-49, rank-42, no-Fano N333=412 (M,S)=(0,1) face and frame hypotheses of the [twenty-station theorem](https://github.com/mxym/math/commit/9ac2d6efee74205e1aabaacff5589528c512ca69). Put D=3I−A, F=QQᵀ, Δ=F−8D−J for the 110 actual unoriented 022 axes, e_x=||Δ_x||²−23 and E=Σe_x. This theorem is conditional on the whole physical price E=156, not merely on the radial relaxation C=156. Write H for the sites of nonzero station residue φ_x and u=|H|. Define S={x:Δ_x=s}, where s is the unique extra 123, and L for the sites whose columns are original station fields.

1. H,S,L partition all 99 sites. There is an involution f of L such that Δ_x=d_{f(x)} there. It preserves the graph induced on L. In particular every original station appearing anywhere here as a frame column is paired back, not merely a map from one site to some other site. The number m=|S| is at most two. If m=2 then u≥24. The exceptional part C₀=H∪S thus has size n≤28.
2. The integer symmetric matrix K=Δ²−D²=F²−112F+441D+49J is zero off C₀×C₀, all its columns are actual −4 eigenvectors, K_xx=e_x, and modulo seven K=ΦΦᵀ has rank **two**. Thus the underlying *real*, and not only modular, graph contains at least two independent integral −4 eigenvectors supported on the very same at most 28 sites. On L the remaining operator is explicit: F d'_x=56 d'_x+7d'_{f(x)} with centered marks d'_x=d_x+1/9. (Here 1 denotes the all-ones vector.)
3. If B=Δ[C₀,C₀] and A₀=A[C₀,C₀], then B commutes with A₀ and K[C₀,C₀]=B²−(3I−A₀)². Eigenvalue −4 has multiplicity k between two and six in A₀. The upper limits by n=20,...,28 are (4,4,4,5,5,5,6,6,6). This does **not** prove E=156 is impossible, or that the induced graph alone has exactly two kernel directions.

## Pairing the true columns

The cited rank-42 price theorem gives u≥20 and the sum C of the minimum radial costs (8,16,10,18,12,6 at nonzero norms 1,...,6) at least 156, with each e_x at least its radial cost. Under E=156 all these inequalities must be equalities. Hence u≤26 since each nonzero costs at least six; every column norm is ≤41. Each zero-residue column has norm 23 and charge one, so is one of the 99 d_y or the unique extra s. On this face s is signed unit, with six positives and seventeen negatives, as in the [unique 123 theorem](../2026-12-25-rank42-unique123-high-footprints/). Every nonzero integral neutral −4 field has square at least 22, by the [saturation theorem](../2026-12-25-rank42-integral-field-saturation/) and the raw shell exclusions on this face.

If Δ_x=d_y then Δ_y(x)=3 by symmetry. The charge-one graph equation gives Δ_y·d_x=7Δ_y(x)+2=23, and hence ||Δ_y−d_x||²=e_y≤18. This is the square of a neutral integral field, so Δ_y=d_x. Injectivity on original columns and the involution follow. For x,y in L, symmetry further gives A_{f(x),y}=A_{x,f(y)}; hence f preserves induced adjacency. For i in S and x in L, s(x)=−A_{i,f(x)}, independent of i. Thus all points of S have exactly the same neighbors in L.

## Bounding repetition of the sole exceptional 123

If m>0, any of the six positive points p of s has Δ_p(i)=1 at all i∈S by symmetry; hence m≤||Δ_p||²≤41. Suppose m≥2, and let ℓ be the common number of neighbors in L of an S point. The common-neighbor bound of two gives ℓ≤2. If m≥3, two such common neighbors would themselves share at least three S points, so ℓ≤1. The number of edges from S to L is exactly mℓ.

On the space perpendicular to the constant vector the symmetric operator T=A+I/2−(29/198)J has eigenvalues ±7/2 and T1=0. Apply Cauchy–Schwarz to the two centered indicators of the **disjoint** sets S and L; if |L|=b=99−u−m, this gives exactly
```
m(29b−198ℓ)² ≤ 49 b(99−m)(99−b).
```
For every 20≤u≤26, 3≤m≤41, 0≤ℓ≤1, the displayed inequality fails, by exact integer calculation. Thus m≤2. If m=2 with common L-neighborhood size ℓ, write a∈{0,1} for their adjacency. Each has 14−a−ℓ neighbors in H; their common H-neighbors number 2−a−ℓ. Their union therefore uses 26−a−ℓ≤u points of H and ℓ≤2−a, implying u≥24.

## Actual small integral eigenspace and its size

All charges are one, so AΔ=−4Δ−2J and Δ1=−11·1. Also D²=7D+2J, ΔD=7Δ+2J, F1=0, DF=7F. Expansion proves the displayed K polynomial, K1=0 and AK=−4K. Its diagonal is e_x since every d_x has norm 23. For each paired x∈L, Δ²e_x=Δ d_{f(x)}=7d_x+2·1=D²e_x. Hence K is literally zero off C₀, not just divisible by seven there. Modulo seven QᵀQ=RᵀR gives F²=ΦΦᵀ. Since ΦᵀΦ=I this has rank exactly two in characteristic seven, so the ordinary rank is at least two as well. The formula for Fd'_x follows from Fd'_x=7Fe_x and the expression for Δ_x.

Writing X=A[L,C₀] and P for the permutation matrix of f on L, the off-diagonal block Δ[L,C₀] is −P X, with P symmetric and orthogonal. The C₀ block of AΔ=ΔA therefore implies A₀B=BA₀, since both cross terms are −XᵀP X. The corresponding quadratic cross terms of Δ² and D² are both XᵀX, proving the small-block identity. In particular every nonzero K-column restricts to a −4 eigenvector of A₀ (which also satisfies the original outside zero-neighbor equations).

For completeness, with n=|C₀|, average internal degree d=2e/n, the +3 upper spectral bound on centered indicators gives d≤3+n/9. If A₀ has eigenvalue −4 with multiplicity k≥2, its largest eigenvalue λ is at least d and at least 4k/(n−k) by the zero trace. With λ and the k entries −4 fixed, use Cauchy on the n−k−1 residual eigenvalues, obtaining
```
2e≥16k+q²+(4k−q)²/(n−k−1),   q=max(d,4k/(n−k)).
```
The right-hand expression in λ increases for λ≥4k/(n−k). The exceptional k=n−1 is impossible: it would require λ=4(n−1)>n−1 in a simple graph. The exact integer e sweep gives the stated six-dimensional ceiling. No root multiplicity or numerical eigentest is used.


Run `python3 -I -B verify.py`. Independent exact arithmetic replay: PASS, 546 integer mixing exclusions and all nine small-order spectral ceilings.
