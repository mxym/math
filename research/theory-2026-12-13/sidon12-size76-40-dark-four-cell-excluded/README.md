# A minority-plane obstruction closes the dark four-cell case

Use the hypotheses of the [four-cell quotient](https://github.com/mxym/math/blob/c5fd14ca4f6250965b9006a687ccd564e6ba573a/research/theory-2026-12-13/sidon12-size76-40-positive-dark-four-cell/README.md): a size-76 binary Sidon set in dimension twelve, affine hyperplane width at most 45, nonzero total sum g, second weight bit of polar rank ten on g⊥, q(a)=0 at the nonzero radical point, split 36+40, projected 40-side rank two in X, **λ=1/8, Z empty, sizes (12,12,12,4)**.

**Conclusion.** Under these hypotheses the four-cell cannot be dark, i.e. its exponent g₄^ξ is not identically zero. No condition on the affine function L is needed. Equivalently its direction plane D meets W only in vectors on which ξ is positive. This does not dispose of the other intersections, other profiles or other signed charts.

## 1. The last support dimension

Assume darkness. By the cited quotient result we have three ordinary twelve-sets Pᵢ in the same binary six-space F=E/D. Their transforms Fᵢ are 12 at zero and otherwise in {0,±4}. Put

    Qᵢ=1+(Fᵢ/4 mod 2),   Mᵢ=∑_{x∈Pᵢ} xxᵗ,   Aᵢ=im Mᵢ,   T=A₁+A₂+A₃.

The quadratic Qᵢ has polar matrix Mᵢ of rank four, value zero at zero and sign sum 16. It vanishes on its radical. At all frequencies Q₁+Q₂+Q₃=0. On the **nonzero** common bright frequencies (all Qᵢ=0), the product F₁F₂F₃ is −64. Each Pᵢ consists of three affine planes, their two-dimensional directions mutually complementary in Aᵢ, occupying three distinct cosets of Aᵢ. Indeed in the individual model these directions are (j,0,0), (0,j,0) and (j,j,0) with j running through a two-space, and the first four coordinates are the polar support.

By [kernel and matching, §§3–5](https://github.com/mxym/math/blob/39933ef96ddd41a88f1a325dbbc8d46dc9c68399/research/theory-2026-12-13/sidon12-size76-40-dark-cells-kernel-and-matching/README.md) dimension six is impossible, and by the [common-four obstruction](https://github.com/mxym/math/blob/f44cc87ad9a45e7501e4d13353c081c332dc849a/research/theory-2026-12-13/sidon12-size76-40-dark-cell-common-four-excluded/README.md) so is dimension four. Thus dim T=5. We will exclude this last case already at the level of the simultaneous quotient, without using the position of d=(W+D)/D's nonzero point. In particular the proof covers d in or outside the common intersection.

Use the dimension-five form in §5 of the kernel result. Write I=A₁∩A₂∩A₃ of dimension two. Choose e₁,e₂,e₃ completing I to T and r₁,r₂,r₃ the three nonzero elements of I, so for each permutation i,j,k,

    Aᵢ=I+⟨eⱼ,eₖ⟩,         Mᵢ=eⱼ∧rⱼ + eₖ∧rₖ + cᵢω,

where ω is the nonzero bivector on I and ∑ cᵢ=0. Write τ for the nonzero vector in T⊥. All Qᵢ descend to T* because τ belongs to their radicals. The sign sums on T* are eight.

## 2. What the two extensions of one frequency say

Every Pᵢ has one plane on its minority side of T and two on the other: the planes lie in T-cosets, and |Fᵢ(τ)|=4 rules out three on one side. If the minority side has bit δᵢ, then Fᵢ(τ)=−4(−1)^δᵢ. The product condition at τ gives ∑δᵢ=0 over the binary field. Choose one v∈F outside T and translate Pᵢ by δᵢv. The three translations sum to zero, preserving the product at every frequency. Thus we may put all three minority planes in T. This is a simultaneous phase-preserving normalization, not three independent placements.

Let Uᵢ≤Aᵢ be the minority plane direction and Hᵢ=Uᵢ⊥ in T*. Let C⊂T* be the common bright set including zero. For nonzero t∈T*, take its two extensions to F*, say f and f+τ. Both are nonprincipal. Their Fᵢ values are

    Fᵢ(f)=mᵢ(t)+lᵢ(f),             Fᵢ(f+τ)=mᵢ(t)−lᵢ(f),

where mᵢ is the minority sum and lᵢ the sum from the other two planes. If t∈Hᵢ then mᵢ=±4, so the bounds on both values force lᵢ=0. If t∉Hᵢ then mᵢ=0. In particular Qᵢ vanishes on Hᵢ, and at a common bright t≠0 exactly the indices with t∈Hᵢ have the **same** sign on both extensions. The two triple products both equal −64. Thus the number of signs that change is even, giving

    1_{H₁}(t)+1_{H₂}(t)+1_{H₃}(t)=1 mod 2     for all t∈C.        (1)

This includes zero since all three indicators are one there.

Moreover, Uᵢ∩Uⱼ=0 for each pair. Indeed Hᵢ∩Hⱼ lies in C by Qᵢ+Qⱼ=Qₖ; hence it lies in all three H's by (1). For fixed minority points xᵢ, at each nonzero t of this intersection the product is 64χ_t(x₁+x₂+x₃)=−64. A linear functional cannot be one on all nonzero vectors of a subspace of dimension at least two. Thus dim(Hᵢ∩Hⱼ)≤1, and it equals one since each H has dimension three in the five-space. Taking annihilators proves disjointness of the two directions.

## 3. Coordinates and the test on a minority direction

Write t∈T* as (s,z₁,z₂,z₃), where s is its restriction to I and zᵢ=t(eᵢ). From the mixed coefficients of Mᵢ and the fact that Qᵢ vanishes on its radical, including the coordinate dual to eᵢ, we get

    Qᵢ = bᵢ(s) + ℓⱼ(s)zⱼ + ℓₖ(s)zₖ,         ℓⱼ(s)=s(rⱼ)+aⱼ.       (2)

The linear coefficient aⱼ of zⱼ agrees in the two forms containing it by their sum relation; bᵢ(0)=0. As s varies, ℓ=(ℓ₁,ℓ₂,ℓ₃) takes each triple of the parity of a=(a₁,a₂,a₃) once, since r₁+r₂+r₃=0 and any two are independent. For each i let sᵢ be the unique s with ℓⱼ=ℓₖ=0. Summing the sign of (2) first over z gives 8(−1)^bᵢ(sᵢ), hence bᵢ(sᵢ)=0.

Let pᵢ be the dimension of the image of Uᵢ in T/I. These elementary facts will be used:

* For pᵢ=2, at each s the condition t∈Hᵢ fixes exactly one pair zⱼ,zₖ; zᵢ is free.
* For pᵢ=0, Uᵢ=I, so setting s=0 in (2) shows aⱼ=aₖ=0.
* For pᵢ=1 the direction Uᵢ meets I in a line ⟨uᵢ⟩, and projects to a line represented by vⱼ eⱼ+vₖ eₖ modulo I. At each s with s(uᵢ)=0, membership in Hᵢ imposes one equation with coefficients (vⱼ,vₖ) on (zⱼ,zₖ), and at any other s it is impossible. Since Qᵢ vanishes on Hᵢ, the coefficient pair (ℓⱼ(s),ℓₖ(s)) must be zero or (vⱼ,vₖ) when s(uᵢ)=0. If (aⱼ,aₖ)≠0 then s=0 gives (vⱼ,vₖ)=(aⱼ,aₖ). At the other s killing uᵢ, the difference (s(rⱼ),s(rₖ)) from the coefficient pair at zero is nonzero and hence also (aⱼ,aₖ). Consequently

      uᵢ=aₖrⱼ+aⱼrₖ      when pᵢ=1 and (aⱼ,aₖ)≠0.               (3)

Only simultaneous permutations of the indices of Pᵢ, eᵢ and rᵢ are used in the following cases. They preserve the normal form and all the phase relations, so the four weights of a may be represented by 000, 110, 100 and 111.

## 4. Odd weight of a

For each i the slice s=sᵢ has ℓ equal to the unit vector at i. Here Qᵢ=0 identically while Qⱼ=Qₖ is zᵢ plus a constant. Thus C on this slice consists of four points with zⱼ,zₖ free. On these four points 1_{Hⱼ} depends only on zₖ, and 1_{Hₖ} only on zⱼ. The sum of these functions is affine. If pᵢ=2 then 1_{Hᵢ} would be the indicator of a singleton in this square, not affine, contradicting (1). Thus pᵢ≤1 for **each** i.

* For a=100, both p₂,p₃ must equal one by §3. Both U₂,U₃ project to ⟨e₁⟩ modulo I, hence are two-spaces in the same three-space I+⟨e₁⟩. They intersect, contradicting §2.
* For a=111 all pᵢ=1 and (3) gives uᵢ=rᵢ. In the slice ℓ=100 we have s(r₂)=s(r₃)=1, so H₂,H₃ are absent. The equation of H₁ fixes z₂+z₃ and thus covers only two of the four points of C there. This contradicts (1).

## 5. Weight two

Take a=110. Each pᵢ is one or two. Whenever pᵢ=1, equation (3) gives uᵢ=r₃, so at most one can have dimension one. Choose s with ℓ=000. This is s₁=s₂=s₃, and by (2) all eight z are in C. Each dimension-two projection gives a two-point line parallel to its free coordinate. Three such lines do not cover eight points. If pᵢ=1 for one index then its Hᵢ contributes at most four points and the two lines contribute two each. Equality is necessary, so these sets must be disjoint. The two lines, parallel to the zⱼ and zₖ axes respectively, must both lie in the complement of the Hᵢ slice. This complement is the other affine plane with the same nonzero normal (aⱼ,aₖ) on zⱼ,zₖ. Its direction cannot contain both axes. This contradiction disposes of weight two.

## 6. Weight zero

If a=000, then all Qᵢ vanish on I⊥ in F* by (2) at s=0. Apply [kernel and matching, §6](https://github.com/mxym/math/blob/39933ef96ddd41a88f1a325dbbc8d46dc9c68399/research/theory-2026-12-13/sidon12-size76-40-dark-cells-kernel-and-matching/README.md). In F/I we have three six-caps, matched in six zero-sum triples. Each plane in Pᵢ projects to a pair of points of its cap; each has two lifts on a line in I, with the same direction for the two fibers. The three directions used within Pᵢ are the three different nonzero vectors of I. At a matched position this direction is the same in the three caps. Therefore the six matched positions are partitioned into the **same three pairs** for all i.

Let U be the even-weight subspace on the six positions modulo its all-ones vector. The three pair indicators modulo the all-ones word are precisely the three nonzero elements of a plane J₀≤U: their sum is zero and they are different. Under the isomorphisms φᵢ of the cited result they map to the three within-plane projected differences. These all lie in Aᵢ/I since the original plane directions are in Aᵢ, and are distinct nonzero vectors, so

    φᵢ(J₀)=Aᵢ/I.

But A₁/I and A₂/I meet in dimension one, since dim T=5. It follows that J₀ and T₀J₀ meet in dimension one for T₀=φ₁⁻¹φ₂. This is incompatible with T₀²+T₀+1=0. Indeed, if 0≠T₀x belongs to J₀ with x∈J₀, then x and T₀x are independent (there is no nonzero fixed vector). Their plane is invariant because T₀²x=x+T₀x. Thus the intersection would have dimension two. This closes the last case.

## 7. Independent finite checks

Run `python3 -BS controls.py` with assertions and compare controls.log. The proof above does not depend on these finite checks.

First, the program generates all 32768 polynomials with five linear and ten quadratic coefficients and zero constant, retaining those with the required polar support, mixed entries and sign sum. There are twenty per support, giving 168 literal triples adding to zero. It independently checks equality with the following parametrized list. The program keeps all eight strings a, sets r₁,r₂,r₃ to the three nonzero vectors in that order in binary mask coordinates, and independently varies the two free linear parts and the two free quadratic coefficients of the bᵢ in (2); the third follows by addition. It tests the sign sums and polar supports. In each Aᵢ all 35 two-spaces are tried; six have Qᵢ vanishing on their annihilator. The program then counts literal triples, disjoint triples, and those still satisfying (1).

| a | triples of quadratics | minority triples | disjoint | odd cover |
|---|---:|---:|---:|---:|
| 000 | 64 | 13824 | 3520 | 64 |
| 100,010,001 (each) | 16 | 3456 | 832 | 0 |
| 110,101,011 (each) | 16 | 3456 | 1280 | 0 |
| 111 | 8 | 1728 | 896 | 0 |

The 64 at 000 are intermediate parity choices, **not** genuine solutions of the matching problem. One parity witness is printed as three truth-table masks (bit t is Qᵢ(t)) and the nonzero vectors of each of the three directions. Separately, of all 20160 invertible maps of a binary four-space, 112 satisfy the polynomial in §6. These inputs are generated by adjoining columns outside the previous span, with 15,14,12,8 choices. The program checks independence, total count, distinctness and lexicographic order, hashes the entire ordered list using one byte per column, and prints the four columns at all 112 hits. With all 35 planes the intersection has dimension zero in 3360 cases and two in 560, never one. Finally the program rechecks the previously exhibited six-dimensional positive and negative phase controls on their actual coordinates. The positive one's three pair planes are pairwise disjoint, in agreement with §6; those controls are not dimension-five lifts.
