# Deterministic simulation under branch-selective Pauli damping

A noisy gate need not contract its whole traceless subspace to make a sparse observable efficiently simulable. The condition here is contraction only on orthogonally separated blocks that can branch a Pauli label; noiseless blocks can still move labels arbitrarily by a signed permutation. The proof works for **each fixed circuit and each fixed choice of angles**, with no averaging over angles or circuit instances. The cutoff is independent of the number of gates. This is a restricted noisy-model result, not a simulation of general noiseless BQP.

[Angrisani–Puig–Teng–Holmes, Theorem 3](https://arxiv.org/html/2609.40174v2) already give a deterministic polynomial-time simulation for ordinary bounded-locality gates with full local depolarizing noise, with a sharper small-angle/noise trade-off than the bound below in regimes where it applies. [Fontana et al., LOWESA](https://arxiv.org/html/2306.05400) already count up to 2^ell rotation histories of activity at most ell, including discussion of phase noise. Their accuracy bound uses an angle-ensemble L2 error, and their Theorem 3 and Section IV distinguish fixed-random angles and correlated angles. The additional result here is a circuitwise Hilbert–Schmidt tail bound under block-selective noise, allowing signed-permutation steps and wide rotations. Under fully gate-local noise the bound also gives a short alternative to the older quasipolynomial gate-based proof of [Schuster–Yin–Gao–Yao](https://arxiv.org/html/2407.12768v2); it is not the first polynomial-time result for their ordinary depolarizing setting.

## 1. Block-activity theorem

Use phase-free Hermitian Pauli strings as an orthonormal basis in the convention <A,B> = Tr(A†B)/2^n. A fixed noisy Heisenberg circuit is a sequence of real matrices M_t in this basis, t=1,…,T. We require an efficient description of each step as an orthogonal direct sum of blocks (possibly rectangular):
- The blocks partition input Pauli labels and also partition output labels. These two partitions need not coincide. Each input block maps only to its own output block; empty images can equivalently be represented by zero columns.
- Each block b has an integer cost c_b≥0. For fixed constants B≥2 and 0<q<1, each input column has at most B^(c_b) listed P-dependent output labels and the block operator norm is at most q^(c_b).
- Given an input label and the remaining budget, one can determine its cost before listing the outputs; when it fits, list the allowed outputs and compute each transition coefficient to b bits in time polynomial in the circuit description and b per listed transition. Lists may include zeros, but they must respect the size bound. This is a specified structural format, not an algorithm for finding a hidden block decomposition. In particular, no equality/zero test on approximate coefficients is required.

Let O have m explicitly listed Pauli coefficients, and let w=||O||_2 denote its normalized Hilbert–Schmidt norm. The algorithm explores the Pauli paths with total cost at most ell, and sums their signed coefficients. If X is the exact evolved observable and X_ell this truncated path sum, then
```
||X-X_ell||_2 ≤ w q^(ell+1)/sqrt(1-q²).
```
It takes at most (T+1) m B^ell path updates, with polynomial bit cost per update. In particular, for any particular fixed input state rho with efficiently evaluable Pauli expectations, let K be a supplied upper bound on sqrt(2^n Tr(rho²)). The absolute expectation error is at most K times the displayed bound, by Cauchy–Schwarz for Tr(rho (X−X_ell)). For fixed q,B and polynomial m,K,w, this gives a uniform deterministic polynomial-time algorithm for inverse-polynomial additive accuracy, including any k=O(log n) clean qubits on an otherwise maximally mixed input. The same bound implies a root-mean-square expectation error on a state ensemble with E[rho]≤cI/2^n, replacing K by sqrt(c): (Tr(rho Y))²≤Tr(rho Y²) for Hermitian Y. This is a consequence of the operator bound rather than an averaging assumption in the proof.

### Proof of the cutoff

Scale block b in M_t by (z/q)^(c_b) to obtain M_t(z). On the complex unit circle every block has norm at most one. Orthogonality of both label partitions implies that the full M_t(z) is a contraction there, including for complex vectors. If v is the Pauli coefficient vector of O, write
```
M_T(z) ... M_1(z) v = sum_(d≥0) z^d v_d .
```
This is a finite vector-valued polynomial. Its circle norm is at most ||v||_2 for each point, so Parseval gives sum_d ||v_d||_2²≤||v||_2². Evaluating at z=q gives the exact output. The coefficient q^d v_d is exactly the sum of physical paths of total cost d, with their original amplitudes, including coherent collisions in a single Pauli coordinate. Therefore Cauchy–Schwarz over d>ell gives the stated geometric tail. One can equivalently maintain a Hilbert register recording cost, shift it by the block's cost at each step, and use that both the input and output sectors of different blocks are orthogonal. Applying a damping bound separately to paths and summing their absolute values would not yield this small-noise result.

The finite search does not choose the positions of charged steps in advance. A node at accumulated cost d has capacity B^(ell−d). A block of cost a that fits has at most B^a children, each of capacity B^(ell−d−a); their total capacity is at most that of the parent. Too-expensive nodes terminate immediately; zero-cost steps are unary. Hence at every chronological step there are at most m B^ell prefixes, regardless of T. This includes paths with different costs visiting the same label. No cutoff decisions depend on numerical amplitudes.

For bit complexity one can keep exact dyadic approximations to all listed coefficients, with each approximation clipped to [−1,1] for transitions and state expectations. A path has T gate factors, an observable coefficient and an expectation factor. The gate factors have exact absolute value ≤1. If all factors are approximated within 2^(−b) and W≥1+max_P |O_P| is a supplied bound, a telescoping product bound gives per-path error ≤(T+2)W 2^(−b). Summing over the path bound sets b=O(log(T+2)+log(m+1)+ell log B+log(W/epsilon)). Dyadic products and sums have polynomial bit length per update. Use a rational q in (0,1) certified to bound the desired norms (or round a preassigned fixed bound outward), and choose ell by rational comparisons against q^(2(ell+1))/(1−q²); no transcendental computation is necessary. The simulation may sum directly against expectations without storing the final operator.

### Purity/noise trade-off

If the list of expectations r(P)=Tr(rho P) instead satisfies ||r||_p≤K_p for some p≥2 (including infinity with K_infinity=1 for every state), every v_d is supported on at most m B^d labels. This follows from the same capacity argument with ell=d. Hölder on that support and Cauchy–Schwarz over degrees now give the bound
```
|Tr(rho (X−X_ell))| ≤
    w K_p m^(1/2−1/p) a^(ell+1)/sqrt(1−a²),
    a = q B^(1/2−1/p) < 1 .
```
Thus arbitrary pure inputs with computable Pauli expectations are permitted in the stronger damping regime q<1/sqrt(B), or under intermediate certified coefficient norms. The polytime result at all fixed q<1 uses the purity assumption and makes no claim for arbitrary pure inputs outside this stronger damping regime.

## 2. Realizations and limitations

**Local noise without readout or idle noise.** A k-qubit bounded-locality unitary conserves the identity line and the traceless local Pauli block, separately for each outside string. If a unital and trace-preserving channel before or after it has local traceless 2-norm at most q<1, charge cost one for that block and zero for the identity. One may use B=4^k−1 for k≥1. In particular independent single-site depolarization on the acted-on sites has this property. Noisy or noiseless explicitly given Clifford steps (with optional diagonal Pauli factors of magnitude≤1) are signed weighted permutations and can be free. Local damping may vary arbitrarily between charged steps subject to the common bound. An explicit rational/algebraic local channel list, or efficiently approximable local entries with structural zeros specified by the blocks, meets the bit-access condition.

**Arbitrarily wide Pauli axes with aligned dephasing.** For U=exp(−i theta A/2) and a nonidentity Hermitian Pauli A of any weight, commuting Paulis are fixed, while anticommuting Q is mixed only inside span{Q,iAQ}. The latter is a pair of phase-free Pauli labels up to signs. The channel D_A(B)=(1+t)B/2+(1−t)ABA/2 leaves the full commutant untouched and acts by t on the anticommuting pairs. With |t|≤q, either before or after U it gives a charged 2-by-2 block of norm |t| and a free identity on the commutant. Take B=2, without requiring any restriction on geometry or gate angle or on repetitions/correlations of the angles. These gates may be interleaved with arbitrary noiseless Clifford circuits. Depending on the axis, a positive fraction of traceless Pauli directions suffer **no** per-gate attenuation, so a uniform traceless-block spectral gap need not exist. This does not make the individual gate noise independent across its participating qubits. The claims concern the explicitly composed memoryless gate channels, not correlated noise across time. For bounded-locality physical gates the same formulas also include single-qubit axis dephasing.

**Two-sided dephasing around a perpendicular axis.** Let A and D be anticommuting Pauli axes, rotate around A, and dephase along D both before and after, with the same coefficient t and |t|<1. For each anticommuting-with-A pair, exactly one label commutes with D and the other anticommutes with D. Its transfer block, up to signs, is diag(1,t) R(theta) diag(1,t). Set r=t². Its squared singular values lambda_+≥lambda_- have product r² and sum (1+r²)cos²(theta)+2r sin²(theta). In particular
```
(1−lambda_+)(1−lambda_-) = (1−r)² sin²(theta),
||block||_2² = lambda_+ ≤ 1−(1−r)² sin²(theta).
```
The inequality uses 0≤lambda_-≤lambda_+≤1 (and the bound with zero right-hand loss is trivial), so the block contracts whenever sin(theta)≠0. A family with |t| bounded away from 1 and |sin(theta)| bounded away from zero thus satisfies the theorem, although the dephasing need not be aligned with the rotation. The A-commuting singleton blocks remain free with scalar factors of magnitude at most one. Exact zero-angle or Clifford permutation steps can be kept free as before. This example does not imply simulation with arbitrary unaligned one-sided dephasing; its anticommuting pair may have norm one.

These statements approximate specified observables, not joint output distributions in total variation. They assume no resets, classical branching conditioned on unspecified measurements, or fresh low-entropy qubits injected during the circuit unless independently included within an appropriate fully specified transfer/endpoint model. They do not give a complexity upper bound for general fault-tolerant BQP.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_branch_selective_pauli.py
```
Finite rational checks compare direct, coefficient-registered and capped path propagation, including blocks with different input/output partitions, signed zero-cost steps, exact cost coefficients and coherent collisions, and independent dephasing/rotation block tests. The uniform result is the proof above, not an inference from finite tests.
