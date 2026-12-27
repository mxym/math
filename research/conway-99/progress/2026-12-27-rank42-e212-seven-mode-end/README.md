# The whole selected seven-mode E212 physical class is impossible

Zhang, Yongxian

**Theorem.** On the determinant-49, no-Fano rank-42 N333=412, (M,S)=(0,1) face, exclude the **entire** selected E=C=212 physical case with 35 nonzero station residues, one extra station, 36 active native sites and real defect rank seven, i.e. (u,m,n,r)=(35,1,36,7). No condition on the ordinary overlap, anchor sign or t is imposed. The physical rank-six class is not excluded here. This is not a proof against all of E212, rank 42, rank 38 or the Conway graph.

Use the [dual five-section bound](https://github.com/mxym/math/commit/22be771e904027a3ab052116a68214922368b7b6) and [cubic obstruction](https://github.com/mxym/math/commit/1e7da1f6ea1810cf32b44363bed1195debe77959). On this physical seven-dimensional native lattice Λ with positive Gram G and D=det G≥240412276, the integral G-self-adjoint transfer B satisfies B²−49I=LG, where L is symmetric, of inertia (2,5), det L=−33614. The remaining possibilities for **rank B** (a different rank from the real defect rank) are four and five. We remove both.

## 1. Complete residual characteristic inventory

There are two roots of B of magnitude >7, the other five <7. Write σ for the sum of the squares of the five small roots. The previous product bound at σ=24 is below 33614 D, hence σ<24. If j=rank B, let d=7−j, let U be a primitive kernel basis and write J=UᵀGU/7. As established in the [kernel-minor proof](https://github.com/mxym/math/commit/6d0509ef8f07de342ae64ffed45e791cb8574a7b), J is an even positive integral form of minimum ≥4, with independent square-four vectors of absolute product at most one; C=GU/7 is a primitive basis for the left kernel. The product of the nonzero absolute roots is det J times the content of the j-minors of B; that content is divisible by 7^(j−2).

Write Q for the monic nonzero-root factor: Q=x⁴−hx³+e₂x²−e₃x+e₄ or Q=x⁵−hx⁴+e₂x³−e₃x²+e₄x−e₅. Use h=14b−303, 19≤b≤25 and e₂=(h²−555)/2. The two large roots have absolute product at most 555/2 and sum of magnitudes ≤√1110. For at most three nonzero small roots, the sum of absolute values is <√72, their sum of pair products in magnitude ≤24, and their triple product in magnitude <8^(3/2). This gives |e₃|<3192 and |e₄|<7448. For j=4, the sharper product bound gives |e₄|/49≤(555/2)·12/49<68. For j=5, |e₅|/343≤(555/2)·8^(3/2)/343<19. In j=5 the binary J has determinant at least 15 and only 15,16 below 19: in reduced coordinates its first diagonal is four, a square-four second vector has product 0,±1, a second square ≥6 gives determinant ≥20, while minimum ≥6 would give det≥27. Thus e₅∈{±5145,±5488}.

**Ternary kernel in j=4.** Here det J<68. By Hermite in dimension three a minimum six would require determinant ≥108. Take a projected-shortest, size-reduced integral basis with squared perpendicular lengths b₁=4,b₂,b₃ and b_(i+1)≥3b_i/4. Then 3b₂²≤67 gives b₂<4.73 and the lifted second vector has even norm at most b₂+1<6, hence four. Its product with the first is 0,±1; therefore b₂≥15/4. Now b₃≤67/15, and the third lift has square ≤67/15+(4+4)/4<7. It has square four or six. Products with each of the first two are at most one for a square-four lift and at most three for square six (test sums/differences against minimum four). This gives 3(3²+7²)=174 labelled possibilities. Enumerating all their norm≤4 vectors by the inverse-Gram coefficient bound gives possible determinants **50,54,56,60,64,66**. At 50 and 54 respectively the shape is uniquely 5I−11ᵀ and 3I+11ᵀ up to integral basis (1 is the three-entry all-ones vector). The checker verifies the surviving shortest basis and signed permutation for these two determinants. In particular |e₄|/49 equals det J, since it is a multiple of det J below 68; the content of the 4-minors is exactly 49.

In both degrees impose 7^(i−2)|e_i for i≥3, e₃ odd, e₄≡e₅ mod two (absent coefficients are zero), and 49 | 1+h+e₂+e₃. These follow from the published mod-seven actions of B and B+I and the characteristic-square parity. The signed product V=−(−49)^(7−j)Q(7)Q(−7) equals 33614 D. Enforce the floor on D, the upper cap V≤49⁵(457/2)², 33614² | V, and exactly two large real roots by the necessary shifted sign-variation sum. Finally test every principal minor of the exact Newton-sum Gram: real roots (including repeats) require positive semidefiniteness. The counts and survivors are
```
j=5: 14554 shifted candidates; zero survive the Newton test.
j=4:   238 shifted candidates; exactly two survive:
       Q=x⁴−33x³+267x²+203x−2450,  det J=50, D=251701632;
       Q=x⁴− 5x³−265x²+1701x−2646, det J=54, D=249046126.
```
No approximate root solver or incomplete search of integral points enters this inventory.

## 2. The true integral quotient at 5 and 3

Let K₀=Λ/U (here U also denotes the primitive kernel sublattice), let M be its induced integral four-dimensional transfer, char M=Q, and put V₀=ker(Cᵀ) in Λ. Then BΛ⊂V₀ and the finite index [V₀:BΛ] is the content of the 4-minors, namely 49. The image of V₀ in K₀ is injective. Since C is primitive, Cᵀ:Λ→Z³ is surjective and CᵀU=J, giving
```
0 → V₀/BΛ → K₀/MK₀ → Z³/J Z³ → 0.
```
Consequently the two latter cokernels are isomorphic locally at every prime other than seven.

At det J=50, J=5I−11ᵀ has rank one modulo 5, hence M has nullity two modulo 5. But the coefficient 203 of x is nonzero modulo 5 and 5 divides the constant, so zero is a *simple* root modulo 5. This excludes the first quartic.

## 3. Which form is self-adjoint in the last quadratic 3-adic component

For det J=54, write T=L⁻¹; it is integral unimodular over Z₃ and symmetric. It makes B self-adjoint: G-self-adjointness implies BL=LBᵀ by L=(B²−49I)G⁻¹, and G=T(B²−49I). On U we have T_U=−J/7. The symmetric TB annihilates U in both arguments, so it induces an integral (at 3) symmetric form H on K₀. The quotient M is H-self-adjoint. In an integral basis extending U, the first block of T is T_U. Its Schur complement is the form on orthogonal projections of the last four basis vectors. Multiplying that complement by M gives H (the U-component of each B-image is fixed by orthogonality). Therefore, using the primitive-basis determinant,
```
det H = (det T / det T_U) det M
      = (−1/33614) · (−343/54) · (−2646) = −1/2.
```
In particular H is unimodular at 3 with **square** determinant class mod 3. The equality refers to this primitive quotient, not the restricted ambient Gram on a possibly nonsaturated image.

Since Q mod 3 is x²(x²+x−1), Hensel factorization and Bézout split Λ over Z₃ into T-orthogonal unimodular direct summands L₀ (rank five, eigenvalues reducing to zero) and L₁ (rank two, unit eigenvalues). More explicitly the characteristic polynomial of B is x³Q; the two groups of factors are coprime modulo 3, and their integral polynomial projections are self-adjoint. The whole U lies in L₀. In its primitive basis J=3I+11ᵀ reduces to a rank-one form mod 3. Split off its first T-unit line, of norm −4/7≡2 nonsquare. In the remaining unimodular rank-four part of L₀ the remaining primitive rank-two kernel sublattice reduces to a totally isotropic plane: its two independent reductions follow from primitivity, and orthogonally removing the unit line leaves zero form on them mod 3. A nondegenerate four-dimensional space with a totally isotropic plane has square determinant (in an extended basis its upper-left 2×2 block vanishes and its determinant is the square of the off-diagonal block determinant). Hence det(T|L₀) is nonsquare.

Now det T=−1/33614 has square reduction at 3. Thus det(T|L₁) is nonsquare. On L₁ the reduction of B has characteristic x²+x−1, determinant −1 nonsquare. In the induced direct-sum basis K₀=(L₀/U) ⊕ L₁ the form H on L₁ is simply (T|L₁)(B|L₁), so its determinant is square. Since H itself is unimodular with square determinant, its restriction **H₀ on the remaining rank-two summand L₀/U is unimodular with square determinant mod 3**, and therefore anisotropic over F₃ (−1 is nonsquare). Every determinant class in this paragraph is unchanged by an integral local basis change.

## 4. A forbidden self-adjoint nilpotent

Let M₀ be the induced transfer on L₀/U. As J mod 3 has rank one, its cokernel has generator dimension two there. By the exact sequence above, M mod 3 has nullity two. Its other summand L₁ is invertible, so **M₀≡0 mod 3** as an entire 2×2 matrix, not just in determinant. Write M₀=3N with N integral locally and H₀-self-adjoint. Set char M₀=x²−t x+n and char(M|L₁)=x²−a x+b with b a 3-unit. Their constant product −2646 has exact 3-valuation three, so v₃(n)=3, hence v₃(det N)=1. Their linear coefficient is −(tb+an)=1701∈9Z₃. Since n∈27Z₃, t∈9Z₃, so tr N=t/3 vanishes mod 3.

Thus N mod 3 is a **nonzero rank-one square-zero** endomorphism of the anisotropic plane, by its determinant valuation, zero trace and Cayley–Hamilton. But self-adjointness gives H₀(Nx,Nx)=H₀(x,N²x)=0 for every x, impossible for a nonzero image in an anisotropic plane. This excludes the second quartic and completes the selected *physical* seven-mode exclusion.

Run `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py` (NumPy, Python integers, no optimizer). It checks both complete polynomial domains, ternary Grams, determinant classes, and a finite sanity test of all anisotropic binary forms and square-zero self-adjoint maps over F₃.