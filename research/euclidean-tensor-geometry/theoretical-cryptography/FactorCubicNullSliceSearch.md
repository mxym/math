# Finding low-codimension cubic slices deterministically

The previous [affine-kernel slicing theorem](./FactorAffineKernelSlicing.md) simulates a particular two-diagonal-cubic-layer quantum observable given a small linear slicing certificate. The certificate need not be supplied: **a promised logarithmic-codimension slice can be found deterministically in polynomial time, up to a constant factor in codimension.** The relevant promise is on the cubic part on the observable's Heisenberg entry support, not on either whole circuit layer in isolation.

## 1. The search theorem

Fix a prime p. Input is an explicitly represented, symmetric or alternating trilinear form T on V=F_p^d. Alternating means T vanishes whenever two arguments coincide, including in characteristic two. Let
```
k_* = min { codim U : U ≤ V and T(U,U,U)=0 } .
```
Given an integer k≥1, there is a deterministic algorithm in time p^(6k) poly(d,k) that outputs one of the following:

* A basis of a subspace U with T(U,U,U)=0 and codim U≤15k+5.
* A correct conclusion that k_*>k.

In particular, success is guaranteed if k_*≤k. The alternatives need not be mutually exclusive: the algorithm is not exact decision at threshold k. Checking T=0 handles k=0, and running successive thresholds gives a deterministic constant-factor approximation in time p^(6 k_*) poly(d,k_*), with codimension at most 20 k_* when k_*>0. All operations are ordinary finite-field and rational-integer operations with polynomial bit overhead at fixed p.

In fact the proof needs only the analytic-density promise
```
μ = Pr_(u,v uniform in V)[ T(u,v,·)=0 ] ≥ p^(−3k).
```
Failure correctly excludes this promise as well. This is the standard zero-fiber description of trilinear analytic rank. The elementary conversion from a codimension-k null space to this density bound is included below.

## 2. Shrinking a family of bounded-rank contractions

Write M(a) for the bilinear form (b,c) ↦ T(a,b,c). Consider any current subspace E, with all three arguments now restricted to E. Suppose every contraction on E has rank at most R. If T|_(E³) is not zero, choose any basis vector a of E whose contraction has positive rank r (some such vector exists by linearity). Replace E by the radical K of M(a) on E, paying codimension r.

For every b∈E let s be the rank of the restriction of M(b) to K×K. Choose a complement to its radical inside K, of dimension s; its principal block is nondegenerate. With this s-block ordered first, M(b) and M(a+b) have identical s-block and identical adjacent rows/columns, since M(a) vanishes whenever one argument belongs to K. Use the same elimination to clear their entries adjacent to that block. In ordinary block notation, replacing the complementary block D by D−CA⁻¹B for an invertible principal A preserves rank as s+rank of the complement. The two complementary blocks differ by the rank-r matrix of M(a) on the complementary coordinates. Thus
```
rank M(b) + rank M(a+b) ≥ 2s + r,
```
by subadditivity of rank. This holds also when s=0, directly by subadditivity. There are no characteristic restrictions here: a symmetric or alternating form has the same left and right radical, and restriction to any complement to its radical is nondegenerate.

Consequently after replacing E by K, all of its contractions have rank at most R−r/2. Sum this inequality along the greedy procedure, using nonnegativity of the remaining rank bound. The total codimension lost is at most 2R. The algorithm does **not** have to find or even compute the maximum contraction rank. It only computes basis contractions and their radicals until the restricted tensor is zero, which takes at most d genuine decreases. This is the symmetric/alternating single-space version of a bounded-rank submatrix argument.

## 3. Finding a bounded-rank starting space without knowing the promise witness

Let μ₀=p^(−3k), t=3k+1, ε=μ₀/16. If k_*≤k, take a null space of codimension ≤k. For u in that space, M(u) has a zero block on it times itself; only at most k outside rows and k outside columns remain. Therefore rank M(u)≤2k, and averaging the conditional probability that T(u,v,·)=0 over u in that codimension-≤k space proves μ≥μ₀.

Use an explicit ε-small-bias multiset D in V: each nontrivial additive character has average of absolute value at most ε. For completeness, take a field extension F_P/F_p, with P the smallest p-power at least 16 max(d,1) p^(3k), and enumerate all x,y∈F_P. Put the following vector into D, retaining all multiplicities:
```
v(x,y)_j = Tr_(F_P/F_p)(x y^j),   0≤j<d.
```
For any nonzero character parameter a, the average over x is zero unless Σ_j a_j y^j=0. Indeed the trace is a nonzero F_p-linear map: its defining polynomial has degree less than P and is not zero. A nonzero degree-≤d−1 polynomial has at most d−1 roots, so the bias is at most (d−1)/P. The extension can be found by enumerating monic degree-log_p(P) candidates and testing divisibility by monic polynomials of degree up to half that degree. This cost, as well as generating the multiset, fits P² poly(d,k). All coordinates are generated by explicit polynomial arithmetic, not oracle queries. For each affine subspace K of V (allowing a translate), normalized Fourier expansion of its indicator has total coefficient absolute sum one, so |Pr_D[K]−Pr_V[K]|≤ε.

