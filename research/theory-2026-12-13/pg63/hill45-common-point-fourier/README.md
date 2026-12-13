# Balanced common-point case: projected Fourier constraints and a graph on the 15-cuts

Author: Zhang, Yongxian.

## Scope and input

Use only the common-point application of mxym/math 2db5593d4e13f0815ca68272076e45c6ec20d687. We assume a 118-cap in PG(6,3) with hyperplane maximum at most 46, four-space maximum at most 19, all 19-cut pencils of widths 46,43,43,43, and the eight-point solid bound inside every hyperplane of size ≥45. Its ambient Gram is aaᵀ+bbᵀ for distinct actual cap points a,b. Take a 45-section G of the rank-one type with b its common 18-cut point (mxym/math 1d44672d654a9d98e9f58776f1d36d38206d8190). The result below is a set of necessary conditions, not an exclusion.

Use G as infinity and a as affine origin. The 72 affine labels other than the origin have sum and Gram zero. Project them modulo the vector b to a subset L of F₃⁵. It has 72 distinct nonzero vectors: any identical projections would produce an affine secant with forbidden direction b, including when one original label is the zero label of a. Its sum and Gram are still zero. The 121 projective normals p on this quotient correspond to cuts through b in G. Their widths h(p) in G are 18,15,9 with multiplicities 44,66,11. Write W for the 44 of width 18. Write nⱼ(p) for the counts of y∈L with p·y=j. They sum to 72 and are all divisible by three by the two moments. The cited joint-bound result gives nⱼ=24 for every p∈W and every j. This uses the same affine origin for all directions.

## Odd and even lifts modulo nine

Represent each variable by its centered integer lift from 0,1,−1. Let u be the ordinary dot product of the lifted vectors p,y. The identities

    u³ ≡ center(u mod 3),    2u²−u⁴ ≡ 1_{3∤u}    (mod 9)

follow by substitution of 3k,3k+1,3k−1. Sum over y. In the resulting polynomials in p reduce powers by pᵢ³=pᵢ, valid exactly on centered inputs. Modulo three the two functions are zero by the sum and Gram of L, respectively. Every reduced coefficient is therefore divisible by three by interpolation on the ternary grid. Divide the coefficients by three before reducing again modulo three. Thus

    (n₁−n₂)/3  lies in the evaluation space of reduced monomials of degrees 1,3;
    (n₁+n₂)/3  lies in the evaluation space of reduced monomials of degrees 2,4.

These assertions are modulo three, from the integer congruences modulo nine. The respective dimensions are 35 and 60. The W evaluation ranks are 35 and 44 on every one of the 80 marked rank-one rows of the original parent enumeration. Since n₁=n₂ on W, the odd polynomial vanishes everywhere. We obtain n₁≡n₂ modulo nine; since 3 divides both and 9 divides 72, n₀≡n₁≡n₂ modulo nine as well.

Write mⱼ=(nⱼ−24)/3, ρ(p)=−mⱼ mod 3 (independent of j), and e(p)=Σ mⱼ²/6. The integer numerator is even since Σmⱼ=0 and divisible by three since the residues agree. Since (n₁+n₂)/3=16−m₀, **ρ lies in an affine space of dimension 16**: the even evaluation vector minus the constant one, constrained to vanish on W. This is an affine restriction over F₃, not a statement that every vector occurs.

Width ≤46 means nⱼ≤46−h(p)−1_{j=0}; the divisibility by three gives the same rounded upper bounds 30 and 36 for the two remaining types. The full list of sorted triples is as follows. Only the first four apply at h=15.

| n sorted | ρ | e |
|---|---:|---:|
| 12,30,30 | 1 | 4 |
| 18,27,27 | 2 | 1 |
| 21,21,30 | 1 | 1 |
| 24,24,24 | 0 | 0 |
| 0,36,36 | 2 | 16 |
| 6,33,33 | 0 | 9 |
| 9,27,36 | 2 | 7 |
| 15,24,33 | 0 | 3 |
| 18,18,36 | 2 | 4 |

At h=15 one can equivalently write nⱼ=24+3c(3·1_{j=τ}−1) with c=−2,−1,1,0, respectively; c=0 does not require a chosen τ. At h=9 the two all-distinct triples must not be lost.

## Parseval and inversion

Let ω be a primitive cube root and take the unnormalized transform of the indicator of L at p to be Σ_{y∈L} ω^{p·y}. The squared modulus is (3/2)Σ(nⱼ−24)²=81e(p) at either of ±p. Parseval gives

    72² + 2·81 Σ_p e(p) = 243·72,    Σ_p e(p)=76,

where the sum indexes projective directions only. Fourier inversion of the autocorrelation gives

    |L ∩ (L+v)| = [72² + 81 Σ_p e(p)(3·1_{p·v=0}−1)]/243
                 = −4 + Σ_{p·v=0} e(p).

For v=0 all directions contribute and the right side is 72, consistent with distinct vectors.

## The 308 forbidden pairs

Join two width-15 normals when the other two directions on their projective line belong to W. There are 308 edges in each retained row. The vertices with ρ=1 form an independent set.

Indeed, for each of two such adjacent vertices p,q there would be a phase with n=30. Choose these two phases i,j. The other two phases are forced: evaluated at p+q and p−q they are i+j and i−j, with a corresponding sign change if a normal is rescaled. Both counts are 24 because their directions are in W. These are four lines through the same cell in the affine two-dimensional (p,q) image. Points in that cell count four times and every other point once, even with multiplicities. Consequently that cell contains (30+30+24+24−72)/3=12 projected labels.

Inside G the common solid has (15+15+18+18−45)/3=7 cap points by the analogous pencil count. The ambient projective four-space obtained by imposing the two phase equations contains those seven and those twelve points. If i=j=0 it contains a as well, contradicting the maximum 19. Otherwise it is a true 19-cut missing a, also impossible: every 46- or 43-section contains both a and b by the ambient Gram identity, so every 19-cut contains both by pencil balance. No two phases on dependent directions have been chosen independently.

## Reproduction

Run with Python 3.10+ and assertions. verify.py and verify.log are pinned original inputs from 1d44672d; the older 45-subset search is not repeated. The script uses each actual b to identify the quotient by eliminating its first nonzero coordinate, then directly checks the 121 normals, the ranks, edges and small triple tables. All checks are invariant under each of the four original full-parent generators and hence apply to their transported cases.

    sha256sum -c SHA256SUMS
    python3 -B -S fourier.py > replay && cmp replay fourier.log
