# Quantitative product-projection localization with growing depth and bounded multitarget gates

The result below makes the constants in the product-projection localization method explicit and extends the available gates. It builds on [OpenAI's original localization proof of the QAC parity lower bound](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026) and the direct layer-removal and leakage recurrence of [Gao–Ji–Liu, ECCC TR26-258](https://eccc.weizmann.ac.il/report/2026/258/). The new conclusions are quantitative growing-depth and width ranges, and a distinct gate-model extension, not the already known exclusion of PARITY from ordinary constant-depth polynomial-width QAC.

Write n for input bits stored on distinct sites, N≥n for the total number of sites, and d for the number of disjoint entangling-gate layers interleaved with free local unitaries. With the usual output convention (one site measured, no classical postprocessing), the theorem gives:

* For ordinary QAC gates and polynomial width N≤nᶜ with fixed c, parity correlation is at most exp(−√n) below depth log₂ log log n−O_c(1). In particular, the required depth grows at least as Ω(log log log n).
* At any fixed depth d≥1, put r=2^d. For ordinary QAC gates the same estimate holds when log N≤a_d (log n)^{r/(r−1)} / (log log n)^{1/(r−1)}, for some a_d>0. This is a quantitative **width** bound, not a gate-count bound with unbounded uncharged width. Stronger depth-specific results are known at small depths; see [Rosenthal](https://arxiv.org/abs/2008.07470) and [Joshi–Tal–Vasconcelos–Wright](https://arxiv.org/abs/2512.14643). We do not claim the Håstad-type exp(n^δ) size bound.
* At fixed c,d, even allowing (as one gate) controlled local unitaries with a multiwire AND control and up to n^κ distinct targets does not enable constant-advantage parity, for an explicit κ=κ(c,d)>0. This includes controlled bit fanout of subpolynomial target count, and also fanout of a sufficiently small positive polynomial target count. Unrestricted primitive fanout is not covered.
* Each local dimension may be an arbitrary finite value, and even an arbitrary input-independent entangled ancillary state across the uncounted sites is allowed. The input still occupies n distinct tensor factors, and the acceptance event is a product projection. The proof does not provide a P/BQP separation.

## 1. Gate model and localization statement

A product projection is a tensor product of arbitrary local orthogonal projections (identities allowed). Let τ≥1 and w≥0. Each entangling gate G has a decomposition on its support
```
G = ∑_α c_α ⊗_i A_(α,i),             ∑_α |c_α|≤τ,      ||A_(α,i)||≤1.       (1)
```
It has an exception set of at most w sites: at each other site the factors A_(α,i) are a mutually commuting family of orthogonal projections, with identity allowed. The exception set can depend on the gate but not on α. In particular the adjoint satisfies the same hypotheses. Decompositions in (1) are analytic assumptions, not an algorithmic input or sparsity bound on the number of terms. Finite decompositions suffice. Ordinary unbounded-arity Toffoli is a reflection about a product state after absorbing a basis change on the target; it has τ=3,w=0. More generally, if P is a product projection on controls and V is a tensor product of local target unitaries on at most w other sites, then the controlled operation
```
G = I − P⊗I + P⊗V
```
has τ=3. The same proof allows a control projection expressed as an ℓ₁-bounded linear combination of product projections that commute sitewise. All dimensions, gate alphabets and layouts may vary. Only disjointness within a gate layer is required.

Set Γ=τ²4^(1+w), X=log N, and
```
H = log(128 (X+1)(4+X+log Γ)).
```
For a mismatch count M=∑_i (I−P_i) on any chosen set of sites, let M_0 and M_≥a be its zero-count and at-least-a spectral projections. Take the supremum L_d(a) of
```
||M_≥a U† B U M_0||
```
over all depth-at-most-d circuits in the model, product projections B, and mismatch counts M. On uncounted sites M_0 acts as identity. For N≥3 and 0≤s<t≤1 the quantitative assertion is
```
((t−s)/256)^(2^d) · log N ≥ H
     ⇒     L_d(N^t) ≤ exp(−N^s).                            (2)
```
No fixed-depth or fixed-exponent asymptotic threshold is hidden in (2). The quantities are real, and the spectral counts are integers. For t>1 the tail is zero regardless of (2).

## 2. Direct layer removal, with dimension-free local cost

A Hermitian contraction admits a real decomposition into orthogonal projections with sum of absolute coefficients at most 2: express its positive and negative parts by their nested positive spectral level sets and use telescoping eigenvalue differences. The projections need not be mutually orthogonal to one another. A general contraction is the sum of its Hermitian real and imaginary parts times 1 and i, each a contraction, hence has a projection decomposition of absolute cost at most 4. The bound is independent of dimension.

Let A be a product projection supported on at most k sites. In the last entangling layer, gates whose supports miss A cancel across the conjugation of A, since all gate supports in the layer are disjoint. At most k gates hit A. Expanding these gates on both sides using (1) has absolute coefficient cost at most τ^(2k). Every resulting term is a product of local contractions; outside the union of the support of A and the exception sites of the hit gates, the factors come from the same commuting projection family of a single gate, so their product is a projection. The union has size at most (w+1)k. Decomposing arbitrary contraction factors at these sites costs at most 4^((w+1)k). The intervening product of local unitaries simply changes the axes of A and preserves its support. Hence U†AU is a linear combination of depth-(d−1) conjugates of product projections of total absolute coefficient at most Γ^k. This is the only step using the special gates.

Let D be any mismatch count. If f(x)=∑_j c_j x^j, define the weighted norm
```
C(f)=∑_j |c_j|(NΓ)^j.
```
A power D^j expands into at most N^j product projections on at most j sites (repeated factors collapse), so the layer-removal bound yields
```
||M_≥a U†f(D)UM_0|| ≤ C(f) L_(d−1)(a),        ||f(D)||≤C(f).                (3)
```
Both inequalities hold without limiting how many sites the resulting product projections can occupy.

## 3. Two leakage facts

At depth zero, U†BU is itself a product projection. Consider one counted site whose zero projection is P and whose local test is Q, both of arbitrary rank. Put V=PQP, acting on the range of P. Then
```
[P Q 2^(I−P) Q P] restricted to range(P) = 2V−V² ≤ I.
```
Indeed 2^(I−P)=2I−P and 0≤V≤I. Tensored over sites (and using the contractions on uncounted sites), this gives
```
L_0(a)² ≤ 2^(−a).                                           (4)
```
This argument is valid even when the input vector in the range of M_0 is entangled across arbitrary uncounted factors.

For d≥1, if f(0)=1 and |f(j)|≤ε for every integer 1≤j<R, the leakage recurrence is
```
L_d(a)² ≤ ε + C(f)[L_(d−1)(a)+L_d(R)].                        (5)
```
For completeness, choose D with B=D_0, write K=U†DU and Q=K_0. Square the operator norm of M_≥a Q M_0 and replace the left Q in M_≥a Q M_0 Q M_≥a by f(K). The first term has norm at most C(f)L_(d−1)(a) by (3). In the difference, eigenvalue zero contributes nothing, the positive integers below R contribute at most ε, and all larger counts give at most C(f)||K_≥R M_0 Q||. Unitary conjugation identifies the last norm with ||D_≥R U M_0 U† D_0||, bounded by L_d(R) because the circuit model is inverse-closed. No factors are interchanged.

## 4. Explicit scale induction

The zero filter is the one in [Gao–Ji–Liu, Lemma 5](https://eccc.weizmann.ac.il/report/2026/258/download/), but we need concrete inequalities for changing exponents. Suppose 0≤q<b≤2 and N^(b−q)≥4. Let `a₀=ceil(N^q)`, `R₀=ceil(N^b)`, so R₀≥2a₀. Set
```
F(x)=∏_(j=1)^a₀ (1−x/j),        y(x)=(R₀+a₀−2x)/(R₀−a₀),
m=ceil(2√(a₀R₀) log R₀),        f(x)=F(x) T_m(y(x)) / T_m(y(0)).
```
The integer zeros through a₀ are exact. On [a₀,R₀], |F|≤R₀^a₀ and the numerator Chebyshev factor has magnitude at most one. Because arcosh y(0)=2 artanh √(a₀/R₀), the denominator is at least exp(2m√(a₀/R₀))/2≥R₀^(4a₀)/2. Therefore |f(j)|≤exp(−N^q) for integers 1≤j<R₀, and f(0)=1.

The weighted norm C is submultiplicative. We have C(F)≤(1+NΓ)^a₀ and C(y)≤3+4NΓ. The Chebyshev recurrence gives C(T_m(y))≤(2C(y)+1)^m. Since a₀+m≤14X N^((q+b)/2) for X≥1 and b≤2, the bound
```
log C(f) ≤ K₀ N^((q+b)/2),
K₀=32 (X+1)(4+X+log Γ)                                     (6)
```
holds uniformly. In particular H=log(4 K₀).

Now prove (2) by induction on d. The depth-zero case follows from (4), since the condition implies N^(t−s)>2/log 2. For the inductive step fix g=t−s and η=g²/100. Use the finite sequence of adjacent exponent pairs
```
(s₀,t₀)=(s,t),        s_(i+1)=t_i,       t_(i+1)=2t_i−s_i−3η.
```
This is the finite-grid scheme of the OpenAI localization paper, with the constants now tracked. Its gaps are g_i=g−3iη. During the first ceil(2/g) steps each gap is larger than g/2, since the total removed is at most 0.09g, and these steps increase t beyond one. Stop at the first such index: its statement L_d(N^t_i)≤exp(−N^s_i) is automatic. All prior t_i≤1.

Starting from that endpoint, consider a backward step with current s_i,t_i. Put b=t_(i+1)≤2 and q=s_i+η. Then b−q=2g_i−4η≥η and (q+b)/2=t_i−η. Use the depth-(d−1) statement at t_i with exponent s′=t_i−η/2≥0: its gap g′=η/2=g²/200 satisfies
```
(g′/256)^(2^(d−1)) ≥ (g/256)^(2^d).
```
Thus the hypothesis (2) at the original pair ensures that depth-(d−1) bound at every step, with the same fixed H. Also η/2≥(g/256)^(2^d) for d≥1, so N^(η/2)≥exp(H)=4K₀. This gives R₀≥2a₀ and, by (6), log C(f)≤N^(t_i−η/2)/4.

Apply (5) with a=N^t_i and R=ceil(N^b). The coarser same-depth bound already proved at t_(i+1) gives L_d(R)≤exp(−N^t_i), by monotonicity. The previous-depth bound gives L_(d−1)(a)≤exp(−N^(t_i−η/2)). The right side of (5) is therefore bounded by
```
exp(−N^(s_i+η)) + 2 exp(−(3/4)N^(t_i−η/2)).
```
Since g_i>g/2, we have t_i−η/2−s_i≥η, and N^η≥(4K₀)². The displayed bound is ≤3 exp(−4N^s_i)≤exp(−2N^s_i). Taking square roots completes the backward step and hence the proof, including the case of growing d.

## 5. Fourier and width consequences

For binary inputs use the local Hadamard transform on the two-dimensional input span at each site. Let p(x) be the acceptance probability. Its Walsh coefficient at S is the average of matrix elements between the resulting product states indexed by y and y⊕1_S, with the same ancillary state. This is the trace identity H Z H=X, applied only to the input spans. Count mismatches on the input sites relative to the product state of y. The source has count zero and the receiving state has count |S|; ancillary sites are not counted. Consequently |p̂(S)|≤L_d(|S|). A stronger statement, also following directly, is
```
∑_(|S|≥a) |p̂(S)|² ≤ L_d(a)².                               (7)
```
Indeed Jensen bounds each squared average by the average squared matrix element; for fixed y the receivers over S are orthonormal and lie in the high-count space. The same reasoning works for arbitrary finite local input alphabets using cyclic characters and local Fourier transforms: the weight of a frequency vector is its number of nontrivial local characters. No number-of-symbols factor appears. For mixed ancillary states average the probabilities linearly and use convexity in the norm of the Fourier tail; no purification wires or product assumption on ancillary sites are needed.

For parity the average advantage over 1/2 has absolute value |p̂([n])|. Set t=log n/log N≤1 and s=t/2. Whenever
```
(log n/(512 log N))^(2^d) · log N ≥ H,                     (8)
```
we obtain |p̂([n])|≤exp(−√n), excluding any uniform fixed positive advantage. This is a statement about ordinary basis inputs and one specified acceptance projection, not about free global classical processing of many outcomes.

For ordinary QAC, Γ is an absolute constant, so H=O(log log N). If N≤nᶜ and d≤log₂ log log n−O_c(1), the left side of (8) is at least √(log n) by choosing the hidden additive constant sufficiently large. This proves the growing-depth statement. At fixed d≥1 with r=2^d, the left side equals (log n)^r/[512^r(log N)^(r−1)]. For `log N≤a_d (log n)^{r/(r−1)} / (log log n)^{1/(r−1)}`, a sufficiently small a_d makes it dominate H. The function on the left decreases with N and H increases, so checking the largest admitted N suffices. In the multitarget model, at fixed c,d and τ=3, `w≤n^κ` implies H≤κ log n+O_c(log log n). The left side of (8) is at least (512c)^(−2^d) log n. Thus one can take the explicit κ=(512c)^(−2^d)/2. The condition has room for arbitrary local dimensions and input-independent entangled ancillary states throughout.

Normal replay from the enclosing research directory:
```
python3 theoretical-cryptography/verify_factor_quantitative_product_localization.py
```
The finite verifier checks the exact projection algebra, tensor layer identity, Chebyshev filter, and rational exponent chain. The uniform inequalities above, not finite experiments, prove the theorem.
