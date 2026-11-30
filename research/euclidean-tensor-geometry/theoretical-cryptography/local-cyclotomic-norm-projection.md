# Local norm projection for the primitive cyclotomic smoothness promise

Research note. The result concerns a cyclotomic smoothness promise, with no implementation or claim of priority.

For an integer $k\ge 3$ and a prime $p$, let $C_k(p)$ be the largest divisor of $\Phi_k(p)$ coprime to $k$. A positive integer is $B$-smooth when all its prime factors are at most $B$.

**Theorem.** Let N have at least two distinct prime divisors, and let k ≥ 3 and B ≥ 2. Suppose some prime p | N has B-smooth C_k(p). There is a uniform Las Vegas splitting procedure with expected bit complexity polynomial in the **numerical** k, B, and log N. No factors of N or p-dependent extension data are provided. Trial division up to 2k supplies a proper divisor if p ≤ 2k or if any other prime q | N satisfies q ≤ 2k. In the remaining case a fresh trial succeeds with probability at least 1/(32k²). Thus at most 32k² trials are needed in expectation, and 32k² independent trials succeed with probability at least 1−e⁻¹. These are estimates for splitting, not a range-free theorem about an arbitrary N.

An alternative input promise for the proof is that a complete prime factorization of a positive multiple E of C_k(p) is supplied; then the numerical B in the cost estimate is replaced by the bit length of the factored E. This does not give a bound polynomial in log B for the smoothness formulation, nor does it take an arbitrary unfactored multiple as input.

## 1. Primitive part of the cyclotomic value

For r ∤ k with r | Φ_k(p), the factorization of X^k−1 modulo r is separable; thus p modulo r has order k. Conversely, order k implies r | Φ_k(p), so every such prime r is greater than k. The exceptional primes r | k dividing Φ_k(p) occur with valuation one and can consist only of the largest prime divisor of k. To see this, put k=r^a m with r ∤ m. The polynomial identity

$$
\Phi_{r^a m}(X)\,\Phi_m(X^{r^{a-1}})=\Phi_m(X^{r^a}).

$$

and the Frobenius map in characteristic r imply that the reduction of Φ_(r^a m) equals Φ_m^(r^(a−1)(r−1)). If r divides Φ_k(p), then r ≠ p and the order of p modulo r is m. Consequently m | r−1, so all the prime divisors in m are smaller than r. For odd r, compare r-adic valuations of p^(mr^a)−1 and p^(mr^(a−1))−1 using LTE. Their difference is one; the divisor factorization shows Φ_k(p) is the only newly introduced cyclotomic factor that can contain r, since a factor Φ_(dr^a) with d | m requires d to be the order m. For r=2, one has m=1 and a≥2, and p^(2^(a−1))+1 ≡ 2 (mod 8). In particular, if p > 2k, Φ_k(p) ≥ (p−1)^φ(k) > k by the complex-root product, so C_k(p)>1.

## 2. Random finite free algebras

Let R=Z/NZ and write k=∏_(ℓ|k) ℓ^a_ℓ using its prime factorization. For each prime ℓ | k, take a tower T_(ℓ,0)=R and T_(ℓ,j)=T_(ℓ,j−1)[X_j]/(f_(ℓ,j)) of monic extensions of degree ℓ, j=1,…,a_ℓ. In each new polynomial, all non-leading coefficients are uniform and independent in the current algebra, expressed in its free monomial basis over R. Take A to be the tensor product over R of the top algebras. Let A_ℓ be the same tensor with the last stage of the ℓ-tower deleted. Then A has rank k over R; A_ℓ embeds naturally in A, and A is free of rank ℓ over A_ℓ. The coefficient-choice events at any two distinct prime divisors p,q of N are independent: their raw basis coordinates are independent under reduction by the Chinese remainder theorem, and each event sees only its own coordinates.

Say a tower is good at r when all its steps reduce to irreducible polynomials over the preceding residue field. Conditional on earlier goodness and a field of size Q, the exact single-step probability for prime degree ℓ is (Q^ℓ−Q)/(ℓ Q^ℓ). The product for the event that every step is good is at least (1−Ω(k)/r)/k ≥ 1/(2k) when r>2k. Here Ω(k) counts prime factors with multiplicity, and each Q≥r. A collection of prime-power-degree fields for different ℓ has pairwise coprime degrees, so their tensor product over F_r is a field. If all the towers are good, A(r)=A⊗_R F_r ≅ F_(r^k) and A_ℓ(r) is its subfield F_(r^(k/ℓ)).

