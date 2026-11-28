# Coherent product sums in deterministic shallow-circuit localization

This is a supplement to [the one-sided product-input simulator](./FactorProductLocalizationSimulation.md), not a different circuit model. The guarded-coherence argument originated in internal research and was independently rederived and checked for this supplement.

**Theorem.** For an explicitly described unitary QAC circuit U on N qubits, let B be a specified product projection at the output. The input is now a normalized vector ψ=Σ_i c_i φ_i, given as a coherent list of r unit product vectors and coefficients, with a supplied upper bound L≥1 on Σ_i |c_i|. The product vectors are specified as vectors with their complex phases, not merely single-qubit density matrices. If r,L≤poly(N), the additive estimate of ⟨ψ|U†BU|ψ⟩ at precision 2^(−k), k=O(log N), has the same deterministic bit-time regimes as the filed product-input estimate:
```
fixed d:  poly(input bit length) exp(exp(O_d((log N)^(1−2^(−d)) (log log N)^(2^(−d)))));
growing d ≤ (1−ζ) log₂(log log N), fixed ζ>0:  exp(N^{o(1)}) times poly(input bit length).
```
Here d is entangling depth: disjoint generalized Toffoli layers, arbitrary one-qubit gates between layers, no prior measurements or resets. Standard binary encodings with polynomial-time approximation to the local entries and coefficients are allowed, in particular fixed algebraic entries. No sampling algorithm, unrestricted quantum-advice algorithm, or polynomial-time simulation is asserted.

## 1. Guarded polarization-free matrix elements

For each recursive circuit node take its output mismatch count D, K=U†DU, Q=K_0 and E=K_≥R. Let u,v be two unit product vectors. Equation (1) of the filed proof, applied separately to each endpoint, yields
```
p_w ||Ew||² ≤ L_j(R)²,      p_w=⟨w|Q|w⟩, w∈{u,v},
```
where j is the remaining entangling depth. The crucial gain is that an additive diagonal estimator already exists without assumptions on p_u,p_v.

At desired entrywise error 2^(−k), put η=2^(−k−2). Use the original real diagonal algorithm, with requested error η²/4=2^(−2k−6), to estimate p_u,p_v. Discard a pair if either estimate is strictly below η²/2. A discarded pair has some p_w≤3η²/4. Since Q is an orthogonal projection,
```
|⟨u|Q|v⟩| = |⟨Qu|Qv⟩| ≤ √(p_u p_v) ≤ η.
```
Return zero on this branch. Every retained pair satisfies p_u,p_v≥η²/4, including ties at the guard threshold, so ||Eu||·||Ev||≤4L_j(R)²/η².

Use the *same* polynomial f, parameter G, and cutoff R=aG⁴ as in the original proof, now with a=k+10. On the mismatch count 0 it is exact, on integer counts 1 through R−1 the difference from Q has norm at most e^(−2a), and on the tail its norm is at most C(f)≤exp(aG³/16). These spectral subspaces do not couple. The retained-pair bias is therefore bounded by
```
|⟨u|(f(K)−Q)|v⟩| ≤ e^(−2a) + 4 exp(aG³/16)exp(−2aG³)/η².
```
Each term is at most η: the second reduces to a(31/16)G³ ≥ log 4+3(k+2)log 2, which holds even for G≥2. Thus the bound is uniform on all retained pairs and does not require computing a conditional distribution or dividing by an observed small probability in the program.

Expand f(D) through the last layer exactly as in the original proof. Its expansion is algebraic, so the same weighted coefficient norm bound applies when replacing each child product-event probability by a complex matrix element with the same u,v. The child exponent is k′=aG³. The induced summation error is at most C(f)2^(−aG³)≤2^(−a)≤η, giving total error ≤3η<2^(−k). Base cases are the direct product of one-qubit matrix elements at depth zero, or direct rational simulation when R>N. The diagonal guards may also use the original exact fallback. An off-diagonal estimate is **not** clipped or projected onto the real axis.

## 2. Cost and input representation

