# A 36-coordinate leverage sum and the complete physical defect-inertia reduction for the true seven-mode E212 stratum

Zhang, Yongxian

**Scope.** On the selected no-Fano, determinant-49 rank-42 face with N333=412, (M,S)=(0,1), E=C=212, u=35,m=1 and true defect rank seven, the only remaining pairs are
```
(number of positive eigenvalues of K, |det L| / 33614)
= (2,1), (2,2), (3,2), (3,3).
```
Here K=Δ²−(3I−A)² restricted to its seven-dimensional real image, and L is its integral coefficient form defined below. In particular **exactly two or three of the seven defect directions are positive; the entire one-positive cone is impossible**. This applies to all anchors, spectra and ordinary shores in this physical stratum, not only a chosen t. None of the displayed numerical pairs is claimed realizable, and the complete E212 or Conway problem is not excluded. The reductions use only published graph-lattice inputs and exact finite algebra.

## 1. Delete one genuine site at a time

Write W=im K, Λ=W∩Z^99 with positive Gram matrix G of a primitive basis and Gram determinant D. All 36 stations in X=H∪{p} are active on W: at each of the 35 H sites the diagonal excess K_xx is six or eight; at p the published [nonzero transfer](https://github.com/mxym/math/commit/4a22a32b47629f64cb080b6aac6d7eb94772e808) says K_p≠0 despite its zero diagonal. K vanishes on the other 63 stations. Let P be the Euclidean orthogonal projector onto W. For each x∈X, coordinate evaluation has image g_x Z on Λ for a positive integer g_x; P e_x/g_x is a primitive dual-lattice normal. The Gram determinant of the primitive kernel Λ∩{v_x=0} is D P_xx/g_x² (complete its primitive dual normal to a basis and take the complementary principal minor of the inverse Gram). It is a six-plane supported on at most 35 vertices. The [35-site primitive-section theorem](../2026-12-26-rank42-native35site-hyperplane/) applies also to proper subspaces of W and forces this determinant to be at least 25,760,582. Summing over all actual coordinates and using tr P=7 gives
```
7 D ≥ 25,760,582 Σ_{x∈X} g_x² ≥ 36·25,760,582,
D ≥ 132,482,994.
```
We do not apply the seven-dimensional 35-site determinant directly to a 36-site lattice.

## 2. Inertia and the zero-kernel determinant factor

Use the [saturated transfer construction](https://github.com/mxym/math/commit/8eefcdb7747ee48d4a49826f4d3b2c8deee5a5be) and [real-rank-seven arithmetic](https://github.com/mxym/math/commit/95b4d03b1f70ba077e40be6f6c8742d025e1c4a4). In a saturated integral basis of W, the true transfer action B of Δ on neutral modes is G-self-adjoint and integral, tr(B²)=555 and B²−49I=LG with L symmetric even integral. There are no roots ±7 within W. The two forms have mod-seven rank two; B is −I on the binary nondegenerate summand and zero on the five-dimensional radical of G. In particular 33614=2·7⁵ divides det L. For k positive directions of K there are k squared B eigenvalues above 49, and 7−k below 49. The trace of K is 212>0. Write σ for the sum of squared small B eigenvalues (not the sum of K eigenvalues). AM–GM, separately on both sets of absolute factors, gives
```
D |det L| ≤ (49−σ/(7−k))^(7−k) ((555−49k−σ)/k)^k .
```
For k=7 use (212/7)^7. Evaluating at σ=0 with the new D floor gives integer multiplier ceilings **1,3,3,1,0,0,0** for k=1 through 7. With multiplier one the [earlier elementary discriminant Gauss sum calculation](../2026-12-26-rank42-native35site-hyperplane/) applies independently of support size: the elementary binary-dot 7-part has phase +i for positive determinant and −i for negative, and the order-two part contributes exp(±πi/4). Neither k=3 with positive determinant and signature −1, nor k=4 with negative determinant and signature +1 can occur at multiplier one. This already discards k=4 entirely.

For clarity we recall the [zero-transfer characteristic minor identity](https://github.com/mxym/math/commit/e59ea760be43a716c1edbc16b61c48f3a804141f), including why it does not require a 35-site assumption. Let r=rank B, d=7−r and let U be a primitive integral basis of the right kernel. Necessarily r≥2. The map G/7 from the right kernel to the left integral kernel is an isomorphism with inverse −L/7. Indeed ker B=ker G mod seven, and im L=im(LG)=im(B²)=im B there (ranks two), hence ker Bᵀ=ker L mod seven as well. Self-adjointness gives the kernel maps. The identities LG=B²−49I and GL=(Bᵀ)²−49I give the inverse on both integral kernels. Thus C=GU/7 is a primitive integral basis of the left kernel, and J=CᵀU=UᵀGU/7 is positive integral even. Its minimum squared length is at least four: 7J is a genuine graph-field norm form of minimum ≥22, and J is even since G is even and 7 is odd.

If the r nonzero B roots have absolute product b_r, then
```
b_r = content(r-minors of B) · det J ≥ 7^(r−2) det J.
```
Indeed the r-th compound has rank one; its column and row primitive directions are the complementary signed minors of the respective primitive kernel generators. Their dot product is det(CᵀU) by Cauchy–Binet, while the compound's trace equals the nonzero-root product up to sign. Divisibility of its content by 7^(r−2) follows from the mod-seven rank two. For d=0 use det J=1. In dimensions d=1,…,5 the classical Hermite values γ_d^d=1,4/3,2,4,8 cited in that same reference imply det J≥4^d/γ_d^d: the ceilings for d=0…5 are 1,4,12,32,64,128.

## 3. Eliminate the whole Lorentzian inertia

For k=1 the determinant bound at σ=20 is already strictly below 33614 D_min, and the right side decreases with σ. Thus σ<20. The unique large B root has magnitude ≤√555<24; every other nonzero root comes from the small set. For all r=2,…,7 this would imply
```
7^(r−2) det J ≤ b_r < 24 (20/(r−1))^((r−1)/2).
```
All six inequalities are impossible already using the Hermite ceilings above. The verifier squares to compare rationals. In particular no approximate polynomial enumeration or assumption that the large root is positive is involved.

## 4. Eliminate the triple determinant in inertia (2+,5−)

If k=2 and |det L|=3·33614, AM–GM at σ=4 is below 3·33614 D_min, hence σ<4. The product of the two large root magnitudes is ≤555/2. For r≥4 the last display with upper bound (555/2)(4/(r−2))^((r−2)/2) again contradicts every Hermite floor. For r=2 use the second elementary coefficient: tr B is odd since tr(B²)=555 is odd, and e₂=((tr B)²−555)/2 is odd. But |e₂| would equal the content times a five-dimensional even Gram determinant, which is even (an alternating matrix in odd dimension is singular modulo two). This parity exclusion in fact needs no particular inertia.

Only r=3 would remain. Then det J < (555/2)·2/7 <80 and d=4. We show this is impossible by the real graph-field content of J, not by an unproved Euclidean extremum. A J-vector of norm four gives an actual neutral Δ-kernel field of norm 28. Every such field is signed-unit: if a coordinate has magnitude ≥3 then subtracting the signed original station gives a charge-one norm below 23. At a double coordinate the translate has norm 23; it is a genuine original station or the unique extra s. A difference of two original stations cannot have norm 28, whereas with s it would have nonzero product with s (e.g. d_i−s at positive i gives −14). This is impossible for a vector in ker Δ, orthogonal to its column s. This argument is from the cited zero-transfer proof; it needs no 35-site assumption. A norm-28 unit neutral field has 14 plus and 14 minus entries and thus support 28. For independent shortest vectors of J, normalized products ±3 would produce norm two in J. A product ±2 would make an aligned difference another norm-four, hence signed-unit, field. No opposite signs can then overlap; the dot product equals the overlap, 14, while any two 28-supports in the 36-site container overlap in at least 20. Thus independent norm-four vectors have normalized products only 0,±1.

Let λ_i be the successive squared minima of J. The product bound det J≥(∏λ_i)/γ_4^4=(∏λ_i)/4 can be seen directly: choose independent realizing the successive minima and orthogonalize their nested spans. Scale the ith orthogonal coordinate by 1/√λ_i. A nonzero original vector in the ith span but outside the preceding span had squared length at least λ_i, so the new lattice has minimum ≥1. The Hermite bound in dimension four proves the product claim. (Choose the usual successive-minimum flag spanning all shorter vectors at each jump.) If λ_4≥6, this gives det J≥96. Otherwise four independent norm-four vectors span a sublattice J₀. Every off-diagonal Gram entry is 0,±1, so 125≤det J₀≤256 (all 3⁶ patterns checked exactly). Index one is impossible at det J<80; if the index is at least two, det J≥64 by Hermite, and det J₀=(index)² det J≤256 forces equality, index two and four orthogonal generators. The extra coset has a representative a half-sum of a nonempty subset of the generators, of squared length the size of that subset. Minimum four forces all four. This fifth norm-four vector has product ±2 with a generator, already impossible. Thus det J≥80, as required.

Run `python3 -IB verify.py` (standard library). The replay checks the cofactor/determinant thresholds' arithmetic, every rank-product inequality, all 729 four-basis Gram patterns, and the finite phase incompatibilities. It does not claim an ambient graph enumeration or that a surviving inertia can occur.