## 3. Exact image of the norm composition

For each ℓ use the multiplicative map on units

$$
P_\ell(v)=\frac{v^\ell}{\operatorname{Nm}_{A/A_\ell}(v)},

$$

where the relative norm is the determinant on the free module A over A_ℓ. Let P be the composition of all the P_ℓ in any fixed order, followed by k-th powering. No local Frobenius or choice of its lift enters the definition.

At a simultaneous good prime p, set M=p^k−1 and Q_ℓ=M/(p^(k/ℓ)−1). Each P_ℓ acts by the exponent ℓ−Q_ℓ. This exponent is divisible by p^(k/ℓ)−1, since Q_ℓ is the sum of ℓ powers of p^(k/ℓ). Moreover,

$$
\operatorname{lcm}_{\substack{\ell\mid k\\\ell\text{ prime}}}(p^{k/\ell}-1)=\frac{M}{\Phi_k(p)}.

$$
For clarity, the gcd of any subcollection is p^(k/∏ℓ)−1, with the product over that subcollection. Expand the lcm by gcd inclusion-exclusion at each prime valuation and expand each p^d−1 by its cyclotomic divisor factorization. For every proper divisor e|k, the sets in which Φ_e contributes are exactly the nonempty subsets of the nonempty collection {ℓ : e|k/ℓ}. Their alternating sum is one. The factor Φ_k never contributes.

The image of the unnormalized composition therefore has order dividing Φ_k(p). At any prime t | C_k(p), t does not divide p^(k/ℓ)−1 (its order is k), hence t | Q_ℓ. Since t>k≥ℓ, each ℓ−Q_ℓ is prime to t and the maps preserve the entire t-primary subgroup. The final power k preserves each such subgroup and kills every exceptional prime component from Section 1. Thus the image is exactly the cyclic subgroup of order C_k(p), including its full primary powers. Uniform field units have uniform image.

## 4. The two-prime probability

Assume p,q>2k and fix one prime t | C_k(p). The choice of p, q, and t is only for analysis. At p require all towers good, an event of probability ≥1/(2k). At q there are two cases.

* If q=t or the order of q modulo t is not k, take all q towers good. Section 3 gives a t-free image at q, and this event has probability ≥1/(2k).
* Otherwise the order is k. Fix a prime ℓ|k. Require all q stages except the top stage of the ℓ-tower good at q, and require that top polynomial to be reducible over its preceding field. The former probability is at least (1−Ω(k)/q)ℓ/k ≥ ℓ/(2k); the reducibility probability conditional on this is ≥1−1/ℓ ≥1/2. Then A_ℓ(q) is F_(q^(k/ℓ)), and after extending coefficients to that field the reducible top polynomial still has every irreducible factor of degree d<ℓ. Thus each simple residue field of A(q) has degree (k/ℓ)d over F_q, which is not divisible by k. Its unit group is t-free. If J is the nilradical of A(q), the kernel of A(q)^×→(A(q)/J)^× is the group 1+J of q-power cardinality. As q≠t, the entire A(q)^× is t-free. This remains valid for multiple roots.

These q events and p goodness are independent by the raw-coordinate CRT argument. Conditional on the algebras and these events, a fresh uniform u in A is a unit modulo p with probability 1−p^(−k). If it is then a nonunit at another prime, the determinant of multiplication by u yields a proper gcd with N. Otherwise it is a global unit, and the nontriviality test at p has probability 1−1/t^v at the t-primary part of C_k(p), where v≥1. More formally, the event “u is a unit at p and P(u mod p) has nontrivial t-part” is defined solely at p and has probability (1−p^(−k))(1−t^(−v)); on this event a global nonunit is already a success, and a global unit has projected local orders differing at t. This avoids any unjustified conditioning on all the other prime factors at once. The joint success probability is at least (1/(2k))(1/(4k))(1/2)(1/2)=1/(32k²).

## 5. Reading out different orders under the promise

