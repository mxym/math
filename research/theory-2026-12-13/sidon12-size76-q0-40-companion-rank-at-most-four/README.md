# A three-plane companion cannot lie in a four-plane opposite cut

We use the size-76, affine width at most 45, nonzero total g, polar rank ten, q(a)=0, split 36+40 setting, with rank two on the projected 40-side, signed mean λ=0 and cell profile (12,12,12,4). Use [the physical companion notation](https://github.com/mxym/math/tree/5ac28b07ebac63fdd231ca894d4d89dc2c977dd3/research/theory-2026-12-13/sidon12-size76-q0-40-physical-companions). The first claim uses only the indicated cut geometry, not W:

* If the 24-point cut T=B∪C has D_A=4 planes, B cannot have three internal planes. The same holds with A,B interchanged.
* Combining this with the previous local obstructions, the two projected companion tensors A₀,B₀ on K=E/W both have rank at most four. This does not exclude rank four or the full profile.

## 1. Four planes allocate the degrees

The two cells B and C have twelve points each in their E coordinates, where dim E=8. Each sums to zero. They are distinguished by the last bit in a translated nine-space. Let F be the Walsh transform of T. By the anti-radical cut it has magnitude at most eight off zero. Thus both cells span E affinely: at every nonzero frequency in E* the sum and difference of their transforms v_B,v_C have magnitude at most eight.

Use g_i=v_i/4 modulo two, with polar matrix M_i=∑xxᵗ over the cell. Let J_T be the normalized inverse transform of (−1)^(F/4). The exponent is g_B+g_C on E*, independent of the last frequency bit since both cell spectra are divisible by four. Thus J_T is supported in E and equals the normalized eight-variable inverse there. The fourth moment gives D_A=2+16J_T(0). If D_A=4 then J_T(0)=1/8, so J_T has six-dimensional linear support H and there

    8J_T(x)=(−1)^Q_T(x),      Q_T(0)=0.

The form Q_T has nondegenerate polar form ω_T on H. More explicitly, for an alternating tensor M of rank r we call its image S its support. It induces a nondegenerate map S*→S; the inverse map gives the symplectic form on S. For a quadratic with polar tensor M and nonzero sign mean, the exponent is constant along the radical S^⊥, so its sign inverse is supported on S. Completing the square on S* identifies its dual polar form with that inverse symplectic form. Thus here H is the support of M_B+M_C and ω_T the inverse form there.

For x in T let d(x) count planes of T through x. Inverting F³=(40+24γ)F+24·512 δ₀, with γ=(−1)^(F/4), and subtracting 70 triples with repetitions gives

    1+d(x)=4 ∑_{y in T} J_T(x+y).                               (1)

Suppose B has three planes. The augmented affine-dependency code of its twelve points has dimension three by affine spanning, and contains 1 (the all-ones word). Each plane gives a weight-four word, so all six words other than 0,1 have weights four and eight. Thus the three planes are disjoint: two meeting in one point would yield a weight-six word, while two meeting in two points would give three representations of one direction, impossible by the two physical lifts along g. Hence every B point has degree at least one.

For a B point the sum (1) uses just B points in its own H-coset. Each occupied intersection has at least four points since the summands on the right are at most 1/2. There are at least three such intersections by affine spanning in E/H. Hence there are exactly three of size four. All the B points have degree one, **all differences inside each intersection are zeros of Q_T**, and no plane is mixed. Therefore C has precisely one internal plane.

### Two consequences for C

Let K_C be its augmented dependency code of dimension three. It has a basis 1, a plane indicator of weight four, and a word of weight six. The last word meets the indicator in two positions since their sum also has weight six (the plane and its complement exhaust weights four and eight, and there are no weight-two words). Thus K_C is self-orthogonal. Its dual, the augmented evaluation code of dimension nine, has dot-product radical K_C. Its Gram rank is six, and the constant row pairs to zero with every row. Therefore **rank M_C=6**.

Also **the sign of g_C has mean zero**. Indeed the spectrum is 0,±4,±8 away from zero. The second and fourth moment sums are 256·12 and 256·(3·12²−24+24), respectively. Removing the principal value 12 gives fourteen magnitudes eight and 127 magnitudes four; including the principal position gives weight 128 for g_C.

## 2. The partition and the two forms

Write the three planes of B as offsets plus two-spaces U₁,U₂,U₃. Affine spanning forces the directions to be in direct sum U of dimension six and the two relative offsets independent modulo U. The tensor M_B is the sum of the three plane tensors abᵗ+baᵗ (a,b a basis in each plane). Its inverse form ω_B on U is the direct sum of their symplectic forms. Since each plane contributes a signed four precisely at frequencies killing it,

    g_B(t)=1 + ∑_{i=1}^3 1_{t restricted to U_i nonzero}   mod 2.

The normalized inverse J_B of its sign is supported on U and equals

    8J_B(x)=(−1)^Q_B(x),        Q_B(x)=∑_{i=1}^3 1_{x_i nonzero} mod 2,

where x_i is the U_i component. This follows directly by multiplying the three two-dimensional transforms, each of which is −1/2 at zero and +1/2 elsewhere before the global minus sign.

Each of the three planes in B projects into at most three H-cosets, so its image has size one or two. In the latter case it places two points in each of two cosets. Make a multigraph on the three occupied cosets, one loop for an unsplit plane and one edge between the two cosets for a split plane. Every vertex has degree two counting a loop twice, since each intersection has size four. Up to names there are just three possibilities: three loops, a loop and a double edge, or a triangle.

All relabelings below can be performed in one affine system. Within a plane any permutation of its four points is affine (the binary affine group in dimension two has order 24). Choose independent linear bases in the U_i, and adjust the three plane origins by one translation and choices on the two independent relative offsets. These choices define an invertible affine map of E because the directions are a direct sum and the offsets independent modulo U. In particular no independent change of coordinates in C is involved. The argument below could equally be read as simply naming the actual points of B. Direction spaces, H and the polar tensors are carried by the common linear part.

## 3. Three loops

Then all U_i lie in H, hence U=H. The sign exponents g_B and g_B+g_C are both constant along H^⊥ by their nonzero means and common support. So is g_C. But M_C has rank six, so H^⊥ must be its entire radical. Factoring by it gives a nondegenerate quadratic sign with nonzero mean, contradicting Section 1.

## 4. One loop and a double edge

Let U₁ be the loop direction. In the other two planes take bases a_i,b_i for i=2,3 so a_i is the direction within each half and b_i moves between the halves. Put P′=⟨a₂,a₃⟩ and b=b₂+b₃. Let d be the difference between a chosen origin in each of the two halves sharing the first edge coset, using b_i to choose the corresponding origins in the other edge coset. Then d is outside U and d+b is the difference in the other coset. Both

    P′+⟨d⟩,     P′+⟨d+b⟩

are totally singular three-spaces for Q_T: each comes from four points in the same H-coset whose pair differences are zeros of Q_T. Indeed the three directions from one fixed point are singular and their pair sums are singular, so their span is totally singular. The loop U₁ is totally singular as well. Consequently

    H = U₁ ⊕ ⟨a₂,a₃,b,d⟩,      H∩U = U₁ ⊕ ⟨a₂,a₃,b⟩.

The first equality uses six independent displayed directions in H. The four-space ⟨a₂,a₃,b,d⟩ is the ω_T-orthogonal complement of P′ in H, by containment and dimension. Thus U₁ pairs perfectly with P′. Also ω_T(d,d+b)=1: otherwise the two singular three-spaces together would span a totally singular four-space in a nondegenerate six-space. It follows that Q_T(b)=1.

The mean of the sign of g_C is the sum of J_B(x)J_T(x), so it is 1/64 times the sign sum for Q_B+Q_T on H∩U. Write x=y+p+εb with y in U₁, p=t₂a₂+t₃a₃ in P′, ε a bit. Directly,

    Q_B(x)=1_{y≠0}+(1+ε)(t₂+t₃),
    Q_T(x)=ε+ω_T(y,p)+εω_T(y,b).

Summing over p gives zero except at the unique y pairing with p as (1+ε)(t₂+t₃). For ε=0 this y is nonzero; for ε=1 it is zero. Both surviving sums equal −4, so the total is −8, again contradicting zero mean.

## 5. Triangle

Take a_i as the within-half direction of plane i. Choose one origin in each half and let b_i be the difference of those origins, so a_i,b_i form a basis of U_i. At each vertex, where halves of planes i,j meet, let d_ij be the difference of their two chosen origins. Then

    b=b₁+b₂+b₃=d₁₂+d₁₃+d₂₃.

Each ⟨a_i,a_j,d_ij⟩ is totally singular for Q_T by the same pair-difference argument. The space P′=⟨a₁,a₂,a₃⟩ is also totally singular, since every pair occurs at a vertex. Thus P′ is its own ω_T-orthogonal complement in H. As d_ij is outside U, it pairs to one with the remaining a_k and to zero with a_i,a_j. Two of the d_ij are independent modulo U by independence of the plane offsets. Hence

    H+U=E,     S=H∩U=⟨a₁,a₂,a₃,b⟩.

On S the two inverse forms ω_T and ω_B agree: both vanish on P′ and pair each a_i to one with b. For every x in S, define a covector on E by ω_T(x,·) on H and ω_B(x,·) on U. The agreement on S makes the covector well-defined, and this is an injective linear map of S into E* by nondegeneracy. Applying M_B+M_C or M_B to this same covector gives x in either case. Their sum M_C therefore has a kernel of dimension at least four, impossible by rank six.

This proves the first claim.

## 6. Consequence for the projected tensors

Write A₀ and B₀ for the projections of M_P+M_A and M_P+M_B to K=E/W. Recall that these are alternating tensors, and that the exterior product A₀∧B₀ vanishes by the [four-cell moment lemma](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset). In that lemma the two coefficients are the sums of the corresponding label halves; the projected four matrices sum to zero, so they are exactly these two tensors up to order.

Suppose A₀ has rank six. Then B₀ is zero or A₀. Indeed take A₀=12+34+56 in exterior coordinates. In A₀∧B₀=0 a term of B₀ joining different basic pairs is detected by the untouched third pair, hence vanishes. The three coefficients on the basic pairs agree by looking at unions of two pairs. Equality of the tensors has already been excluded in [the unequal-tensor result](https://github.com/mxym/math/blob/ee8e8d89637e288fa6eb339d4e873fd6633d6f39/research/theory-2026-12-13/sidon12-size76-q0-40-unequal-projected-companions/README.md). Thus B₀=0. The physical tensor M_P+M_B then has rank at most four, as its restriction to the codimension-two annihilator of W is zero.

For a companion i with p_i internal planes, the inverse J₀ of the cut sign for P∪i has value (1+p_i)/16 at zero by the 16-point fourth moment, and p_i is 0,1 or 3 by the physical lift classification. Thus its physical tensor has rank 8,6 or 4 respectively. In particular p_B=3. Now use i=A. The rank of its physical tensor is at least six. If it were six, its six-dimensional support would meet W trivially since projection still gives rank six. In that event the sign inverse J_T for the opposite cut would have value 1/16 at zero: indeed

    J_T(0)=[J₀(0)+J₀(u)+J₀(v)−J₀(u+v)]/2,

where u,v are the W elements with ξ negative. This follows by multiplying the signs by the factor negative just on restriction ξ. It gives D_A=3, already excluded by [the three-plane obstruction](https://github.com/mxym/math/blob/69dd60a4b50d3b0890a6d154d02bae9b63df59c7/research/theory-2026-12-13/sidon12-size76-q0-40-no-three-planes/README.md). In rank eight every value of J₀ has magnitude 1/16, giving D_A≤4. Since the earlier obstructions give D_A≥4, necessarily D_A=4. This contradicts the first claim with p_B=3. Exchanging A,B proves the asserted upper bound four on both projected ranks.
