# A confluent Gaussian reduction for cubic quantum path phases

The [paired-path Gowers criterion](./FactorPathGowersAcceptance.md) gives exact Clifford+T acceptance in time polynomial in the inverse U³ norm of a cubic phase on the equal-output paths. The raw norm may be exponentially small even for a redundant implementation of the identity. Here is a polynomial-time preprocessing that can eliminate that defect, together with the precise equivalence for which its residual norm is invariant. Full semantic equivalence of circuits is not claimed.

## 1. Objects and allowed reductions

A path object consists of a finite binary affine space A, a scalar λ, a phase P:A→Z/8 of additive degree at most three, and an optional affine label map L:A→F₂^q. The associated weight is W(a)=λ ζ^P(a), ζ=exp(2πi/8). Labels designate any outputs to be retained. The input to the algorithm is explicit: an affine coordinate basis, the weighted cubic coefficients of P, the label map, and the exact scalar in Z[ζ,1/2]. Zero objects are identified with each other for a given label codomain. Otherwise the scalar and phase are just an encoding of W; multiplying the scalar by a constant eighth root and translating the constant exponent the other way does not change the object.

Two nonzero objects are identified by affine isomorphism preserving W and L pointwise under transport. This regards different coordinates as the same object, not arbitrary expressions with equal final scalar sums. Write V for the direction space of A. The symmetric tensor
```
T(a,b,c)= Δ_a Δ_b Δ_c P / 4  (in F₂)
```
is independent of the basepoint, as shown in the paired-path note (repeated directions matter). Define the **eligible radical**
```
R = { r∈V : T(r,V,V)=0 and L_dir(r)=0 } .
```
For S a nonzero subspace of R the allowed reduction sums W over each S-fiber, on the affine quotient A/S. Discard all points of zero resulting weight; the surviving label is well defined since S⊆ker L_dir. Below we prove that the support is affine and the quotient again has an encoding of this kind. A coordinate change is allowed at any time, and a **Gaussian equivalence** is a finite zigzag of such reductions and their inverses, for a fixed label codomain.

The main claim is that the forward reduction is **terminating and confluent up to the stated affine transport**. Its unique reduced object is computed in polynomial bit time by always taking S=R, iterating after each support restriction, until the weight is identically zero or the eligible radical is zero. This works with or without external labels and permits an arbitrary affine subspace of free directions, not merely coordinate variables.

## 2. One reduction is affine-quadratic elimination

Choose affine origin and write A as coordinates (w,s) in a linear complement and S. Every coefficient involving an s-coordinate star in the third derivative tensor vanishes. For three distinct indices this says the corresponding cubic coefficient is zero; for two equal and one distinct it says the mixed quadratic coefficient is a multiple of 4; for three equal it says the s-linear coefficient is even. Thus in these coordinates, with s-independent constants included in P₀,
```
P(w,s) = P₀(w) + 2 q(s) + 4 B(w,s)  (mod 8),
```
where q:S→Z/4 is a Clifford quadratic with q(0)=0 and B is binary bilinear. Let β:S×S→F₂ be its symmetric polarization,
```
q(u+v)=q(u)+q(v)+2β(u,v)  (mod 4).
```
The ordinary linear term of q can be odd: the diagonal of β need not vanish. Taking u=v yields β(u,u)=q(u) mod 2.

Let N=ker β. On N, q takes even values and q/2 is a binary linear form. Pick any linear complement E to N in S, on which β is nondegenerate. There are no q-coupling terms between N and E. For the weight sum over N to be nonzero the following affine conditions are necessary and sufficient:
```
B(w,n)=q(n)/2  for each n in a basis of N.
```
If these hold the N-sum contributes exactly 2^(dim N). On E there is a unique a(w) linear in w such that β(a(w),e)=B(w,e) for all e∈E. Completing the square gives
```
Σ_(e∈E) i^(q(e)+2B(w,e)) = i^(−q(a(w))) G,
G = Σ_(e∈E) i^q(e).
```
The constant G is nonzero: the squared magnitude of the sum, after taking differences and then summing the character indexed by β, equals 2^(dim E). It may be evaluated by the exact Gaussian elimination of the paired-path note. The pushforward therefore has affine support and, there, phase P₀(w)−2q(a(w)) multiplied by λ 2^(dim N) G. A contradictory support condition gives a zero object. The correction is additive-quadratic, so the surviving cubic tensor is T descended to the quotient by S, then restricted to the direction space of the new affine support. This identification is independent of choices of complements and origins.

All parts use elimination over F₂ plus exact fixed-degree integer-ring arithmetic. The factors G and 2^(dim N) have coefficients bounded by the fiber size. Along any succession of reductions the sum of the removed fiber dimensions is at most the starting dimension, so scalar bit lengths grow by at most a polynomial. The tensor can be read from O(d³) exact differences, including repeated indices. Thus performing the maximal step and repeating takes polynomial total bit time on explicit input.

## 3. Confluence and minimal parameters