For v∈V let K_v=ker M(v), s_v=p^(−rank M(v)), and b_v be the uniform fraction of u in K_v with rank M(u)>t, using the original ambient matrices throughout. Symmetric or alternating T gives u∈K_v iff v∈K_u. Thus
```
E_D s_v ≥ μ−ε ≥ 15μ₀/16,
E_D(s_v b_v)
  = E_(u uniform in V) 1_[rank M(u)>t] Pr_(v∼D)[v∈K_u]
  ≤ p^(−(t+1)) + ε ≤ 5μ₀/16 .
```
For the first line, interchange u,v and apply the affine-subspace guarantee to each K_u. In the second line use the same guarantee and the uniform mass p^(−rank M(u)) of K_u. Samples with rank M(v)>t contribute at most p^(−t−1)≤μ₀/4 to E_D s_v, so the samples of rank at most t carry weight at least 11μ₀/16. Their s_v-weighted mean of b_v is at most 5/11, strictly below one half.

There is accordingly a v on the explicit list of rank ≤t for which more than half of K_v have ambient contraction rank ≤t. For any a∈K_v, this majority set and its translate by a intersect: a is a difference of two such elements. Linearity and subadditivity imply rank M(a)≤2t. The contractions after restricting T to K_v³ also have rank ≤2t. Section 2 therefore finds a null space of further codimension at most 4t inside K_v, giving total codimension ≤5t=15k+5.

The algorithm tries each v on the list of rank ≤t and applies the greedy procedure to K_v. It accepts only an actual null-space basis at overall codimension ≤5t. No computation of b_v or μ is required. If all trials fail, the density promise is false, proving k_*>k. One can immediately accept the zero-dimensional space when d≤5t. Enumerating up to P² candidates and doing polynomial linear algebra for each gives the stated time.

## 4. The two-layer consequence and its scope

For an F_p-valued degree-≤3 polynomial function f, use the unique reduced polynomial (each variable exponent <p). Its third additive difference at zero
```
T_f(a,b,c) = Δ_a Δ_b Δ_c f(0),    Δ_a f(x)=f(x+a)−f(x),
```
is a symmetric trilinear form. Expand an original monomial in the three increments: the only surviving cubic terms contain exactly one factor from each increment, and all lower terms vanish. This also proves that the basepoint of the triple difference has no effect. In characteristic two the form is alternating since Δ_a²=0. In characteristic three there is no need to divide the whole tensor by 6: each retained monomial has exponent vector α with α_i<p, so the corresponding mixed third difference in coordinate directions recovers its degree-three coefficient multiplied by ∏_i α_i!, which is nonzero. This argument works over every fixed prime. It shows that f has degree at most two iff T_f=0. The same applies on every affine translate of U: its reduced restriction has degree at most two iff T_f(U,U,U)=0.

Given the two-layer circuit and a specified Weyl observable, compute the affine entry support A and express the remaining phase F=f₁(x)−f₁(y) in affine coordinates using the prior slicing proof. (The overall sign is immaterial to finding a null space.) Construct T_F in polynomial time from that cubic. The theorem now finds a basis of the desired common kernel, and an annihilator basis gives the affine tests, without externally supplied advice. Thus for any fixed C, if there exists a slice of codimension ≤C log(n+2), simulation with inverse-polynomial additive error is deterministic polynomial bit time on the previous fixed algebraic block alphabets. The parameter is for the **specified** observable. For multiple observables one needs a separate promise for each or a joint certificate; this note does not supply one. Constants in the polynomial depend on p, C and the alphabet. This is an explicit deterministic restricted-circuit statement, and neither an all-two-layer simulation nor an equality or separation of P and BQP. A previously exhibited family has linear required codimension, on which this parameter does not imply efficient evaluation.

## Prior work and reproducibility

[Lampert, *Slice rank and analytic rank for trilinear forms*, Theorem 1.2 and Lemmas 2.2–2.3](https://arxiv.org/html/2404.19704v1) proves an existential linear relation for general trilinear tensors, via conditional-rank bounds and the Haramaty–Shpilka bounded-rank block argument. The present claim is an explicit deterministic fixed-parameter search for a single common null space for symmetric or alternating forms. It combines small-bias incidence weights with a greedy rank telescoping that needs no search over a whole matrix space. The existence of low slice rank from low analytic rank is not new. The exact binary cubic independent-space threshold, studied in [*Verifiable quantum advantage based on polynomials with planted structures*, §4](https://arxiv.org/html/2609.39918v1), is a different problem; its worst-case NP-hardness does not contradict approximation by codimension here. That paper's §§5.1.1–5.1.2 also find the actual planted binary space with high probability under their random planting model at dimension above half the ambient dimension. The present guarantee has no planting-distribution hypothesis and no randomness, but on an arbitrary input it finds only an approximately optimal codimension and need not recover a specified space.

Run `python3 verify_factor_cubic_null_slice_search.py` in normal mode. The finite replay checks the rank-drop mechanism, the weighted candidate argument, the trace-bias construction and the conversion from the cubic polynomial to all its parallel slices. The uniform theorem is the proof above, not a finite-exhaustion claim.