For an exponent H, the gcd of N and the coordinates of P(u)^H−1 reveals whether this quantity vanishes at a prime divisor, without knowing the divisor. If E is an explicitly factored multiple of C_k(p), the gcd at E is not 1. A proper gcd finishes. If it is N, remove a known prime factor from the exponent whenever the full gcd stays N, testing for a proper gcd along the way. At a terminal exponent H, if the local t-adic orders satisfy v_t(o_p)>v_t(o_q), then H is a multiple of both local orders and H/t remains a multiple of o_q. Its gcd is not 1; it cannot be N at a terminal H, hence is proper. The reduction need not assume N squarefree: reduction modulo a prime certifies divisibility of the gcd, and exact equality modulo N only governs whether exponent removal is made. At most log_2 E exponent removals are made.

For the smoothness promise, the multiple can be taken to be

$$
E=\prod_{\substack{s\le B\\s\text{ prime}}}s^{\lfloor\log_s(N^k)\rfloor},

$$

since $C_k(p)\le\Phi_k(p)\le p^k-1<N^k$. This integer and its factor data have size polynomial in numerical B,k,log N, not necessarily in log B. Free-algebra operations involve at most k basis elements. In a degree-ℓ monic layer, ordinary coordinate multiplication/reduction uses polynomially many lower-layer operations; a product bound across the tower remains polynomial in k since the layer degrees multiply to k. Norms are determinants over commutative rings and admit division-free polynomial-time evaluation. Unit inverses follow from the adjugate of the multiplication matrix and a scalar inverse over R. Thus each trial and its exponent tests have polynomial bit complexity. If N is known composite but has just one distinct prime factor, an exact perfect-power test handles that separately; there is no need to assume the factorization in the stated two-distinct-prime case.

For fixed explicit polynomial bounds K(log N), B(log N), uniform round-robin trials over all 3≤k≤K cover the corresponding disjunctive promise from N alone. There is no claim that arbitrary N satisfy it, or even a density estimate for the promise family.

## Comparison to checked prior art

* Eric Bach and Jeffrey Shallit, [Factoring with Cyclotomic Polynomials](https://doi.org/10.1090/S0025-5718-1989-0947467-1), Math. Comp. 52 (1989), 201–219. Theorems 4 and 5 use ERH for arbitrary k, respectively with an arbitrary multiple of Φ_k(p) and with a numerical smoothness bound. Section 9 tracks its own earlier local norm/trace method to degrees with at most two distinct prime factors, referencing their report 84-008. The characterization of that report here is based on the authors' published Section 9, not inspection of a full copy of the report. The argument above avoids their global auxiliary-field step and its ERH bound, at the cost of using explicitly factored E in the multiple formulation. In the smoothness formulation the factored E is constructed from the numerical bound.
* Karl Rubin and Alice Silverberg, [Compression in Finite Fields and Torus-Based Cryptography](https://www.math.uci.edu/~asilverb/bibliography/tbc.pdf), SIAM J. Comput. 37 (2008), Proposition 5.8. The identification of the finite-field cyclotomic subgroup with the intersection of norm kernels for general degree is already in this result. It is not a novelty claim of this note.
* Bartosz Żrałek, [A deterministic version of Pollard’s p−1 algorithm](https://arxiv.org/abs/0707.4102), Theorem 5.5, gives unconditional deterministic splitting for a fixed cyclic field with a prescribed polynomial that remains irreducible at the smoothness witness prime. Its constants depend on the fixed field. The theorem here is randomized, does not impose an inertness condition on an externally fixed field, and has a degree-uniform polynomial bound. For older fixed-degree local cases, this largely changes auxiliary structure, rather than introducing a new smoothness principle.

The comparison isolates the claimed mathematical scope: prescribed cyclotomic smoothness, a local degree-uniform construction, and a joint separation bound for all numerical k, including indexes with three or more distinct prime factors. There is no genuine enlargement of the B-smooth witness class from dropping the nonprimitive factor in the nontrivial p>2k branch: the primitive part is nontrivial and every prime in it exceeds k, so its B-smoothness forces B>k, automatically covering every excluded prime divisor of k. Thus the improvement over the original degree-uniform smoothness theorem is structural and removes the ERH assumption, rather than materially loosening smoothness. No exhaustive priority search has been completed.

Independent arithmetic checks (not a proof): exact integer lcm and exact image size by the exponent gcd were checked for 1,380 small (p,k) pairs with p in {2,3,5,7,11,17,43,67,137,281} and 3≤k≤140, including 180 pairs with at least three distinct prime divisors of k. The primitive part was nontrivial in all 264 tested pairs satisfying p>2k. The analytic proofs above do not depend on those checks.