For a call exponent k, it is enough to count the original diagonal subtrees requested at 2k+6 and the off-diagonal children at (k+10)G³. Diagonal subtrees call only the original algorithm, not the new one. Simultaneously counting the two types of nodes gives, for suitable absolute constants, a maximum exponent-plus-constant at recursion level t of O((k+10)(4G³)^t), even allowing for the two attached same-level diagonal roots at each off-diagonal node. Of these attached roots, each child is at level t+1. The per-level offspring bound is exp(O(aG²(log N)²)) for either type of root with its own parameter a. Thus the same cutoff and log-time bounds of the original proof hold with changed absolute constants in the base factor 2G³ and in the first precision term. In particular no direct exponential fallback is used asymptotically in either theorem regime.

Compute all r² entries at precision ε/(O(L²)) and form Σ_i,j conj(c_i)c_j ⟨φ_i|Q|φ_j⟩. The entrywise errors add to at most O(ε/L²)(Σ_i|c_i|)². Real-part extraction and clipping to [0,1] are safe only on the final probability. If the input has rational unit local vectors and rational coefficients, all recursion arithmetic applies directly. In the computable-entry case, independently replace each one-qubit endpoint by an exactly unit rational complex vector via a rational stereographic chart on the real unit 3-sphere. Unlike approximating a one-qubit density matrix, this preserves its specified phase up to the requested vector error. A bounded chart (choose between antipodal poles) gives polynomial bit cost. For local-vector error δ, the error in each normalized product vector is at most Nδ. If coefficient errors sum to δ_c, the norm change of the coherent vector is at most LNδ+δ_c by summing the telescoping product bounds. The approximate list need not have exactly unit coherent norm, but that norm stays at most 1+LNδ+δ_c, so the operator-norm error estimate for the quadratic form is still valid. Take δ and δ_c with total loss at most a sufficiently small multiple of ε; use 2L instead of L for the entry precision if needed. Replace local gates and tests by exactly rational ones as in the original proof and reserve a further constant fraction of ε for their telescoping errors. The top-level precision exponent remains O(log N), with no cost for computing original entries at the far higher internal exponents.

**Two consequences.** The explicit two-term GHZ input of any width is permitted regardless of its preparation depth. A two-wire GHZ+ input followed by control-first CNOT passes an X+ test on the first wire with certainty, whereas the incoherent mixture of the same two product branches passes with probability 1/2. The result is not a convex-mixture simulation. Also let A be a designated O(log N)-wire register; fix a product state on its complement. The compression of Q to A can be approximated in operator norm ε, by taking an orthonormal computational product family of size r=2^|A| and approximating its r² entries at ε/r. Symmetrizing the matrix does not increase its distance from the Hermitian compression; deterministic rational eigenvalue bisection using exact inertia then estimates its largest eigenvalue to comparable precision in polynomial overhead. This gives the maximum acceptance over arbitrary states on *those specified wires*. It is not an evaluator for arbitrary quantum advice on all N wires.

## 3. Related results and reproducibility

[Sun–Wang v1, Theorem 1.2](https://arxiv.org/html/2611.34803v1) gives an operator-norm low-degree approximation in a designated input register, with auxiliary operator coefficients and an approximation uniform over states on the auxiliary register. Their theorem does not supply a classical evaluator of those auxiliary matrix elements for general advice. This supplement instead estimates a fixed event of a classically listed coherent product sum; its additional representation hypothesis is substantive. The older [Dong–Ou–Yao construction](https://arxiv.org/abs/2510.00593) concerns operator approximation with degree governed by total width. See the original note for the underlying localization and layer-removal results. None of these scope comparisons make a priority claim.

Normal replay from the enclosing research directory:
```
python3 theoretical-cryptography/verify_factor_guarded_localization.py
```
The checker verifies finite rational matrix-element and guard inequalities, including coherently synthesizing a rational two-branch entangled input where replacing the sum by the mixture gives the wrong probability. The preceding analytic argument, not the finite replay, proves the general runtime and error bounds.
