# The 24 case in Type II with two twelves has only two possible pairs of eight-cells

Keep the hypotheses and labels of [the cross-histogram dichotomy](https://github.com/mxym/math/blob/86de2499a8b75823746b47c7189dfe37b23e8ef6/research/theory-2026-12-13/sidon12-type-II-cross-dichotomy/README.md): a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, second-weight-bit polar rank ten on g⊥, q(a)=0 at the nonzero radical element, 36+40 split, projected 40-side rank two, λ=1/8, Z empty, L nonconstant. Here we assume **Type II, physical sizes 12,12,8,8, and cross-support weights 24,16,16 in some order**. In particular none of the peak restrictions below are inferred for the case of three weights sixteen.

We prove that c=0, N is a twelve and C is an eight. Either H or D is the other eight. We also give the common ordinary peak pattern and the possible positions of the unique projected repetition. This is a necessary reduction, not existence or exclusion of the remaining cases.

## 1. Coordinates and the 24-case inputs

For the [Type II frame](https://github.com/mxym/math/blob/8c4c4800e5f3d776bd02c0e25cca2390b8419b8c/research/theory-2026-12-13/sidon12-type-II-two-plane-reduction/README.md) use **linear** frequency coordinates (y,b), y=x+la, b=(l,w), where a is the frame parameter. Thus y=0 refers to the new four-bit coordinate and b=0 to the two-bit vector (0,0). Use E=⟨1,4⟩ in the four-space and Q(y)=y₁y₂+y₃y₄. Each list index has coordinates in the dual physical splitting, so the first physical component evaluates y, the second evaluates b. All pair counts in a cell retain index multiplicities.

Only ordinary (unweighted) coefficients Fᵢ are used below; a **peak** is a nonprincipal frequency with |Fᵢ|=8. Put qᵢ=Fᵢ/4 modulo two, Mᵢ its polar, which is the cell's binary second moment on the projected six-space K. Write rᵢ for the number of unordered coincident pairs in K, hᵢ for the number of peaks. Note that qᵢ(0) is one on a twelve-list and zero on an eight-list.

By §§2–3 of the dichotomy, ∑ rᵢ=1. The complement of the three supports consists of the eight points over two distinct **nonzero** y values e,f, i.e. the affine three-space

    Ω = {e,f} × F₂².

In fact the total support has 56 points, all three support functions depend only on y, and the principal frequency is occupied because two lists have size twelve and two have size eight. All peaks lie in Ω. There the four qᵢ are equal. By (4) of the dichotomy there are 30−2−56/2=0 completely zero nonprincipal positions. Consequently each of the eight positions in Ω either has its common qᵢ value one (four magnitudes four), or has it zero and is the peak of exactly one cell.

The sum of two points of Ω lies outside Ω. In particular an eight-list cannot have affine dimension at most four: its annihilator would have two independent nonzero frequencies and their sum, all peaks. Here and below the annihilator is that of the affine direction. For a twelve-list two distinct peaks have disjoint minority pairs of indices, polar pairing zero and sum frequency of magnitude four, as proved in §3 of the dichotomy.

## 2. Only c=0 remains

For c=1,a=0 the frame proof already forbids this physical layout. If c=1,a=1, both N and C have rank two and hence cannot be eights: their augmented Gram bound gives affine dimension at most four. This forces H to be an eight. If c=1,a=2, N has rank two and at least one of H,D must be an eight. In each case the forced eight among H,D has rank four and marked parity weight 32. By §2 of the frame proof it has an **ordinary** peak z=(x,l,w)=(0,0,1), with y=0, forbidden by Ω.

Thus c=0. The polar ranks in order H,N,C,D are 6,2,4,6. The rank-two N is necessarily a twelve. Using the parity formulas of the frame proof and invariance of the polar under affine corrections, the respective polar tensors are those of

    Q(y)+lw,       lw,       y₂y₄+lw,       Q(y)+y₂y₄+lw.               (1)

In particular the restriction of each polar to the b-plane is nonsingular. We have a common b-linear correction in the four ordinary parities: every difference qᵢ+qⱼ is independent of b by §3 of the dichotomy.

## 3. Every twelve has at most three peaks

Four distinct peaks in one twelve would be linearly independent. Indeed an odd number cannot sum to zero in the origin-free affine space Ω, and two distinct vectors cannot sum to zero. For a zero sum of four, the product of their evaluation vectors would be constant. But after adjusting each evaluation by its majority sign, the product has exactly eight negatives from the four disjoint two-element minority sets, neither zero nor twelve.

Such four independent peaks would span the full four-space ⟨e,f⟩×F₂² (the two different nonzero vectors e,f are independent). Their span would be totally isotropic for the polar of that twelve by pairwise orthogonality. This contradicts (1) on the b-plane. Thus hᵢ≤3 for each twelve.

For a twelve, Parseval in the actual six-dimensional coordinates gives

    64(12+2rᵢ)=16 wt(qᵢ)+128+64 hᵢ,      hᵢ=10+2rᵢ−wt(qᵢ)/4.        (2)

The 128 is the correction at zero: 12² rather than 4². In particular for N the possible parity weights are 16,32,48 by rank two. Weight 16 gives at least six peaks. At weight 32 a repetition gives four peaks. At weight 48 nonnegativity would require r_N=1 and h_N=0. But deleting the two equal indices would leave a zero-sum ten-list with the same rank two. If its affine dimension is d, its augmented columns (1,y) have rank d+1 and their Gram has rank two, so 2(d+1)−10≤2 by the product rank inequality. Thus d≤5. Some nonprincipal character has all ten evaluations identical; replacing the two deleted entries leaves magnitude at least eight. It must be a peak, a contradiction. We conclude

    r_N=0,       wt(q_N)=32,       h_N=2.                               (3)

The distinguished constant in q_N comes from its size, not its weight. Specifically

    q_N(y,b) = 1 + lw + u(y) + v(b)

for linear forms u,v. The weight 32 implies u≠0, since the quadratic on b alone is nonsingular.

At a twelve-list peak t the sum of the two minority **points** is Mᵢt: this moment product sums exactly the points whose evaluation bit is one, and the sum of all twelve entries is zero. Since N has no repeated point, M_N t is nonzero. By (1) this says the b coordinate is nonzero. The two N peaks are orthogonal for M_N, so l₁w₂+l₂w₁=0. Thus the two nonzero b vectors coincide, say n, and the two peaks are (e,n) and (f,n).

## 4. Counting all ordinary peaks

Both N peaks have q_N=0. Hence u(e)=u(f), and the two functions q_N(e,b) and q_N(f,b) agree. Since each is a nonsingular binary quadratic on two bits, each has either one or three zeros. By §1 the total number of ordinary peaks is therefore

    ∑ hᵢ = 2·#{b:q_N(e,b)=0} ∈ {2,6}.                               (4)

A rank-six eight-list has full affine dimension by its moment image, no repetition by its augmented rank seven and the all-ones dependency, and no peak. If H,D were both eights then C would be the other twelve with r_C=1. Rank four gives wt(q_C) in {24,32,40}; by (2) its peak count is 6,4 or 2. Only two is at most three. This would give exactly four peaks in total, contradicting (4).

Thus one eight is C. Its rank four gives affine dimension at most five by the augmented bound, and §1 rules out smaller dimensions. Its unique peak spans the annihilator of its direction. This annihilator lies in ker M_C (translate the even zero-sum list into its direction), which in (1) is E×{0}. Rename e,f if necessary so the C peak is (e,0) with e∈E nonzero.

Write X₈ for the other eight, Y₁₂ for the other twelve, one each of H,D. Since N and C already have three peaks together, (4) forces six. Exactly one more b value m besides 0,n has q_N(e,m)=0. The only possible peak table is

| cell | nonprincipal ordinary peaks |
|---|---|
| N | (e,n), (f,n) |
| C | (e,0) |
| X₈ | none |
| Y₁₂ | (e,m), (f,0), (f,m) |

Here n,m are distinct nonzero two-bit vectors; the omitted fourth b is n+m. Orthogonality of (e,m) and (f,0) for M of Y₁₂ gives B_Q(e,f)=0, since the polar of y₂y₄ kills e. Also q_N(e,0)=q_N(f,0)=0 gives u(e)=u(f)=1.

The unique repeated pair belongs to C or to Y₁₂. Explicitly, by (2) and by 64(8+2r_C)=64+16 wt(q_C)+64 h_C for the eight-list C, the remaining alternatives are

| r_C | r of Y₁₂ | wt(q_C) | wt(q of Y₁₂) |
|---:|---:|---:|---:|
|0|1|24|36|
|1|0|32|28|

All restrictions here are necessary. We have not assumed that any choice in these tables extends to a joint signing or a Sidon set.

Proof archive: `sidon12-size76-40-type-II-twenty-four-peak-table.zip`, SHA-256 `55cb4b2b011569d2828472c5a0c477aced22b4379c75c200d5e78e5959783b39`.
