# At actual price 212, at most 37 exceptional stations and at most seven real negative modes

Zhang, Yongxian

This concerns precisely the no-Fano, determinant-49, rank-42 selected N333=412, (M,S)=(0,1) frame of [the station theorem](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a). Assume **physical** E=212. This paper does not assume the radial cost equals 212, and does not exclude the full price or face. Let D=3I−A, d_i its columns, Δ the shifted 022 frame, K=Δ²−D² and e_i=K_ii. Native station columns have charge one, squared norm 23+e_i. They and the unique extra minimum field s exhaust the distinct 123 fields. Write φ_i for the two realized residues, c_i=(0,8,16,10,18,12,6)[||φ_i||² mod 7] and z_i=(e_i−c_i)/14. These z_i are nonnegative integers. The fixed extra s has six positive unit sites independent, seventeen negative unit sites inducing a single edge, all others zero, and As=−4s−2·1. Write L for the sites in true mutual station pairs, including fixed sites, f their involution. K vanishes on those columns. Every column of K is a real minus-four eigenvector. None of these definitions require low price; see also [231-triangle frame](https://github.com/mxym/math/commit/918f5d04a0987d36818a3d8c7e99f89bb41cd59c).

## Exact support prices

By [the radial lower bound](https://github.com/mxym/math/commit/1b0c07f6f256d866e063ad2b587a865c6b1ff456) C=sum c_i is 170,184,198 or 212. H is the u sites with c_i>0 (the two-coordinate form is anisotropic). Then u≤floor(C/6) and for C=170 its u=28 endpoint was [excluded](https://github.com/mxym/math/commit/2da9b9047b2864545748a0919a253a5f143d1225). Hence u≤27,30,33,35 respectively. At most three units of total surcharge z occur, each e_i≤60.

If Δ_x=d_y, symmetry forces Δ_y(x)=3. When e_y=0 the column of y must then be d_x since no other minimum field has that value at x. Thus a nonmutual source x can only point at a positive-price y. For b distinct such sources J, the true charge 1−b field Δ_y−Σ_(x∈J)d_x has squared norm
```
23+e_y−25b+2b²−14 edges(J).
```
Indeed Δ_y·d_x=7Δ_y(x)+2=23, d_i·d_j=2−7A_ij for i≠j. For b=1 this difference is nonzero, of neutral minimum norm 22. For b=2,3 the native charge floors are 23 and 28. Therefore e_y≥22,42,62 respectively; b≥3 is impossible by taking three. A site with c_y>0 pays b≤z_y, as c_y≤18. A positive-price site with c_y=0 pays both itself and its incoming sources: 1+b≤z_y (use e_y≡0 mod 14). Every site other than L and the sites of Δ_i=s is of one of the preceding kinds. If q is their number, summing gives q≤u+(212−C)/14, i.e. q≤30,32,34,35 respectively.

## The unique extra cannot have three copies

Let S={i:Δ_i=s}, m=|S|, b=|L|=99−q−m. Take m≥3. Symmetry over S gives a common value s(i) for i∈S. For j∈L, s(j)=Δ_i(j)=d_f(j)(i)=−A_(i,f(j)); i cannot equal f(j) in L. Thus S has one identical L-neighborhood for all its vertices; its size ℓ≤1, as a common pair of neighbors has at most two common neighbors. Precisely ℓ of the negative sites of s are in L, none of its positive sites. For a positive site p, Δ_p(i)=1 on S. Each integral charge-one h=Δ_p has Σ h=−11 and Σ h_j(h_j+1)=12+e_p. Hence 2m≤12+e_p. Summing across six distinct p gives m≤23. For disjoint L and S, the operator A+I/2 equals 29/2 on constants and has norm 7/2 on their perpendicular space. Its exact mean/centered Cauchy bound implies
```
m(29b−198ℓ)² ≤49 b(99−m)(99−b).
```
For q≤35, 3≤m≤23, ℓ≤1 this leaves only m=3,4 (the short checker uses no floating point).

Every i∈S contributes 14−ℓ−deg_S(i) neighbors in the q slots. Two vertices in S have 2−A_ij common neighbors; subtract their ℓ common L neighbors and common neighbors in S. Bonferroni therefore bounds the size of their union below by
```
m(14−ℓ)−(2−ℓ) binom(m,2)−edges(S)+Σ_(i∈S) binom(deg_S(i),2).
```
The final two terms cost at most floor(m/2): removing at most one edge per conflicting edge-pair leaves a matching. For m=4 the union already needs at least 42 q slots. For m=3 equality q=35 is necessary, and *every* q site belongs to this union. If S is positive, it is independent and the bound then requires at least 36. If S is negative, at least 17−3−1=13 other negative sites are in the q slots but only one negative-negative edge exists. If S is zero, at least 17−1=16 negatives are in the q slots. A zero site z has exactly t_z+2 negative neighbors, t_z its positive-neighbor count. The corresponding positive pair budget Σ_(s(z)=0) binom(t_z,2)=9 follows from the unique-extra incidence computation [here](https://github.com/mxym/math/commit/1cd23a808cd7bdc2e28196001a74a7c43f9d652b). Hence for three zero sites Σ t_z≤9, supplying at most 15 negative neighbors, impossible. This proves m≤2, i.e. n=99−|L|=q+m≤32,34,36,37 at the four radial costs.

## Real rank

If n≤36 then eight independent minus-four fields cannot be supported there. In the remaining n=37 case necessarily q=35 and m=2. Both sites of S have identical L-neighborhood of size at most two (a pair has at most two common neighbors). Each thus has at least 12 neighbors in the 37 sites. Since the 14 neighbors of each vertex form seven disjoint edges, this gives at least five entirely internal triangles through each of the two vertices. At most one of those triangles coincides, so there are at least nine internal triangles. However the [unrestricted eigenspace moment theorem](https://github.com/mxym/math/commit/bd1df341a5f7c5cffc498367d474ea1e97b13651) gives at most four triangles on 37 sites carrying eight independent real minus-four fields. Thus rank_R K≤7 at physical E=212. This uses a real support obstruction, not an unproved identification of physical rank with the two-dimensional modulo-seven residue plane.

Independent cold replay PASS: all four radial container bounds and finite mixing/s-site inequalities, exit status 0. This remains conditional on physical E=212.
