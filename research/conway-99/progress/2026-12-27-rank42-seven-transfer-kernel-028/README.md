# A true zero mode of the station transfer, and a 28-site signed partition

Zhang, Yongxian

Use the selected determinant-49 rank-42, no-Fano N333=412 (M,S)=(0,1) native station frame F with actual price E=212. Suppose the real defect K has rank seven supported on at most 35 graph vertices. Then it has a nonzero **integral neutral field w of squared norm 28 with Fw=56w**, supported on the same exceptional set. If one of the station columns of Δ is the unique extra charge-one field s (in particular on both remaining 35-site levels E=C=212,u=34,m=1), w is signed-unit: **14 positives and 14 negatives**, with exactly seven remaining exceptional sites there. It is orthogonal to s and every column of Δ. This is a new actual field requirement, not an exclusion of either level.

## A zero transfer eigenvalue, without numerical root finding

Use the [actual primitive hyperplane theorem](../2026-12-26-rank42-native35site-hyperplane/): on this physical domain the saturated defect basis has positive Gram G with det G≥221352767. The integral even coefficient form L has det L=−33614, with inertia two positive and five negative. In this basis let B=(F−56I)|im K; B²−49I=LG and tr B²=555. B is self-adjoint for G and integral. As in the [native modular argument](https://github.com/mxym/math/commit/8eefcdb7747ee48d4a49826f4d3b2c8deee5a5be), B acts mod seven as minus the identity on the physical binary plane and vanishes on its five-dimensional radical. The latter follows from the vanishing modulo seven of all native-axis pairings with any radical vector, since F=QQᵀ. In particular rank B mod seven is two, ker B mod seven equals ker G mod seven, and im L mod seven intersects ker G trivially: im L=im(LG)=im(B²) is the complementary plane.

There are exactly two eigenvalues of B of absolute value greater than seven and five of magnitude less than seven. Let σ be the squared sum of the five small eigenvalues. Arithmetic and geometric means give
```
33614·221352767 ≤ |det(LG)| ≤ (49−σ/5)^5 ((457−σ)/2)^2 .
```
This decreases in σ throughout the physical interval, and the right side at σ=105/4 is strictly below the left. Therefore σ<105/4. In turn
```
|det B| ≤ ((555−σ)/2)(σ/5)^(5/2) < 16807=7⁵,
```
where the bounding function is increasing up to 105/4 (and the endpoint itself already suffices). Rank two modulo seven makes det B divisible by 7⁵. Thus B is singular.

## The kernel contains a field of square 28

Let r=dim ker B, between one and five, and U be an integral primitive basis matrix for this kernel in the seven native coordinates. Then GU=7C with integral C. Moreover C is primitive too. To see it, write v=Ut with t nonzero modulo a prime p. If Ct is zero modulo p, the identity LCt=−7v rules this out at p≠7. If p=7, put Ct=7y; now v=−Ly. But v is in ker G mod seven and nonzero there as U is primitive; it cannot lie in im L mod seven. This proves primitivity for every p. Also C spans the left kernel of B since B is G-self-adjoint.

Let G₀=CᵀU=UᵀGU/7. This is positive integral with even diagonal (7 is odd). The minimum of the actual graph lattice is at least 22, so the minimum of G₀ is at least four. Write p=5−r. The absolute product of the 7−r nonzero eigenvalues of B equals m·det G₀, where m is the gcd of its (7−r)-minors. For clarity, the compound matrix on (7−r) exterior powers has rank one. Its row and column primitive generators are the signed complementary Plücker coordinates of U and C, up to interchange: each kernel annihilator has primitive complementary minors. The common content is m. Taking its trace and applying Cauchy–Binet therefore gives m|det(CᵀU)|. Equivalently factor B through primitive bases for ker(Cᵀ) and ker(Uᵀ) and take the determinant on the nonzero image. Since B has rank two modulo seven, 7^p divides m.

Suppose the minimum of G₀ were at least six. With the classical exact Hermite values γ_r^r=1,4/3,2,4,8 in dimensions 1 through 5, det G₀≥6^r/γ_r^r. Only p of the five small eigenvalues are nonzero. When p>0 their product and the two large eigenvalues' product give
```
7^p (6^r/γ_r^r) ≤ m det G₀ ≤ ((555−σ)/2) (σ/p)^(p/2).
```
The right side is increasing on [0,105/4] for all p=1,…,4. For p=0 use 555/2 for the upper bound. The displayed inequality fails for every r=1 through 5, strictly, as checked by squaring rational numbers. Thus the even minimum is exactly four. Its vector in the physical graph has square 28 and B-eigenvalue zero. The same bounds show in the simple-zero case that the sixth characteristic coefficient of B has magnitude 4·7⁴=9604 (m is a multiple of 7⁴ and the minimum is four). In nullity two the kernel plane has two independent norm-28 vectors whenever m=1 extra and hence all its short vectors are signed-unit: a binary reduced basis for G₀ has first norm 4; the determinant bound is below 20; the second norm cannot be ≥6 (det≥24−4=20). The case of absolute scalar product 2 in this basis would give three norm-28 signed-unit lines, the aligned difference signed-unit forcing an overlap of just 14 despite each 28-support lying in 35. Hence the binary determinant is 15 or 16 there.

## Actual sign and angular receipts

On neutral minus-four fields Δ acts as F−56I. Thus Δw=0. If Δ has an s-column, s·w=0. A coordinate of magnitude ≥3 is impossible by the original-station translation: after adjusting sign, d_i−w has charge one and squared norm 51−14w_i, which is below 23. For w_i=2 it has squared norm 23, so is an original station or the unique extra s. An original station difference has square 0,42 or 56, never 28; in the other alternative w=d_i−s, s_i=1 and w·s=−14, also impossible. Therefore w is signed-unit under the stated extra-column hypothesis.

Against the full stock of 110 true 022 axes q, all products q·w are multiples of seven since w has zero native class. Values with absolute magnitude ≥21 would give nonzero neutral square ≤8 by translation, forbidden. Write n_j for the number with |q·w|=j. Since Fw=56w,
```
n₇ + 4n₁₄ = 32.
```
Orient each nonorthogonal axis positively toward w. For dot 14, the partner w−q is another genuine norm-22 axis with the same orientation toward w; these occurrences pair without fixed points. Hence n₁₄ is 0,2,4,6 or 8, and the positively oriented dot-seven axes sum to (8−n₁₄)w. This is one simultaneous identity on all axes, not a count of hypothetical independent fields.

Reproduce the integer arithmetic with `python3 -I -B verify.py`. The geometric and spectral inputs are the previously published native frame and hyperplane results; no candidate graph, floating optimization, or sampled characteristic polynomial is used.
