# Finite covariance forces ordinary 016–028 angle seven on clean independent shores

Zhang, Yongxian

On both rank-38 fourth-branch supports without a genuine 125, let N be the genuine original 123 count and D the number of unoriented physical 016 lines. At N=8, **at least 96 different clean original 028 directions with independent shores** have ordinary absolute product 7 with a true 016. At N=9 the lower bound is **207**. Without requiring independent shores, N=5,6,7,8,9 force at least **31,109,162,197,246** different clean ordinary-seven directions, respectively. This counts actual w, not necessarily different f; no whole face is excluded. See the [preceding price](https://github.com/mxym/math/commit/00ab56cbfcc622d4f8b811e85f859e426bbab6ab) for notation, spectral and packing facts, and [whole face N prices](https://github.com/mxym/math/commit/d248be7dbd0306cb2e57b7a76a648d500af5b9b5).

## Finite positive kernel

Use the original rank-38 six-dimensional nonsplit orthogonal space over F7 and its rescaled convention giving representative x for a 016 with x.x=4, x.y=2(f.g) mod 7. The 6-dimensional diagonal form with all ones is nonsplit since its determinant is square and −1 is nonsquare. Scaling by 2 preserves the isometry class (2=3² mod7). This is the finite chart used in the pinned original cone with X=(2,0,0,0,0,0) and finite argument (2i) mod 7. For every isotropic vector u (zero has no effect), let K_u(x) be 1 if the least absolute residue of x.u is 2, −1 if 3, otherwise 0. This is invariant under sign. For independent representatives the two norms and mutual product determine the ordered pair up to isometry by Witt extension, including degenerate induced planes. Dependent representatives of norm four here determine the same projective line. The checker visits all 7^6 vectors and all 16,513 isotropic ones. The inner products of their K-signatures, divided by 196, are

| case | same residue line | different, physical abs product 0 | 1 | 2 | 4 |
|--|--:|--:|--:|--:|--:|
| signature product /196 |48|0|1|−1|0|

Let z count all distinct unordered 016 pairs in the same projective bucket. On this entry they all have actual absolute angle two; among b2 such pairs precisely z receive the diagonal signature value instead of −1. Taking the norm square of the sum of all physical signatures gives b2<=24D+b1+49z. Thus 8b0+6b1>=3(b0+2b1)>=3(C(D,2)−b4−24D−49z), since b0+b1+b2+b4=C(D,2). With t=tr M=16D, Q=tr(M²)=256D+2b1+8b2+32b4, and b4<=L24 from physical 016 Sidon, this gives

    Q <= P(D)+147z,   P(D)=328D+5*C(D,2)+27L24.

## Collisions and their actual eigenspaces

If m_i is a projective bucket size, let e=Σ(m_i−1). The [contrast theorem](https://github.com/mxym/math/commit/3d94ed69b09ba9146060483597e3d5f4b5ce2236) gives e<=43, z=Σ C(m_i,2)<=C(e+1,2), and an e-dimensional 14-eigenspace for M: orient each group toward its common representative; its own block is 14I+2J, and every cross block is constant. If k is the real kernel dimension of M within the ambient 44-space, r=44−k is greater than e (each bucket mean is nonzero and perpendicular to the contrasts). Cauchy–Schwarz gives

    196e+(t−14e)^2/(r−e) <= Q <= P(D)+147*C(e+1,2).

Indeed the surplus on the left over t²/r equals e(t−14r)^2/(r(r−e)), at least e(t/r−14)^2. This exceeds 3234e if e>0 since D>=346. But 147*C(e+1,2)<=3234e, so even without knowing e, t²/r<=P(D). Keeping e is useful in the final inventory.

Use the two unconditional original-221 certificates of [00ab56cb](https://github.com/mxym/math/commit/00ab56cbfcc622d4f8b811e85f859e426bbab6ab):

    L24 <= min [(256/q−4)(2aD−a²)−252D−m(D−a)−p]/24,

where (q,a,m,p) = (33,418,3500,1008880/363) or (34,429,3250,314982/2057). Use 346+8N<=D<=432, strengthened to D>=422 at N=9. Enumerating integer (D,e,k) with exact fractions gives:

|N|0|1|2|3|4|5|6|7|8|9|
|--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|min real 016 span|29|30|31|32|33|34|35|36|37|39|
|max contrast e|18|17|15|14|13|12|11|9|8|7|

## Count the actual ordinary-seven directions

A true native 028 w without any true 016 ordinary angle seven either belongs to ker M or has abs-14 with some f. In the second case the other summand w−f (orient f suitably) is a true 016, and this pair of projective 016s uniquely determines w by Sidon. Because w is native the two residues cancel, so the pair belongs to a common projective bucket. Therefore there are at most z exceptional lines of this second kind. For independent w shores the [rank-free extreme exclusion](https://github.com/mxym/math/commit/197d818f) excludes the second case entirely.

The true original 028s have normalized absolute pair products 0,1/4,1/2. In a k-space the zonal bound is floor(F(1)/p0) where F=x²(x²−1/16)(x²−1/4) and p0 is the constant Gegenbauer coefficient; see the previous seven price for the kernel argument. The exact verifier checks all its coefficients nonnegative for k=2..10. One dimension allows only a single line. For k=5 and k=7 this simple polynomial allows 29 and 78 lines respectively. Maximizing the k-space bound plus C(e+1,2) over the *simultaneously* permissible (e,k), the total no-seven capacity for N=5..9 is 262,179,120,78,30. The clean pool is at least 303−C(N,2), strengthened to 312−36 at N=9. For independent shores at N=8,9 the clean pool is at least 174 and 236 respectively with kernel dimensions <=7,5. Subtraction proves the headline.

Run python -IB verify.py (standard library, no input files). It recomputes the finite six-space kernel, verifies the Gegenbauer coefficients, and exhausts the indicated integer tuples. The original 221-coordinate source identities have their own cold checker linked above.

Independent cold replay PASS: 117,649 vectors, 16,513 isotropic, correlations 9408/0/196/−196/0; all ten physical span, excess and no-seven capacity computations match. Exit status 0.
