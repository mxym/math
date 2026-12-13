# The four-cell quotient: six-cap matching and a common-kernel obstruction

Assume the [dark four-cell hypotheses](https://github.com/mxym/math/blob/c5fd14ca4f6250965b9006a687ccd564e6ba573a/research/theory-2026-12-13/sidon12-size76-40-positive-dark-four-cell/README.md): a size-76 binary Sidon set in dimension twelve, width at most 45, nonzero sum g, second weight bit of polar rank ten on g⊥, q(a)=0 at its nonzero radical point, split 36+40, projected 40-side rank two, λ=1/8, Z empty, cell sizes (12,12,12,4), and **g₄^ξ identically zero**. No condition on the common affine L is needed.

Recall that X=E⊕B with dim B=2 labels the cells, and E=K⊕W where dim K=6 and W is the marked two-space. One common translation puts the four-cell at D, a plane of direction D with dim(D∩W)=1. Use F=E/D and the actual projected twelve-sets P₁,P₂,P₃ there, always in the same coordinates. No independent phase changes are made. Let Fᵢ be their Walsh transforms and put

    bᵢ(t)=Fᵢ(t)/4 mod 2,   Qᵢ=1+bᵢ,   Mᵢ=∑_{x∈Pᵢ} xxᵗ,   Aᵢ=im Mᵢ,  T=A₁+A₂+A₃.

All vector spaces and exterior operations below use the binary field. We use the following facts from the cited result:

* Pᵢ is the disjoint union of its only three planes. Fᵢ(0)=12; Fᵢ(t)=0,±4 for t≠0. The quadratic Qᵢ on F* vanishes at zero, has sign sum 16 and polar matrix Mᵢ of rank four.
* Q₁+Q₂+Q₃=0, hence M₁+M₂+M₃=0. The 27 nonprincipal common bright positions (those where all Qᵢ vanish) have F₁F₂F₃=−64. There is no cross-cell zero-sum triple.
* Two index pairs are identified in the four-cell on projection modulo W, and exactly **one more** across the three other cells together. Any nonzero direction in a cell before quotienting E by D has capacity two in total, across the cells.

**Result.** The common physical quotient forces dim T≤5. If dim T=5 then dim(A₁∩A₂∩A₃)=2, with the form and kernel restriction in §5. The case dim T=4 also has a kernel restriction. Neither lower-dimensional case is declared impossible here. Section 6 separately analyzes a quotient-only subtype before the physical kernel is imposed; the positive example there illustrates why a phase-only test does not prove the result.

## 1. Two ways to the same five-space

Let d be the nonzero vector of (W+D)/D in F. It is nonzero because dim(W∩D)=1 while dim W=2. The same quotient space

    J=E/(D+W)

is reached by F=E/D → F/⟨d⟩=J or by K≅E/W → (E/W)/((D+W)/W)=J. These maps send each actual point of E to the same class. We identify alternating matrices with bivectors, using one copy of each off-diagonal coefficient. Under a linear map p they transform by M↦pMpᵗ, or equivalently by the exterior square. These second moments do not change on translation, by even cardinality and zero cell sum.

By [the positive repeat result, §2](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md), the second moments on K of two different label halves have wedge zero. Here different means from distinct partitions into two pairs of labels. After projection to K the four-cell consists of two values each twice, so its second moment there is zero. Each of the three halves containing it therefore gives just the second moment of its companion twelve-cell. These halves are from distinct partitions, so all three pairwise wedges vanish on K. Passing to J and using the other route shows that for p:F→J,

    (Λ⁴p)(Mᵢ∧Mⱼ)=0,     or equivalently     d∧Mᵢ∧Mⱼ=0.            (1)

For the equivalence, extend d to a basis: exactly the exterior terms containing d die on projection.

## 2. The direction count from the quadratic sign

Let ℓᵢ(h) count unordered pairs from Pᵢ with difference h≠0. Since Fᵢ²=16bᵢ+128δ₀ with bᵢ read as zero or one, inversion gives

    2ℓᵢ(h)=2+(1/8) ∑_{t∈F*} (−1)^Qᵢ(t) χ_t(h).

The sign sum at zero is 16, so Qᵢ vanishes on its radical ker Mᵢ: otherwise translation by a radical element would cancel the sum. The sum above vanishes for h∉Aᵢ by the same cancellation. For h=Mᵢt₀, translate by t₀ to obtain

    ℓᵢ(h)=1+(−1)^Qᵢ(t₀) for h∈Aᵢ,     ℓᵢ(h)=1 otherwise.    (2)

The first formula is independent of the choice of t₀.

In particular

    1 ≤ ℓ₁(d)+ℓ₂(d)+ℓ₃(d) ≤ 5.                                 (3)

Indeed d has four lifts in E, exactly two belonging to W. Among those two lifts **combined** there must be exactly the one remaining projected coincidence. No pair of a twelve-cell lies in D because its projection to F is injective. The other two lifts have capacity two each. This proves (3) without assigning the W pair to any particular cell.

## 3. Full combined support is impossible

Every two supports span T since Mᵢ+Mⱼ=Mₖ. Suppose dim T=6. The projected form Nᵢ=(Λ²p)Mᵢ on J* has rank four when d∉Aᵢ, with image p(Aᵢ), and rank two when d∈Aᵢ: in the latter case choose a symplectic basis of Aᵢ starting with d, so exactly one basic pair disappears.

Two N's cannot both have rank four. Their wedge vanishes by (1), so they would have the same support: indeed, in a basis with the first form 12+34 (ij means the wedge of basis vectors i,j), writing the second as G+5∧z with G,z on the first four coordinates forces (12+34)∧z=0. Multiplication by 12+34 maps the four basic vectors to four independent triples, so z=0. But the sum of the images p(Aᵢ)+p(Aⱼ) would have dimension five, a contradiction. Exactly one rank four is also impossible: the two rank-two forms have zero wedge and hence their two supports meet, so their sum, equal to the third, has rank at most two on a space of dimension at most three. Thus

    d∈A₁∩A₂∩A₃.

For any permutation i,j,k, ker Mᵢ and ker Mⱼ are disjoint because Aᵢ+Aⱼ=F. As Mᵢ=Mₖ on ker Mⱼ, the image Mᵢ(ker Mⱼ) has dimension two and equals Aᵢ∩Aₖ. Pick t∈ker Mⱼ mapping to d. Since Qⱼ(t)=0 and Q₁+Q₂+Q₃=0, we have Qᵢ(t)=Qₖ(t). Formula (2) now makes ℓᵢ(d)=ℓₖ(d). Thus all three counts are the same, either all zero or all two. Both contradict (3).

This proof does not assume pairwise intersections coincide. Indeed for M₁=34+56, M₂=12+56, M₃=12+34, the rank-four forms sum to zero with dim T=6 but their pairwise support intersections are the three different basic two-spaces. This example is about the matrices alone, not a claim of admissibility. For comparison, if the three supports do share a two-space I=⟨r,s⟩, the obstruction (1) can also be seen directly. In that case the image M₁(ker M₂)=I means that, in the splitting A₁=I⊕U, the component of M₁ in Λ²U vanishes: ker M₂ restricts to every functional on U and kills I. The cross part has full rank. Similarly for A₂, so we can write

    M₁=r∧a+s∧b+c₁r∧s,     M₂=r∧x+s∧y+c₂r∧s

where a,b,x,y are independent modulo I. Their wedge is r∧s∧(a∧y+b∧x). Multiplication by a∧y+b∧x on the external four-space is injective on vectors, since it maps the four basis elements to distinct basic triples. Therefore d would have to lie in I. This shortcut by itself would not cover the general case.

## 4. Support dimension four

If dim T=4 then Aᵢ=T for all i. In dimension four the Pfaffian of M is M₁₂M₃₄+M₁₃M₂₄+M₁₄M₂₃ in any basis of T. It is one for each of the three nonsingular forms. Its polarization is the top coefficient of the wedge, so M₁∧M₂ is the nonzero volume element of T. Consequently **d∈T** by (1). This is a restriction only.

## 5. Support dimension five

The Aᵢ are three distinct hyperplanes of T. Their common intersection I has dimension three or two, according to whether their three normal vectors in T* span dimension two or three.

If dim I=3, take Aᵢ=I⊕⟨eᵢ⟩ with e₃=e₁+e₂. Write Mᵢ=eᵢ∧rᵢ+Cᵢ with rᵢ∈I and Cᵢ∈Λ²I. The sum relation gives a common rᵢ=r and ∑Cᵢ=0. Rank four means r∧Cᵢ is nonzero by expansion of the Pfaffian. Three nonzero volume elements in dimension three over the binary field do not sum to zero. This excludes this case.

For dim I=2 choose e₁,e₂,e₃ dual to the three normals, so Aᵢ=I+⟨eⱼ,eₖ⟩. No eⱼ∧eₖ term can occur in Mᵢ because neither other form can cancel it. The single external terms must cancel in pairs. Hence, with ω the nonzero element of Λ²I,

    Mᵢ = eⱼ∧rⱼ + eₖ∧rₖ + cᵢω,       c₁+c₂+c₃=0.

Every two of r₁,r₂,r₃∈I are independent by rank four, i.e. they are the three nonzero elements. Now

    M₁∧M₂ = ω∧(e₁∧e₂+e₂∧e₃+e₃∧e₁)
           = ω∧(e₁+e₂)∧(e₂+e₃),

so **d∈I+⟨e₁+e₂,e₂+e₃⟩**. This is not an exclusion. For example, controls.py realizes three individual quotient twelve-sets with this polar data, I=⟨1,2⟩, e₁,e₂,e₃=4,8,16 in binary mask notation, r₁,r₂,r₃=1,2,3 and cᵢ=0. The direction d=12 passes (1) and has counts 1,1,2, compatible with (3). These particular three lists are not claimed to satisfy the phase condition.

## 6. Independent quotient geometry before imposing (1) and (3)

Here impose just the three quotient conditions in the first two bullets above, and suppose a two-space I≤F satisfies Qᵢ=0 on H=I⊥ for every i. The following observation does not require dim T=6. In each case H is totally isotropic for Mᵢ and contains its radical: the image of H in the four-dimensional symplectic quotient has dimension at most two, while dim H=4 and the radical has dimension two. Thus Mᵢ(H)=I, and by (2) every nonzero direction in I is used twice in each Pᵢ. Already this conflicts with (3) **if** d∈I.

Project onto the sixteen-element group F/I, and let mᵢ(x) count the projected entries of Pᵢ at x. The transforms are Fᵢ restricted to H. Every nonprincipal frequency there is common bright, hence FⱼFₖ=−4Fᵢ. At zero the product is 144, so the all-frequency identity is FⱼFₖ=192δ₀−4Fᵢ. Inversion gives

    (mⱼ*mₖ)(x)=12−4mᵢ(x).                                    (4)

In particular no mᵢ can exceed three. No plane of Pᵢ can therefore have direction I. Each of the three nonzero directions in I, being used twice, is the direction of two opposite pairs of a plane in Pᵢ. Thus each of the three planes meets I in a different one-dimensional direction. It projects to two entries each of multiplicity two; projected planes within Pᵢ cannot overlap by (4). Hence mᵢ is twice the indicator of a six-set Cᵢ. Its nonprincipal Walsh coefficients after dividing by two have magnitude two. Squaring and inverting (principal square 36, others four) gives two ordered pairs per nonzero direction, so Cᵢ is a six-cap realizing all fifteen nonzero directions exactly once as unordered pairs.

Equation (4), divided by four, gives exactly one pair from Cⱼ×Cₖ summing to any given point of Cᵢ. Thus the six zero-sum triples of the C's give a perfect three-part matching. For each such triple the two-point fibers in the original P's must have identical I direction: otherwise their directions span I and some lifts already sum to zero in F, forbidden by the phase condition.

Number the triples by a=1,…,6, writing xᵢₐ for their respective entries. The even-weight subspace of the binary six-space modulo its all-ones vector is a four-space U. Every nonzero element of U has a unique representative of weight two, called an edge. The map

    φᵢ : U→F/I,    [z]↦∑ₐ zₐ xᵢₐ

is well defined since each cap sums to zero (sum its fifteen directions; each point occurs five times). It is an isomorphism since its edges map bijectively to the nonzero vectors. The matching says φ₁+φ₂+φ₃=0. Thus T₀=φ₁⁻¹φ₂ is invertible without a nonzero fixed vector. In fact it sends every edge to a disjoint edge: if it sent {b,c} to {a,c} with a,b,c distinct, then x₁(a)+x₂(b)+x₃(c)=0, violating the matching.

For completeness, T₀²+T₀+1=0. The dot product descends to a symplectic form on U since the radical on even words is exactly the all-ones line. For every v, disjointness gives ⟨v,T₀v⟩=0. Polarization shows T₀ is self-adjoint. For v≠0, the plane ⟨v,T₀v⟩ spanned by the two vectors is its own orthogonal complement. The vector T₀²v is orthogonal to both by self-adjointness and the preceding identity applied at T₀v. Thus T₀²v=v+T₀v, by invertibility and absence of fixed vectors.

## 7. Controls and scope

Run each of `python3 -BS controls.py`, `python3 -BS smoke.py`, `python3 -BS positive.py` with assertions enabled and compare the corresponding logs. No control is a premise of §§1–6.

* controls.py tests the five-dimensional example in §5 and a full-support example, all 64 possible kernel vectors for each and the direction formula.
* The two remaining programs give examples in the quotient-only subtype of §6. They take F as three two-bit blocks, lowest block first. In the corresponding dual blocks a,b,c they realize exactly the same three quadratics det(a,b), det(a,c), det(a,b+c), and I is the first two-bit block in F. Here det is the binary two-by-two determinant.
* smoke.py fixes one offset pattern per model and both direction families, giving **eight particular triples**. It lists all their actual points and all 64 joint target counts per triple. The minimum is sixteen in every row, so none can obey the required phase, even after changing the aggregate translation. This is a sample only.
* positive.py instead uses the matching on six positions with the cap (0,1,12,14,8,11), the map (x,y)↦(y,x+y) on the four-bit quotient, and its square. It lists the actual twelve-sets and directly checks all 256 spectral values including the label bits (four copies of zero at the zero label). It obtains one 40, thirty −8, 153 values of 8 and 72 zeros. The 27 nonprincipal common products are all −64; there is no cross-cell zero-sum triple in F. Thus the quotient spectrum and phase are genuinely compatible here. But dim T=6, so **no** physical lifting in the stated problem can preserve the extra W and occupancy conditions by §§1–3. This is neither an eight-dimensional lift nor a Sidon construction.
