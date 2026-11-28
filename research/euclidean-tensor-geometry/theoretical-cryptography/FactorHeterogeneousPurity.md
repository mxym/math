# Heterogeneous polarized inputs: one-clean-qubit simulation and reversible concentration

Let an n-qubit register be initially diagonal with independent bits satisfying
```
Pr[X_i=0]=(1+b_i)/2,   Pr[X_i=1]=(1−b_i)/2,
−1≤b_i≤1 rational and explicitly specified.  S=Σ_i b_i².
```
We consider a known unitary circuit followed by measurement of a specified Pauli, with no intermediate resets. The circuit may use arbitrarily many additional maximally mixed qubits, included among b_i=0. This note gives two algorithmic bounds in this model. They say nothing about a separation of noiseless DQC1, P, or BQP.

1. If S=O(log n), every output Pauli expectation can be estimated using polynomially many **one-clean-qubit normalized trace experiments** and polynomial classical computation. The statement is for non-identical and completely specified biases, without a bound on the highest point likelihood.
2. For 0<ε≤1/2, put L=ceil(log₂(2n/ε)). One can use a deterministically compiled polynomial-size unitary (polynomial in n, encoded bias bit length and 1/ε), **with no extra qubits even as workspace**, to make at least S/9−L qubits jointly zero except with probability ≤ε (with zero designated bits allowed if the lower bound is negative). Conversely, every unitary that produces k designated bits jointly zero with probability ≥1−ε satisfies S≥(1−ε)k−h₂(ε). Thus the extracted purity is optimal in order for S sufficiently larger than the logarithmic additive term.