For the diamond, start at an object with eligible radical R and reduce using an arbitrary nonzero S⊆R. Let A₁ be the surviving affine support in A/S (if empty, the direct R-pushforward is also zero). There is a natural affine projection `A₁ → A/R`. Its direction kernel is
```
K = dir(A₁) ∩ (R/S).
```
By Section 2 the new cubic tensor is the descended restriction of T, so K lies in its radical. The label also annihilates K. If K is nonzero, perform the single allowed K-pushforward on A₁; if K is zero, the projection identifies A₁ affinely with its image without any sum. In either case the resulting object, on its nonzero support in A/R, is exactly the original object directly reduced by R. This follows fiber by fiber by regrouping finite sums. Fibers outside the image of A₁ are already zero; therefore deleting zero weights in the partial reduction does not change the regrouped sum.

Every two one-step successors thus reach the same direct-R successor, up to affine transport. All allowed steps strictly decrease dimension, or yield zero, so local confluence implies confluence. Equivalently, induct on dimension: at each fork the common successor and the two one-step objects have strictly smaller dimension, so all complete continuations agree. The maximal algorithm finds the common reduced object, and its isomorphism class is unchanged by any allowed reduction, expansion, or affine reparametrization. This is an invariance theorem for this defined equivalence only; no efficient affine isomorphism test is needed to perform the reduction.

Two numerical measures are monotone under forward reductions. Define the common null codimension and the analytic density by
```
κ(T) = min { codim U : T|_(U³)=0 },
μ(T) = E_(a,b,c) (−1)^T(a,b,c)
     = Pr_(a,b)[T(a,b,·)=0] .
```
Quotienting by a subspace of the radical preserves both: the uniform characters descend, and preimage and image of a common null space prove equality for codimension. Under restriction to a linear direction subspace, κ cannot increase by intersection. To see that μ cannot decrease, restrict one argument at a time: averaging in that argument gives the indicator that a linear functional vanishes on its allowed space, which only increases when that space is restricted. Each individual argument remains independently uniformly distributed on its current space for the next step. If the common reduced object is nonzero, it therefore has minimal dimension and κ and maximal μ (equivalently maximal U³ norm) among all its Gaussian-equivalent path objects. If the normal form is zero the value is already exactly computed. This statement says nothing about the best representation outside the specified equivalence.

## 4. Effect on exact circuit evaluation

Take the paired path space for a fixed Clifford+T input and affine acceptance event from the previous note, with no output labels retained. Reduce it before applying the cubic null-slice search. If the reduced object is nonzero with density μ_red, its remaining scalar sum can be computed in deterministic time μ_red^(−5) poly(L_in), with L_in the size of the original circuit and predicate. The original normalization and all Gaussian factors are tracked exactly. This is never weaker in this parameter than applying the prior bound to the raw phase, and the reduced parameter is invariant under the defined Gaussian equivalence. One can alternatively retain an affine output label map while doing the preprocessing, then restrict to each requested affine event before finishing the scalar reduction. This preserves the weight sum at each label exactly.

A concrete strict gain is the redundant identity H D H H D H from the prior note, with whole-register H layers and D the phase of a sum f of m disjoint CCZ monomials. For input and output both zero, one path in the first copy of the circuit has surviving phase
```
4 [ f(y) + y·z + z·w + f(w) ]  (mod 8)
```
on its three remaining output-of-H words (the fourth is pinned). The z-directions are wholly in the cubic radical. Summing them imposes y=w by character orthogonality. Then f(y)+f(w) cancels, and the remaining phase has zero cubic tensor. The same elimination works in the second copy in the paired probability. The raw density is exponentially small in m: its restriction to the first layer alone in one copy has density (11/32)^m, and density cannot decrease upon restriction, so the raw norm is at most (11/32)^(m/8). Its Gaussian normal form for this event is zero-dimensional with nonzero weight, and no exponential slice search is performed.

The parameter is still only sufficient. For P=4 Σ_j x_j y_j z_j as an isolated scalar path sum, its cubic radical is zero, its density is (11/32)^m, but its sum is easy by independent block factorization. Arbitrary nonlinear path-sum rewrites and arbitrary circuit equivalences have not been analyzed. In particular neither arbitrary Clifford+T acceptance in P nor P=BQP follows.

## Prior art and reproducibility

[Amy, arXiv:1805.06908](https://arxiv.org/abs/1805.06908) and [*Linear and Non-linear Relational Analyses for Quantum Program Optimization*, Fig. 12](https://arxiv.org/html/2410.23493v1) use local path-variable elimination identities. [Vilmart, *Rewriting and Completeness of Sum-Over-Paths in Dyadic Fragments of Quantum Computing*](https://lmcs.episciences.org/13200) develops a broad terminating but nonconfluent rewrite system. [*Unifying and Extending Strong Simulation*, §7](https://arxiv.org/html/2610.00547v1#S7) gives exact closure of affine-quadratic factors under marginalization. Neither ordinary quadratic elimination nor general path rewriting is claimed as new. The statement here concerns the narrower reduction by the **linear radical of the cubic derivative on the current support**, including newly acquired radicals, and proves order independence and simultaneous extremality of its remaining measures in that explicitly narrower equivalence.

Run `python3 verify_factor_cubic_gaussian_reduction.py` in normal mode for exact finite checks of the weighted Gauss pushforward, support restriction, affine quotient diamonds, and the strict parameter example.
