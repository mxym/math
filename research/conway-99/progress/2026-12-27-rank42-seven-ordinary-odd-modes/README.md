# Seven antisymmetric ordinary +3 directions from the even spectrum and the triangle budget

Zhang, Yongxian

Assume the selected rank-42 determinant-49 no-Fano N333=412 (M,S)=(0,1) face with E=C=212, u=34,m=1, real defect rank seven. Let S be the 35 exceptional stations, and take either remaining edge/triangle level (117,0) or (118,1). Let f act on the 64 ordinary sites O as in the [paired stations theorem](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a) and b be the native 49-eigenvalue multiplicity of the physical 022 frame. Then **b≤22**. In order of the possible ordinary fixed counts F=2,4,6,8,10, respective upper bounds on b are **22,22,22,21,20**. In either layer there are at least **seven independent genuine +3 eigenvectors of the 99-graph supported on O and odd under f**. This does not assert that f extends to a graph automorphism or that either layer is excluded.

Write T=(64−F)/2 for the number of ordinary swaps, n=64−T. The weighted orthonormal even and odd ordinary coordinate sectors have dimensions n and T. Set a to the number of adjacent swapped pairs, c to the fixed-induced edge count, q to the number of contacts from fixed sites into S, v to the number of S points touched by those contacts. Use all the necessary scalar constraints of the [five-parameter fixed-set theorem](../2026-12-26-rank42-ordinary-odd-modes/). In its notation d'_x is the centered field of station x and the frame sends it to 56d'_x+7d'_{f(x)}. Therefore the symmetric coordinate combinations map under e_x↦d'_x into eigenvalue 63, of dimension 37−b; the antisymmetric combinations map into 49, of dimension b. Here the dimension sum 37 follows because the residual seven directions are the nonsingular part of K and no residual eigenvalue is ±7 after shifting by 56. On the codimension-one zero-sum subspace of the even combinations the centering disappears and the map is just 3I−A. It has at least z=n−1−(37−b) independent kernel vectors. They are genuine 99-graph +3 fields supported on O. The odd combinations all have sum zero and give at least T−b more in the odd sector. We use the even multiplicity to constrain b.

Put C=A[O,O] and X=A[O,S]. Then C²=12I−C+2J−XXᵀ. In the two sectors write C_+,C_-; f commutes with C. The traces are **a,−a** (a swap contributes its adjacency with its mate). For an ordinary swap with endpoints x,y the normalized odd vector (e_x−e_y)/√2 has squared image under Xᵀ equal to q_x−n_xy, where q_x=q_y is their common exterior-to-S degree and n_xy counts simultaneous neighbors in S. The swap degrees sum to (D−q)/2 with D=490−2e. If H is the sum of n_xy, then
```
tr C_-² = 12T+a−(D−q)/2+H.
```
There are E_O=203+e edges and e−t−14=103 triangles in O by inclusion-exclusion on the unique triangle of every graph edge. Only E_O−309=11 or 12 ordinary edges have their triangle apex in S. For an adjacent swap, an ordinary apex would be unique and hence fixed. At most m=(14F−q−2c)/2 such pairs can have a fixed apex, as each uses two fixed-to-moved edges. Thus h=max(0,a−m) must not exceed 11 or 12 respectively, and H≥h. In particular
```
tr C_+² ≤ 2E_O−12T−a+(D−q)/2−h = U.
```

The all-ones ordinary test vector is even, so the largest C_+ eigenvalue λ is at least λ₀=2E_O/64, strictly above 3. Remove this one eigenvalue and z eigenvalues equal to 3. The r=n−z−1 remaining eigenvalues are all at least −4 by interlacing, and have sum a−3z−λ. Their squared sum is at least (a−3z−λ)²/r. Necessary inequalities are therefore
```
a ≥ λ₀ + 3z − 4r,
U ≥ λ₀² + 9z + (a−3z−λ₀)²/r.
```
For the second inequality the right side is increasing in λ≥λ₀: (r+1)λ₀>a−3z throughout the integer domain, checked by multiplication. The finite checker sweeps the full previous feasible domain along with all b=18,…,26 allowed by the original trace-square Cauchy bound, so its upper bound does not need the separate determinant exclusion of b=26 or the separate lower endpoint theorem. In both layers the b caps by F are as claimed. The minimum T−b over these integer bounds is seven. At b=22 the five-parameter test leaves respectively 13,922,1566 formal tuples for F=2,4,6 at 117/0; and 21,1025,1622 at 118/1. These are necessary integer records, not graph realizations.

Run `python3 -I -B verify.py`; exact integer arithmetic, standard library only.
