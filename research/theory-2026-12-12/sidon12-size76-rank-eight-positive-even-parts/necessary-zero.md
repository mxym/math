# A necessary zero of the affine fiber-sum map in the positive-bias case

Suppose S is a Sidon set of size 76 in binary twelve-space with at most 45 points on any affine hyperplane. Assume that its point sum g is nonzero. As before put H=g⊥, k(v)=#{s∈S:v·s=1}, W(v)=76−2k(v), and q(v)=k(v)/2 modulo two on H. Suppose q has polar rank eight and mean sign +1/16. Its polar radical R has dimension three, and q vanishes there since otherwise it would be balanced. Use coordinates H=F₂⁸ × R, q(y,u)=Q(y), and denote the polar matrix of Q by B. Put Ω={Q=1}, of size 120.

**Claim.** If the eight parts labelled by the values on R all have even sizes, then the affine map extending the sum of zero labels

    ℓ(y)=∑_{u: W(y,u)=0} u,        y∈Ω,

takes the value zero **somewhere on the full eight-space**. This does not by itself assert a zero on Ω.

## 1. Input identities

Use h(y,u)=⌊k(y,u)/4⌋ modulo two with the calibration in [Section 1 of the zero-bias proof](https://github.com/mxym/math/blob/7aae22b26ec13745da3603406c295d2aeafb5b6f/research/theory-2026-12-12/sidon12-size76-rank-eight-zero-bias-excluded/README.md). The translation permutes the parts and preserves their even sizes. For each nonzero a∈R, D_a h is quadratic and neither zero nor 1+Q as an entire function. These are the single-direction facts of that section: a is radical and q(a)=0, so after calibration the true a·s=1 section has sum zero and its complement has sum g. The proof needs no particular bias of Q.

On Ω the function h is the indicator of W=0. Its weight in each R fiber is even. Indeed the sum of the character over the part with label zero is ∑_u W(y,u)/8, and each nonzero term is ±1; the part size is even. Since D_a h is quadratic, every monomial of h containing u has total degree at most three. The cubic coefficient in u is constant, hence zero by fiber parity. The coefficient of u_j u_k for {i,j,k}={1,2,3} is the parity of the zeros with u_i=0, also the parity with u_i=1. This is coordinate i of ℓ and is affine-linear in y. It gives the unique affine extension since Ω spans affinely: a nonconstant affine function has 56 or 64 ones on Ω by the magnitude 16 of the nonsingular quadratic Walsh transform.

There are at most **240** zeros on H. Here are the constants for this bias. Let m count projected unordered sums of distinct points on H*, so m≤2 by the two possible lifts and Sidon. Write Λ for 16 times the normalized inverse transform of (−1)^q. Its support consists of the 256 labels annihilating R, with 136 positive and 120 negative signs and Λ(0)=1. This follows from the rank-eight quadratic sign formula and ∑Λ=16. Put M=∑_{Λ≠0}m, D=∑_{Λ=1}(2−m) and e=m(0). Inverting W² on R gives

    M=((∑_{a∈R} W(a)²)/8−76)/2 ≥ 330,

since W(0)=76 and every nonzero a∈R has magnitude at least four. Averaging (1−(−1)^q)(64−W²), which is 128 on zeros and zero elsewhere, gives

    Z=2∑mΛ−192+12−32e = 2(544−2D−M)−180−32e ≤ 240

since D≥2−e.

Lastly the set E={y∈Ω:h(y,0)=1} has

    ∑_{y∈E} yyᵀ = B⁻¹,           ∑_{y∈E} y=0.                     (1)

This is the affine section identity: take the section u=0, invert W² there, then take second differences modulo four as in [the general affine-section proof](https://github.com/mxym/math/blob/7aae22b26ec13745da3603406c295d2aeafb5b6f/research/theory-2026-12-12/sidon12-size76-rank-eight-zero-bias-excluded/README.md#2-the-common-third-moment-identity). There the matrix is for nonzero Walsh values on Ω; the whole Ω has zero moments through order two by summing degree-at-most-four polynomials in eight bits, giving (1). This part uses no bias assumption.

## 2. The two slices of the pair

If the affine image misses zero it is contained in an affine hyperplane missing zero. Choose coordinates so

    ℓ(y)=(a(y),b(y),1)

with affine a,b. Every y∈Ω then has at least two zeros. There are only 240 available, so each has exactly two. One has third coordinate zero, the other one. Write them as

    (r₁,r₂,0),      (r₁+a,r₂+b,1).

On Ω each r_i extends to a quadratic function of y. For example h(y,u₁,u₂,0) equals (1+r₁+u₁)(1+r₂+u₂), and the linear coefficients in u are quadratic in y. Taking the difference in the third direction at u=0 gives

    D_{e₃}h(y,0) = ar₂+br₁+a+b+ab.

Thus ar₂+br₁ agrees with a quadratic on Ω, not necessarily off it.

Now sum this relation times r₁ y over Ω. The contribution of any quadratic times r₁ y vanishes, since inserting the factor Q to sum over the full space gives degree at most seven. The same is true of br₁² y because r₁²=r₁. Consequently ∑_Ω ar₁r₂ y=0. Since h(y,0)=1+r₁+r₂+r₁r₂ on Ω, its lower terms also vanish after weighting by a y and summing. This gives ∑_E a y=0. By (1) the linear part of a is zero. Multiplying by r₂ y instead proves the same for b.

The common difference ℓ is therefore a fixed nonzero direction d on all the pairs. Hence D_d h vanishes on Ω×R. To see why this contradicts the **whole-function** exclusions, write p=D_d h. For the mean sign β on H one has

    β(p)−β(p+q)=2·120/256=15/16.

If neither function were constant, their two absolute biases would be at most 1/2 and their polar ranks would sum to at least eight. By the quadratic sign formula at most one absolute bias can be 1/2, and the other is then at most 1/8. This does not allow a difference of 15/16. Thus either p or p+q is constant; vanishing of p on q=1 forces p=0 or p=1+q everywhere. Both are impossible by the calibrated derivative exclusions. This proves the claim.
