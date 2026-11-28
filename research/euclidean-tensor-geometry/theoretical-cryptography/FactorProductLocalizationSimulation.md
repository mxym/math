# Deterministic subexponential simulation from one-sided product-projection localization

Given an explicitly described unitary QAC circuit on N qubits, an initialized pure product state, and a product projection B at the output, its acceptance probability admits a deterministic additive approximation in exp(N^{o(1)}) bit time at any fixed entangling depth and inverse-polynomial precision. More explicitly, for entangling depth d≥1 and target error 2^(−k), k=O(log N), a bound is
```
poly(input bit length) · exp(exp(O_d((log N)^(1−2^(−d)) (log log N)^(2^(−d)))).
```
The conclusion even holds, in the exp(N^{o(1)}) form, uniformly for d≤(1−ζ)log₂(log log N) with any fixed ζ>0. Here QAC uses arbitrary one-qubit gates and disjoint layers of unbounded-arity Toffoli gates, with no measurements, resets, or feed-forward before the output. The input is a classical description, not a black box. The claimed precision is additive and only for specified product events. This is not a polynomial-time simulation, a general output sampler, or a resolution of P versus BQP.

This is an algorithmic application of [quantitative product-projection localization](./FactorQuantitativeProductLocalization.md), based on [OpenAI's original localization method](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026) and [Gao–Ji–Liu's direct layer removal](https://eccc.weizmann.ac.il/report/2026/258/). Neither parity lower bound by itself gives a procedure for estimating an individual acceptance probability. [Joshi–Tal–Vasconcelos–Wright, §2.3.3](https://arxiv.org/html/2512.14643v4) simulate exact activation predicates of cleaned-up depth-three circuits in AC⁰; our result is for arbitrary circuits at every fixed depth and approximates a probability, at a different time cost. The earlier operator-norm approximation of [Anshu–Dong–Ou–Yao](https://arxiv.org/abs/2410.06499) has a different polynomial-degree/ancillary tradeoff. We do not infer stronger complexity limits for general shallow sampling or nonuniform languages.

## 1. A near-zero acceptance case needs a one-sided filter

A generalized Toffoli is a reflection I−2P about a product projection on its support, using the minus state on the target. Keep separate intervening local gates. Express the output projection as B=D_0 for an output mismatch count D. On input ψ=⊗_i ψ_i put
```
P=|ψ⟩⟨ψ|,    K=U†DU,    Q=K_0=U†BU,    p=⟨ψ|Q|ψ⟩.
```
Write μ for the distribution of K in ψ, so μ(0)=p. The product-localization theorem, applied to the inverse circuit, bounds
```
||K_≥R P Q|| = ||D_≥R U P U† D_0|| ≤ L_d(R).
```
Here P is rank one. Thus K_≥R P Q is the outer product of K_≥R ψ and Qψ, and, exactly,
```
p · μ([R,∞)) = ||K_≥R P Q||² ≤ L_d(R)².                     (1)
```
Equation (1) gives no useful tail bound when p is very small. In particular, merely replacing Q by an arbitrary two-sided polynomial zero filter can produce a large false positive.

Choose a real polynomial f with f(0)=1, 0≤f(j)≤δ at integers 1≤j<R, and f(j)≤0 at integers j≥R. Let C(f) be any valid bound on its operator norm on the mismatch spectrum, and set p*=⟨ψ|f(K)|ψ⟩. For all p, p*≤p+δ. If p≥u>0, (1) also gives
```
p* ≥ p − C(f)L_d(R)²/u.
```
Suppose p* is computed with additive error ≤δ and clip the computed number to [0,1]. If p<u, this estimate has error at most max(u,2δ), even if p* is far below zero. If p≥u and C(f)L_d(R)²/u≤δ, it has error at most 2δ. The asymmetry at the uncontrolled high counts is the key to an unconditional estimate. This argument requires the input to be pure product: it does not use, or claim, the same estimator for entangled ancillary inputs allowed in the localization theorem.

## 2. Explicit one-sided zero filter and recursion

Use the weighted coefficient norm
```
C(f)=∑_j |[x^j]f(x)|(90N)^j.
```
It bounds ||f(K)||. It also bounds the absolute coefficient cost of the concrete one-layer removal algorithm below. Let K₂=ceil(log₂ N)≥2, `ell₂=max(1,ceil(log₂ K₂))` and r=2^d. Compute exactly the integer
```
ell = 2048 ceil( (K₂^(r−1) ell₂)^(1/r) ),       G=2^ell.
```
Use the same G throughout the recursive tree. This only involves integer roots and powers. If the initial d is zero evaluate directly. For d≥1 set X=log N and γ=log G/X. Taking Γ=90 in the localization theorem is safe: it is larger than the needed Toffoli layer cost 36. With H as in that theorem, H≤13 log K₂: indeed X≤K₂, log 90<5, and 128(X+1)(4+X+log90)<2¹¹K₂² for K₂≥2. Conversely
```
(γ/256)^r X ≥ 8^r(ell₂/K₂)X ≥ (8^r/2) log K₂ > H.
```
Thus at all descendant depths j≤d and 0≤s<t≤1 with t−s=γ we may use localization. The comparison for smaller depths applies whenever a nontrivial cutoff is used, since then γ<1. The algorithm can fall back to direct evaluation if the integer cutoffs exceed N; this never occurs in the claimed asymptotic regimes.

At a node with requested error 2^(−k), k≥1, put a=k+4 and R=aG⁴. Assume R≤N. Then t=log R/X, s=log(R/G)/X are admissible at gap γ; in particular for the remaining depth j,
```
L_j(R) ≤ exp(−R/G)=exp(−aG³).                               (2)
```
Set
```
F(x)=∏_(i=1)^a (1−x/i),     y(x)=(R+a−2x)/(R−a),
m=2(aG²+1)·bit_length(R),
h(x)=F(x) T_m(y(x))/T_m(y(0)),
f(x)=(1−x/R)h(x)² .
```
The m choice is at least 2√(aR) log R, as √(aR)=aG² and bit_length(R)>log R for R≥2. The same elementary Chebyshev estimate as in the localization proof gives |h(j)|≤2R^(−3a)≤e^(−a) for integers 1≤j≤R. Therefore f(0)=1, 0≤f(j)≤e^(−2a) at 1≤j<R, and f(j)≤0 at all real j≥R. The denominator is strictly positive and rational. By submultiplicativity and the Chebyshev recurrence,
```
deg f ≤ 11 aG²(K₂+1),             log C(f) ≤ 110 aG²(K₂+1)² ≤ aG³/16.   (3)
```
Indeed a+m≤5aG²(K₂+1), C(F)≤(1+90N)^a, C(y)≤3+4·90N since R≥2a, and C(T_m(y))≤(2C(y)+1)^m. Drop the denominator T_m(y(0))≥1 for an upper bound; the extra linear factor costs at most 1+90N/R. Using log(7+8·90N)<K₂+9 yields the first cost inequality. The last follows from G≥1760(K₂+1)², which is immediate from ell≥2048√K₂ for K₂≥2.

To compute p*, expand f(D) into its ordered monomials in the one-wire mismatch projections. Within a monomial, repeated projections collapse, and a degree-j monomial gives a product projection supported on at most j sites. For each resulting test, remove the last entangling layer via the explicit rule in the next section. The answer is a linear combination of product-projection probabilities at depth one smaller, with total absolute coefficient at most C(f). Evaluate each recursively with dyadic exponent k′=aG³, sum exactly, take its real part, and clip to [0,1]. The depth-zero case is the exact product of local traces. If R>N, directly simulate this subcircuit in the computational basis at that node, so no unsupported use of localization arises.

The maximal accumulated child error in the linear sum is C(f)2^(−aG³)≤2^(−a), by (3). At p≥u=2^(−a), the negative tail term estimated from (1) and (2) is bounded by
```
C(f)L_j(R)²/u ≤ exp(aG³/16−2aG³+a log 2) ≤ 2^(−a).
```
The positive low-cost term is ≤e^(−2a)≤2^(−a). Section 1 proves, inductively, error at most 2·2^(−a)<2^(−k) for every p in [0,1]. The algorithm does not need to know which p case holds. No invocation estimates a conditional probability by dividing by an unknown small p; the division in the analysis is guarded by the two-case inequality.

## 3. Explicit layer removal and bit complexity

Preceding the last layer, absorb the final local unitaries into the test projectors by conjugation. A term of degree j is supported on at most j wires, so meets at most j gates in that entangling layer. Gates that miss its support commute with the test and cancel. A hit reflection I−2P expanded on the two sides gives four tensor products with total coefficient magnitude 9. Outside the support of the test, the local factor in each product is I or that gate's local projection. On the support of the test it can be an arbitrary 2×2 contraction T, so convert it to a linear combination of I and the three projections P_X=(I+X_Pauli)/2, P_Y, P_Z:
```
T = a_0 I + v_X P_X + v_Y P_Y + v_Z P_Z;
v_L = Tr(σ_L T),            a_0=(Tr T−v_X−v_Y−v_Z)/2.
```
The absolute coefficient sum is at most 10, since |v_L|≤2 and |Tr T|≤2. This is a direct algebraic formula, with no spectral decomposition or divisions by small gaps. Hence the coefficient norm of the expansion is at most 90^j and the number of terms per ordered degree-j source monomial is at most 16^j. A product term may be supported on all N wires, but it is still just a list of N one-wire projections and goes to the recursive depth-(j_layer−1) call. There is no substitution of a global projector by a sum over 2^N basis states.

The estimates are literal bit bounds when the local one-qubit unitary and projection entries are rational complex numbers given in binary and the input is specified by rational one-qubit rank-one density matrices. All gate and test arithmetic in this case is rational. The Chebyshev coefficients, numerator and denominator at a particular node have bit lengths polynomial in a, m, log R, and the input bit length: multiply the a linear rational factors and use the integer Chebyshev recurrence with the rational affine argument. In the matrix expansion, local operators have constant size and local projectors are either input axes conjugated by prescribed local gates or projections from the fixed four-term basis. Their coefficient and matrix bit lengths grow polynomially with N, depth and original bit length. An exact rational sum of S rational products can be bounded by multiplying their denominators; the bit-length cost is at most the sum of the term lengths. Applied over the recursive arithmetic tree, this is polynomial in its total number of nodes and their local bit costs. Real-part extraction and clipping use exact rational comparisons.

The same asymptotic bound holds for the usual fixed algebraic local gate set, or for angles whose entries can be supplied to b bits in time polynomial in the input length and b. To see this without assuming numerically unitary approximations, first replace local gates and local pure states/projectors by exactly rational ones a total distance O(2^(−k)) away, reserving half the precision for this replacement. A one-qubit gate up to irrelevant global phase is a unit quaternion; approximate that point on the three-sphere by rational stereographic coordinates in the pole chart with denominator at least one. The inverse chart is rational, and has a uniformly bounded derivative on these bounded coordinates, so polynomially many bits in k+log(input length) suffice. Local pure state/projector Bloch vectors use the same argument on the two-sphere (I and zero unchanged). Use a fixed sufficiently conservative precision for the total number of prescribed factors. A telescoping bound on products of norm-one gates and tests then bounds the global acceptance change by a constant times the sum of local errors. The recursion is subsequently exact rational; local approximation is not assumed at its exponentially tighter internal precisions. This covers arbitrary standard polynomial-time specified gates, not noncomputable real input encodings.

## 4. Time bounds and scope

A node of precision parameter a has degree O(aG²(K₂+1)), so the number of children is at most `exp(O(aG²(K₂+1)²))`. Local algebraic work is polynomial in the parameter sizes and written number of terms. At successive recursive levels the a values grow by at most 2G³, since a_next=aG³+4. Thus every nonbase cutoff is at most
```
(k+4)(2G³)^(d−1)G⁴.
```
If this is ≤N, the logarithm of total node count and the resulting logarithm of bit time (apart from the polynomial in the original input length) are at most
```
O(d (k+4) (2G³)^d (K₂+1)²).
```
For fixed d and k=O(log N) we have log G=O_d((log N)^(1−1/r)(log log N)^(1/r)); the largest cutoff is N^{o(1)}, so no full simulation branch is used asymptotically. This yields the stated doubly exponential-in-fractional-log form. The estimates hold also if d≤(1−ζ)log₂(log log N): then r≤(log log N)^(1−ζ) and
```
(log G)/log N = O(exp(−Ω((log log N)^ζ))).
```
Multiplying by d still gives o(1), so all cutoffs and the logarithm of time remain N^{o(1)}. For a classical circuit description uniform in ordinary input length n and polynomial width N≤poly(n), this gives a uniform deterministic 2^{n^{o(1)}} bound for computing its bounded-error decision bit from the product input. It does not imply a P algorithm or a simulator for arbitrary polynomial-depth BQP.

Normal replay from the enclosing research directory:
```
python3 theoretical-cryptography/verify_factor_product_loc_simulation.py
```
The finite checks use exact Gaussian rationals for the one-sided filter and depth-removal identities, independent count-distribution evaluation, and integer root/parameter inequalities. They are not the source of the localization estimate or the asymptotic time bound.
