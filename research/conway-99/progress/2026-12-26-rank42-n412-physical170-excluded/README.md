# The entire physical price 170 is excluded on the N333=412 station face

Zhang, Yongxian

**Theorem.** On the selected rank-42 determinant-49 no-Fano N333=412, (M,S)=(0,1) face, with its stated short-shell hypotheses, the true frame price satisfies **E≥184**. This raises the true weighted angular stock to **W≥5444−2ab≥3932** (a+b=55). The separate radial floor remains C≥170; a C=170 chart might have E>170. No whole face, rank or graph nonexistence is claimed.

Use the [physical frame definitions and angular identity](https://github.com/mxym/math/commit/1b0c07f6f256d866e063ad2b587a865c6b1ff456) and the [preceding inertia theorem](https://github.com/mxym/math/commit/7af7ade8c4aac637188ac1d64b0c03ea98865f00). If E=170, the integral symmetric defect K=HLHᵀ has exactly four nonzero eigenvalues, two positive and two negative. The primitive integral basis H has Gram G=HᵀH; G,L are even-diagonal integer forms, rank two modulo seven, with det G≥65450827/968. In this basis B=(F−56I)|im K is integral and G-self-adjoint, S=B²=49I+LG, tr S=366. Modulo seven K=ΦΦᵀ, ΦᵀΦ=I₂. In particular K²=K there. Since H is injective and Hᵀ surjective mod seven, **LGL=L**. Equal ranks of G and L also give GLG=G: im(GL)=im G and GL is idempotent. If Φ=HC in F₇, then L=CCᵀ, C has rank two, so the nondegenerate binary quotient of L over F₇ is equivalent to the dot form I₂. Both its determinant square class and its anisotropy matter.

## A signature obstruction to det L=49

The determinant of L is positive because there are two negative eigenvalues, and is divisible by 49. If det L=49, its discriminant group is (Z/7Z)²: the two nonunit elementary divisors both equal seven. Diagonalize at seven, splitting off the nonsingular binary block, to write L≅U⊥7V for binary unimodular forms U,V over Z₇. This uses only an invertible binary minor and the Schur complement; after removing the unit block all entries are divisible by seven, and the total determinant has valuation two. The reduction of U has square determinant by the previous paragraph. Because det L/49=1, the reduction of V has square determinant also (changes of basis contribute squares).

On the discriminant group the quadratic function is q(w)/7, where the F₇ binary form q is represented by 2⁻¹V⁻¹. It has square determinant and is anisotropic since −1 is nonsquare mod seven. The unit block has no discriminant component, and there is no other prime in the discriminant. Diagonalizing q over F₇, its value multiplicities are 1 at zero and 8 at each nonzero residue (also enumerated directly). For ζ=exp(2πi/7), its normalized Gauss sum is (1+8∑_{j=1}⁶ζʲ)/7=−1. But **Milgram's formula** for the discriminant form of an even lattice gives exp(2πi·signature(L)/8)=+1 here. Contradiction. See [B. Williams, *Computing modular forms for the Weil representation*, Prop. 4](https://math.berkeley.edu/~btw/thesis.pdf#page=15), with signature b⁺−b⁻ and the quadratic function half the squared norm. Thus det L≠49.

## From spectra to eight integral forms

Repeat the exact real-root and projected-shortest-basis enumeration of the preceding inertia theorem, this time requiring two positive roots of char(LG) and positive det L≥98. For clarity the checker includes the entire mother here, not just a list of eight forms. Writing f(x)=x⁴−h x³+p x²−c x+t for char B, it uses the Newton-sum positive-semidefinite test, modular conditions and h,p,c,t bounds proved there. Negative eigenvalues of LG have magnitude ≤49; the two positive ones have sum ≤170+98=268. Hence det(LG)≤49²·134², giving det L<638. The loop to 999 is conservative. Both det G, det L are 0 or 1 mod 4 and multiples of 49. There are 655 polynomial/determinant pairs and 378 different det G between 67620 and 211680. For this range the projected size bounds 3⁶a⁴≤4⁶D, 27(ab−f²)³≤64a²D, 3(det T)²≤4(ab−f²)D of the preceding proof cover the same loop endpoints 50,120,200 (a<35, (ab−f²)/a<29 for a≥22; det T/(ab−f²)<29; thus b<38,c₀<45). All short-vector tests are only necessary ones on true graph fields, including |022·022|≤5.

There are 142 ternary prefixes and 80 full Grams, of determinants 197568 (12), 205261 (18), 206976 (30), 211680 (20). Quotient by coordinate permutations and sign changes only: eight representatives remain. All eight compatible polynomial/determinant pairs have **det L=196**. For each the coefficients of f(15+x) and f(−15−x) are strictly positive, so every real eigenvalue β of B satisfies |β|<15. Therefore as real quadratic forms
```
       −49 G⁻¹  ≼ L ≼ 176 G⁻¹.
```
Indeed G^{1/2}LG^{1/2} is symmetric and similar to LG=B²−49I. No floating eigenvalue calculation is involved.

## Enumerating L on the actual four-space

For each G choose two indices with nonsingular principal binary block U over F₇. Since G has rank two, G=DᵀUD, where the two pivot columns of D=U⁻¹G[pivots,:] are I₂. The possible reductions of physical L are covered exactly by
```
                    L=J U⁻¹ Jᵀ,        DJ=I₂ .
```
In fact J=L DᵀU, and GLG=G gives DJ=I₂; LGL=L then gives the displayed factorization. Choosing the two nonpivot rows of J freely enumerates 7⁴ possibilities, with pivot rows forced.

Set d=det G, A=adj G. The diagonal of an integral lift has even entries within −49Aᵢᵢ/d≤lᵢᵢ≤176Aᵢᵢ/d, and the required residue mod seven. For each pair (i,j), the two PSD two-coordinate tests are
```
 |d lᵢⱼ+49Aᵢⱼ|²≤(d lᵢᵢ+49Aᵢᵢ)(d lⱼⱼ+49Aⱼⱼ),
 |d lᵢⱼ−176Aᵢⱼ|²≤(176Aᵢᵢ−d lᵢᵢ)(176Aⱼⱼ−d lⱼⱼ).
```
Take the exact intersection of these integer intervals and the single required residue. Using only the two-coordinate relaxations is safe. The 8×2401 residue charts yield 9,563 diagonal choices and 5,164 full lifts, of which 131 have tr(LG)=170. For every compatible f then test tr((LG+49I)²)=tr B⁴, where Newton gives tr B⁴=h(h·366−p h+3c)−366p+c h−4t. Only twelve (lift,f) pairs pass. Each has **det L≠196**, the final contradiction. Every stage is necessary for an actual graph and all inventories are regenerated. Since E≡2 (mod 14) and E≥170, this proves E≥184. The angular bound follows from 135212+E=59180+28ab+14W.

Run `python -I -B verify.py` (NumPy, integer arithmetic; no SymPy, floating roots, or optimizer).