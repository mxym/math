# Every opposite 24-section contains a plane

Retain the precise [physical-companion hypotheses and labels](https://github.com/mxym/math/tree/5ac28b07ebac63fdd231ca894d4d89dc2c977dd3/research/theory-2026-12-13/sidon12-size76-q0-40-physical-companions). In particular in the size-76, width-at-most-45, nonzero-g, rank-ten, q(a)=0 split 36+40 we assume rank two on the projected 40-side, λ=0, and profile (12,12,12,4). Write P=L, A, B, C for the cells at 00,01,10,11 in X, expressed by their E coordinates. We prove D_A≥1 and symmetrically D_B≥1. This rules out all the zero entries of the mark test, not the whole profile.

## 1. Geometric saturation at zero planes

Let T=B∪C in its affine nine-space, translated to the linear nine-space E⊕F₂ using its two cell labels. Write F for its unnormalized Walsh transform, γ=(−1)^(F/4), J for the normalized inverse transform of γ. This is a quadratic sign: evaluations have even weight since T sums to zero, and half such a weight is its second binomial coefficient modulo two. Its exponent is independent of the last frequency bit, because the separate cell sums are zero and hence their Walsh sums are divisible by four. Thus J is supported in E, where it also equals the normalized eight-dimensional inverse. We use the same identification for P∪A.

By the anti-radical cut, |F|≤8 off zero. At each nonzero frequency F takes only 0,±4 or ±8, and hence

    F³=(40+24γ)F+24·512 δ₀,

including the principal correction 24³−64·24=24·512. Invert and evaluate at x in T. The triples with a repetition contribute 1+3·23=70, and each plane through x gives six all-distinct triples. Hence the plane degree d(x) satisfies

    1+d(x)=4 ∑_{y in T} J(x+y).                               (1)

Suppose D_A=0. The fourth-moment formula D_A=2+16J(0) gives J(0)=−1/8. By the quadratic Walsh formula the support H of J is a **linear** six-space (it contains zero), with values ±1/8. Since J sums to γ(0)=1, exactly 36 of those values are positive.

Both B and C span E affinely. Indeed, each is part of the same 24-section and for every nonzero t in E* both v_B(t)+v_C(t) and v_B(t)−v_C(t) are bounded by eight, so neither separate magnitude can reach twelve. Each cell therefore meets at least three H-cosets, as E/H has dimension two. For each x in an occupied H-coset, (1) says the row sum of 8J over that coset is 2, with diagonal −1. Each nonempty intersection has at least four points, so each cell consists of exactly three groups of four. Equality makes every off-diagonal entry in those groups positive.

Consequently the six groups supply 36 unordered pairs at positive positions of J. All directions are distinct: a repeated pair sum in T would give a plane, contrary to D_A=0. Hence **every positive position** of J is a pair sum in T. In particular none can lie in W, by the injectivity of the 40 points modulo W.

## 2. A forced positive position in W

Let J₀ be the corresponding inverse for P∪A. The 16-point cut contains k=1+p planes, with p the number in A (none of its directions lie in L). Thus k is 4,2 or 1 by the three lifts. Its fourth moment gives J₀(0)=k/16: in the identity F₀⁴=64F₀²−384(1−γ₀) off zero, the principal correction in the average is (16⁴−64·16²)/512=96, while the average itself equals 3·16²−32+24k. It follows that j=16J₀/k takes values 0,±1, with j(0)=1 and linear support.

Let ξ be the nontrivial character of W selecting the negative sheet, with ξ(u)=ξ(v)=−1, w=u+v. The exponents for the two cuts add to δ, the indicator of restriction ξ. The inverse of (−1)^δ is (δ₀+δ_u+δ_v−δ_w)/2, obtained by inverting 1−2δ. Pointwise multiplication of the signs therefore gives

    (16/k) J(x) = [j(x)+j(x+u)+j(x+v)−j(x+w)]/2.

At x=0 this requires j(u)+j(v)−j(w)=−4/k−1.

* For k=1 this is below −3.
* For k=4 it is −2, requiring exactly two nonzero values among j(u),j(v),j(w). This is impossible for linear support.
* For k=2 it is −3, requiring j(u)=j(v)=−1 and j(w)=1. But then J(u)=J(v)=+1/8, contradicting Section 1.

This excludes D_A=0 without enumerating marks. Interchanging the two companions proves the second assertion.
