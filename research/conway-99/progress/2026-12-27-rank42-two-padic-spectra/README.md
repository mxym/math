# Local quadratic obstructions leave just two transfer spectra on the unique physical 028 board

Zhang, Yongxian

In the selected rank-42 no-Fano, determinant-49 N333=412, E=C=212, u=34, m=1, seven-real-mode, 35-site case, at either (117,0) or (118,1), the [unique two-028 overlap table](https://github.com/mxym/math/commit/89718f1b25c03d0179ed18bdf7bc67c240736b8e) leaves nine spectra. **Seven are impossible.** In both remaining possibilities the actual transfer characteristic polynomial is x² times
```
q(x)=x⁵−5x⁴−265x³+c x²+d x−5488 ,
(c,d)=(721,2156) or (1113,980).
```
Neither polynomial is asserted physically realizable. Neither edge layer, the selected face as a whole, nor the Conway problem is solved here.

Take the saturated seven-dimensional native lattice Λ with integral positive form G and its G-self-adjoint endomorphism B. We use [the integral kernel and left-kernel theorem](https://github.com/mxym/math/commit/e59ea760be43a716c1edbc16b61c48f3a804141f) and [the 39-spectrum data](https://github.com/mxym/math/commit/82cc25a43cdf91f44137d7a85ebfb54aa0a62fe4). Write U for the seven-by-two matrix of a primitive right kernel basis. Its columns have G matrix 28I. Write C=GU/7, a primitive basis of the left kernel. Thus CᵀU=4I. There is an even integral symmetric map L:Λ*→Λ with LG=B²−49I; the identity BL=LBᵀ follows over the rationals and hence integrally. The map B modulo seven is minus the identity on a binary summand, and zero on the five-dimensional radical of G. This binary quotient is nonsingular of square determinant modulo seven.

**1. Image on the free quotient at 2.** The gcd of rank-five minors of B is 343: the absolute product of its five nonzero eigenvalues is 5488 and the kernel-minor identity factors this as 16 times that gcd. Consequently BΛ₂ is saturated in its rational image, hence BΛ₂=ker Cᵀ over Z₂. Here and below Λ_p denotes extension of scalars to p-adic integers. The map Cᵀ onto Z₂² is surjective by primitivity. The induced rank-five endomorphism D on the free quotient Λ₂/U therefore has cokernel
```
Λ₂/(U+BΛ₂) = Z₂²/(CᵀU Z₂²) = (Z/4)².
```
Its Smith invariants have valuations 0,0,0,2,2. Its characteristic polynomial is q. Every four-minor is divisible by four: in particular 4 divides the coefficient d. This removes three rows. No special integral block diagonalization of U and its orthogonal complement is presumed.

**2. The binary summand at 7.** Reduce char B=x²q modulo seven. Its coprime primary factors have roots 0 and −1 with multiplicities five and two. Hensel lifting and polynomial projectors give a primitive orthogonal decomposition over Z₇: projectors are polynomials in B, which is self-adjoint. On the two-dimensional −1-primary summand, G is nonsingular modulo 7 of square determinant, hence its rational 7-adic determinant is a square unit (a unit which is a nonzero square modulo an odd prime is a square there). In a rational orthogonal basis the form thus has diagonal (a,a): diagonalizing to (a,b), the ratio b/a is a square. Any self-adjoint endomorphism of this plane is represented in such a basis by a symmetric matrix. Its binary characteristic discriminant has the form (h−k)²+4j². For p=7, a nonzero sum of two rational p-adic squares has **even valuation** since −1 is a nonsquare in the residue field. Compute the discriminant of the monic factor of q reducing to (x+1)² at 7; two more rows have valuation three, impossible.

**3. The binary nonzero-root space above zero at 2.** Modulo two, char B=x⁴(x+1)³. Again form the integral polynomial projectors; write Λ₂=V₀⊥V₁ with ranks 4,3. The map G intertwines B and Bᵀ, and L intertwines Bᵀ and B, so both respect corresponding primary summands in the lattice and its dual. On V₀, B²−49I is a unit modulo two; therefore LG is invertible there and G|V₀ is a perfect even form. The right kernel U is primitive in V₀. The two columns of U are linearly independent modulo two and pair trivially with each other modulo two (their Gram is 28I). By perfectness choose two dual partners with matrix of pairings exactly I over Z₂; the four vectors form a basis, as reduction modulo two shows. In this basis
```
G|V₀ = [28I   I]
       [ I    H],       det(G|V₀)=det(I−28H) ≡ 1 (mod 8).
```
The last congruence uses both diagonal entries of H even. A 2-adic unit 1 modulo 8 is a square. Thus the rational orthogonal complement of U inside V₀ is a two-dimensional plane of square determinant as well, since det(28I) is a square. This plane is B-stable. Its characteristic polynomial is exactly the binary factor of q reducing to x² at 2: the other two dimensions of V₀ are the exact rational zero eigenspace (G-self-adjoint B is semisimple at zero as certified by its rank). Its nonzero discriminant is again a sum of two rational squares. At 2, the odd unit of any nonzero such sum is **1 modulo 4**: scale out the smaller valuation of the two terms before squaring; if only one scaled number is odd, use squares mod four, and if both are odd use squares mod eight and divide by two. Two more rows instead have odd unit 3 modulo 4, impossible.

The exact checker tests all nine pairs from the physical-board theorem. For each lifted monic quadratic/cubic split it solves the five coefficient correction equations digitwise, verifying injectivity of the correction map and the final product congruence. Five 7-adic digits and twelve 2-adic digits suffice, with explicit assertions that the reported valuation or odd-unit modulus is determined. No real-root approximation or p-adic package is used.

Run `python3 -I -B verify.py` (standard library).