The known sources are [Knill–Laflamme one-clean-qubit trace estimation](https://arxiv.org/abs/quant-ph/9802037), [Ambainis–Schulman–Vazirani for k clean and all other bits maximally mixed](https://arxiv.org/abs/quant-ph/0003136), and [Schulman–Vazirani reversible cooling](https://users.cms.caltech.edu/~schulman/Papers/heat-engine.pdf), which already gives asymptotically optimal purification for shared polarization. The general entropy obstruction and idea of cooling are not new. Here the additions are explicit heterogeneous-bias guarantees, a finite precision trace reduction in the low-purity regime, and a uniform no-workspace linear-code implementation in the high-purity regime. No leading optimal coefficient is claimed.

## 1. Implementing a Boolean predicate on one existing target

Let f have a polynomial-size fan-in-two Boolean circuit of depth O(log N); its input wires will remain controls. There is a polynomial-size circuit on those wires and an existing target that acts as I if f=0 and iZ if f=1, regardless of the state of the target. This is the SU(2) branching-program construction; compare [Ablayev–Moore–Pollett](https://www.cs.sjsu.edu/faculty/pollett/papers/ic05.pdf). Here are exact Clifford+T generators for this use.

Set R=iZ, U=iX, V=i(X+Y)/sqrt(2); these are conjugate by H and TH. The commutator UVU†V† equals iZ: U²=V²=−I, UV=−(I+iZ)/sqrt(2). For f AND g, conditionally apply U on f and V on g, then their inverses, in the order realizing the indicated matrix commutator. It is I unless both predicates are true, in which case it is R. A NOT is realized by R times the inverse of the program for its input; OR follows from AND and NOT. A leaf is a controlled iZ gate, exactly S on its control followed by CZ, or a constant target operation. At logarithmic depth the recursive program has polynomial length (unfolding the circuit poses no problem). Attention to the exact phases is essential: the square of this program is a conditional scalar −I if f=1 and I otherwise, usable on a borrowed target of arbitrary state, returning it unchanged. Conjugation by H instead implements iX on the target conditionally, which acts as an ordinary bit flip on diagonal input distributions.

We use [Hesse–Allender–Barrington uniform TC⁰ iterated multiplication](https://www.cs.rutgers.edu/~allender/papers/division.pdf) to implement exact predicates comparing products of polynomially many polynomial-bit nonnegative integers. Both iterated multiplication and the subsequent arithmetic comparisons have uniform polynomial-size fan-in-two logarithmic-depth circuits. For the inclusion TC⁰⊆NC¹ here, replace majority by logarithmic-depth carry-save addition followed by comparison with the threshold; the number of threshold circuit layers is fixed. Parities, selecting factors by controls, and polynomially many parallel comparisons followed by a balanced AND or OR preserve the depth bound. Our circuit generator constructs the ordinary Boolean circuits first and substitutes their rational constants; no reversible arithmetic workspace is presumed.

## 2. Low purity: one-clean-qubit weighted trace

Write μ(x)=Pr[X=x] and D(x)=2^n μ(x)=∏_i (1+b_i(−1)^(x_i)), the likelihood relative to uniform. Let A=U† P U where P is a nonidentity measured Pauli, so A is Hermitian, ||A||≤1, Tr A=0, and the desired expectation is
```
E_uniform[D(x) <x|A|x>].
```
The normalized second moment K=E_uniform[D²]=∏_i(1+b_i²)≤e^S. For a desired 0<ε≤1, take an integer M≥4K/ε, bounded by 1+4K/ε. Replacing D by its cap min(D,M) changes the expectation by at most K/M≤ε/4, including when the highest likelihood is exponential. Let m be the least integer with 2^m≥4M/ε, and use an m-bit maximally mixed register r=0,…,2^m−1. The sign unitary W acts on computational-basis inputs by +1 when
```
r+1 ≤ 2^m min(D(x)/M,1)
```
and −1 otherwise. For each x, the average sign is 2 floor(2^m min(D(x)/M,1))/2^m−1. With τ the normalized trace over both registers, M τ(W(A⊗I))/2 represents the capped expectation up to the rounding error M/2^m≤ε/4; there is no constant correction since τ(A⊗I)=0.

The comparison is exact by iterated integer multiplication after clearing all known rational denominators, and the conditional-sign construction of Section 1 realizes W using one borrowed maximally mixed qubit, not a second clean bit. The trace is of a unitary product, although A and W need not commute; the trace is real by cyclicity. A standard one-clean-qubit Hadamard trace test of W(A⊗I) estimates it to error ε/M with O((M/ε)² log(1/δ)) repetitions at failure probability δ∈(0,1/2], giving the desired additive ε after rescaling. Controlled gates act on the one clean probe, with remaining registers mixed. For example apply the conditional-sign construction to the comparison AND the probe to obtain controlled W; controlled fixed local gates in A are compiled as constant-size-gate operations to sufficiently small precision if needed. Identity observables have their trivial exact answer. Arithmetic and individual experiment length are polynomial in n, all encoded bit lengths, circuit length and log(1/ε); the number of experiments is polynomial also in 1/ε if S=O(log n). More generally the bound records the explicit factor K² in the shot complexity, apart from powers of 1/ε, rather than claiming a classical randomized or deterministic algorithm for noiseless DQC1.

Conversely, if a specified profile has S≥n^(−c) for a constant c, some |b_i|≥sqrt(S/n) is inverse polynomial. Use that wire, optionally flipped, as the Hadamard-test control and supply independent maximally mixed target wires; linearity in its bias attenuates the desired trace by |b_i| but does not change its sign. Repetition restores inverse-polynomial resolution. Thus within the stated repetition convention, an explicitly accessible profile with n^(−c)≤S≤C log n suffices for the one-clean-qubit trace model even when **every** individual bias tends to zero. At the opposite limit, trace distance from the maximally mixed state is at most sqrt(K−1)/2 by scalar Cauchy–Schwarz. If S is negligible in n, no unitary and one-output measurement can make a non-negligible bias from that state alone. This last observation does not restrict what external classical processing can compute.

## 3. Weighted linear-code compression without extra qubits

Partition wires greedily into disjoint blocks as follows: add consecutive wires to the current block until its sum S_B of squared biases is at least 8L, then start a fresh block. Each full block has 8L≤S_B<8L+1. Ignore a final incomplete block. We construct L purified output bits from each full block, except with probability at most 2^(−L). A union bound gives total failure at most n 2^(−L)≤ε/2. The number of designated output bits is at least
```
L (S/(8L+1)−1) ≥ S/9−L;
```
integer counts may of course be zero.

### Constructing the code

For a full block with d wires and rational a_i=1−b_i²/2, choose d length-L column vectors g_i in F₂^L. The codeword from t∈F₂^L is c(t)_i=<t,g_i>. Its potential is
```
Φ = Σ_(t≠0) ∏_i a_i^c(t)_i .
```
For independent uniform columns each nonzero t has independent bit values with mean 1/2, so
```
E Φ = (2^L−1) ∏_i (1+a_i)/2 ≤ 2^L exp(−S_B/4)
       ≤ 2^L exp(−2L) ≤ 2^(−L).
```
Fix the columns one by one, enumerating all choices and computing the exact conditional expectation by the same product formula on unassigned columns and individual parity factors on the assigned ones. At least one choice is no larger than its parent average. Thus deterministic selection gives Φ≤2^(−L)<1. If a nonzero t mapped to the zero word, its summand would be one, so the chosen code has rank L. The O(d² 2^(2L)) elementary rational operations from a direct implementation have polynomial bit length, and 2^L<4n/ε.

### Decoding and reversible bit movement

For any nonzero codeword c, under an input x distributed as μ_B on the block,
```
Pr[ μ_B(x+c) ≥ μ_B(x) ] ≤ Σ_x sqrt(μ_B(x+c) μ_B(x))
                        = ∏_(i:c_i=1) sqrt(1−b_i²)
                        ≤ ∏_(i:c_i=1) a_i .
```
The first inequality only sums input mass on the compared event and is valid even with zero-probability words. Consequently a maximum-likelihood choice of one representative per code coset, with a fixed lexicographic tie rule, is the actual input with probability ≥1−Φ. This is the product-channel union bound, with exact finite code derandomization supplied above.

Use an invertible binary linear coordinate change x→(u,z), where u has L bits and z labels the code coset, i.e. adding c(t) changes u by t and preserves z. Gaussian elimination constructs the map and a reversible CNOT implementation. For each z, denote the first coordinates of its canonical maximum-likelihood representative by e(z). Implement (u,z)→(u xor e(z),z) on the existing wires. In fact, for each fixed candidate u∈F₂^L, the coordinates of x(u,z) are affine parities of z. Its likelihood numerator is a product of integers known for each branch bit value, with a common denominator for all candidates. For all 2^L candidates, compute pairwise product comparisons in parallel by Section 1; use a balanced AND over competitors (with the fixed tie rule) to test if a candidate wins, and a balanced OR over winning candidates with bit j set to compute e_j(z). The resulting predicates have O(log(n+input bit length+1/ε)) depth and polynomial size. Use conditional iX on the jth existing u wire to flip it based exclusively on z. This corrects all L wires simultaneously as a tuple, up to phases irrelevant to the diagonal state. No clean or dirty scratch wires have been required. Distinct blocks are operated on independently.

For S≥18L, the bound is at least S/18 bits. In particular, if one has a polynomial-time specified sequence of such initial profiles with S(n)≥n^γ for a fixed γ>0, polynomial-width padding permits BQP computation with only these inputs and ordinary noiseless unitary control: first purify enough bits for a desired BQP computation at small constant ε, then use them while leaving the other wires alone. The probability of the jointly clean branch is at least 1−ε, so the output probability changes by at most ε. Such an explicitly specified mixed-input model is also in BQP (prepare each input mixed state to the required precision using a pure-state circuit and discard its auxiliary), so this is a bounded-error simulation in both directions for that range. The scope does not classify intermediate slowly superlogarithmic profiles, and no advantage over classical P is inferred.

## 4. Entropic lower bound

For any unitary on the n wires, the initial total von Neumann entropy is unchanged. Its deficit is
```
Δ = Σ_i [1−h₂((1+b_i)/2)] ≤ Σ_i b_i² .
```
For the inequality, the Taylor series of 1−h₂((1+b)/2) is Σ_(j≥1) b^(2j)/(2 ln(2) j(2j−1)), with nonnegative coefficients summing to one by evaluating at b=1. The endpoint follows by continuity. If the k designated wires measure all zero with probability ≥1−ε, dephasing in the computational basis and the entropy bound for a distribution with one heavy atom give entropy ≤h₂(ε)+ε k for this marginal (use monotonicity of h₂ on [0,1/2]). The remaining n−k wires have entropy at most n−k. Subadditivity proves Δ≥(1−ε)k−h₂(ε), giving the claimed necessary inequality. The argument remains valid with additional maximally mixed wires, but not if free clean bits or resets are supplied.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_heterogeneous_purity.py
```
The checker provides finite rational checks of exact column derandomization, likelihood decoding and tie handling, single-target commutators, and the weighted trace identity and error bounds. The circuit-size and entropy statements are algebraic, not inferred from this finite replay.
