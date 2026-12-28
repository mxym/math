# An odd finite character times a real 018 split vector at every 020

Zhang, Yongxian. Assume rank 38, with no marking-absence condition. For actual unoriented 018-pair counts and actual four-corner boxes in the original 221-coordinate convention,
```
312 a8 + 20 V(16,20,36) - 8 V(20,22,30) + T1 - 48 T0 >= 0.
```
Here T0 and T1 count (20,24,28) boxes whose norm-28 direction is respectively original-native and nonnative, not necessarily signed-unit. No upper bound for the multiplicity of a third box is assumed. This prices real splits and is not a nonexistence result.

Fix a sign of a genuine 020 v. Its decompositions into actual 018s, with summands unordered, are v/2 ± p, with p orthogonal to v and p²=13. Choose either sign of p. The actual finite residual space is six-dimensional with square determinant. Since v has nonsquare norm 6, its perpendicular is a nondegenerate five-space with nonsquare determinant and may be modeled by six times the standard dot product (a form with the same determinant square class). Under the standard dot, each reduced p has norm one. In particular it is nonzero. Use the residual map and original box normalization of [the physical atlas](../2026-12-24-rank38-thirteen-physical-boxes/README.md) and the [rank-38 five-dimensional 020 split core](../2026-12-26-rank38-020-nine-split-core/README.md).

On F7 let χ be the quadratic character, χ(0)=0. It is odd. Sum over all 2401 isotropic vectors z of the standard five-space (including 0). The real inequality
```
sum_z || sum_{splits ±p} χ(z · p_mod7) p ||² ≥ 0
```
uses the actual real half-difference p in the norm. Changing the sign of p changes both factors and leaves the summand fixed. Negating the orientation of v has no effect on the price.

For normalized finite norm-one x,y let K(x,y)=Σ_z χ(z·x)χ(z·y). By isometry invariance and Witt extension, on independent pairs K depends only on their standard product, including the singular two-span cases ±1; dependent pairs are handled separately. The verifier computes K for every single y, not just the orbits' representatives. Its values at products 0,1,2,3,4,5,6 for independent pairs are 0,−42,168,0,0,−168,42; at identical/opposite vectors they are 2016/−2016. 
For each pair of splits on a v there is one actual four-018 rectangle with other axes p−p′,p+p′. Orient so t=p·p′≥0. Then the standard finite product is t/6=−t mod 7. The possible t at a 020 anchor are 5,3,2,1,0, as follows from the actual 018 angle list (the products of the 018s include 5±t; nine disallowed, maximum ten); their other squared costs are 26±2t. At t=1 the dependent case is exactly p_mod7=−p′_mod7: the longer axis p+p′ has squared norm 28 and is original-native, i.e. zero in the residual six-space. No other off-diagonal case can have proportional residues. Each unordered pair contributes twice t K. Each split contributes 13 K(x,x); on the global sum the number of splits is a8. Each box occurs once for each of its 020 axes (twice at (20,20,32), with zero coefficient). Division by a common positive factor gives the displayed row.

Run python3 -IB verify.py. Its all-sphere comparison uses bitsets for an exact independent exhaustive character sum and separately computes each printed coefficient. No floating point is used.
