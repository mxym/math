# Decodable noisy quantum outputs invisible to all low-weight final observables

This gives a concrete information obstruction to reading quantum decisions only from final low-support marginals. It is not an assertion that classical algorithms with the full circuit description cannot simulate those circuits.

## Main statement

For integers ℓ≥20, let q=2^ℓ, m=4ℓ, k=q/2, d=floor(m/40), and N=mq. There is a uniformly constructed Clifford encoding of one logical qubit into N reported qubits with these properties.

1. For every subset S of the reported qubits with |S|<kd, its entire reduced density matrix is independent of the logical input. This remains true after any fixed tensor product of local channels on the reported qubits. In particular the equality holds for every observable of support less than N/160, even on general coherent input states, since kd≥N/160.
2. There is a deterministic polynomial-time decoder of the computational-basis outcomes that exactly reproduces the logical computational-basis measurement under up to w=floor(qd/16) arbitrary endpoint bit errors. In particular w≥N/2000 for the stated lengths. It also works for independent endpoint bit flips with probability ≤1/10000 per bit, with error exp(−Ω(N)).
3. Appending this encoder to the designated output qubit of an arbitrary explicit BQP circuit makes its decision probability recoverable by the fixed classical decoder from the noisy reported bits. All less-than-kd-body final marginal data remain independent of the acceptance probability. For each circuit description length, choose q polynomial in that length (at least the length and 2^20), so the construction is an ordinary polynomial-time reduction.

The exact endpoint error guarantee also holds for any channel all of whose Kraus matrix elements connect computational basis words only within Hamming distance w, since the decoder is uniform over each such error ball; the equality of low-weight marginals is claimed only before the channel and after *product* channels. We do not assume or prove any robustness against arbitrary faults throughout the quantum circuit.

## An inner pair found deterministically

We need a binary m×2ℓ matrix G=[G₀ G₁] with ℓ columns in each part such that:

* Every nonzero s∈F₂^(2ℓ) has wt(Gs)≥d. Thus G is injective and its image is an ordinary distance-d linear code.
* Every nonzero h∈F₂^m with wt(h)<d has G₀ᵀ h≠0. Thus every projection of the image of G₀ onto fewer than d positions is surjective.

For independent fair entries of G, each fixed nonzero s violates the first condition with probability at most 2^[−m(1−H₂(1/40))], by the binary binomial tail. A fixed h≠0 has G₀ᵀh=0 with probability 2^−ℓ. There are at most 2^[mH₂(1/40)] h of the relevant weights. Since H₂(1/40)<1/5, the expected total number of the two kinds of bad witnesses is strictly less than

    2^(2ℓ−4m/5) + 2^(m/5−ℓ) = 2^(−6ℓ/5)+2^(−ℓ/5) < 1.

The entropy estimate, for example, follows from log₂ 40<6 and −ln(1−x)≤x/(1−x), with ln 2>1/2. To derandomize this choice, assign the matrix entries one at a time by the method of conditional expectation. For each enumerated s, each row parity is either determined by the assigned bits, or uniform if any of the selected entries is still free. These fair row parities are mutually independent, so an ordinary binomial tail gives the conditional probability. For each enumerated h, the column parities of G₀ are similarly determined or independent fair; the conditional probability is zero if a determined parity is 1, and otherwise the product of the fair-zero probabilities. Choose the next bit so as not to increase the sum of these conditional probabilities. The sum is exact rational arithmetic with power-of-two denominator at most 2^m, and there are at most 2^(2ℓ)+2^m witnesses per step, polynomial in q because m=4ℓ. The final integer number of bad witnesses is less than one. This supplies a deterministic bit construction, not a search over 2^(2mℓ) complete matrices.

Identify an ℓ-bit word a with a symbol of F_q. The inner encoding of its computational state is

    |a⟩  ↦  2^(−ℓ/2) Σ_{u∈F₂^ℓ} |G₀u+G₁a⟩.                   (1)

To implement it, prepare a uniform superposition over the ℓ mask bits u with Hadamards and complete the independent columns of G to an invertible binary matrix. The latter is implemented by CNOTs and swaps, with the extra coordinates initialized to zero. This is an isometry with no retained mask register outside its m outputs. Restricted to any s<d output bits, the induced channel is the constant marginal channel τ↦tr(τ) I/2^s. In fact, two distinct codewords in (1) disagree on at least d bits, so their cross term vanishes when tracing the complement of any such subset. For a fixed a, G₀u is uniform when restricted to that subset, since a proper linear image would have a nonzero dual h supported there.

In the classical measurement basis, exhaustive nearest-inner-codeword decoding tries 2^(2ℓ)=q² possible (u,a) pairs and recovers a whenever the block has fewer than d/2 bit errors. The algorithm returns some symbol also outside that radius.

## Outer polynomial isometry and concatenation

Construct F_q deterministically, e.g. enumerate monic irreducible binary polynomials of degree ℓ, using trial divisions by monic factors of degree at most ℓ/2. This takes polynomial time in q; field arithmetic takes polynomial time in ℓ. Evaluate polynomials at all z∈F_q, in a fixed order. For α∈F_q put

    |α⟩  ↦  q^(−(k−1)/2)
              Σ_{f∈F_q[X]: deg f<k, [X^(k−1)] f=α} |(f(z))_{z∈F_q}⟩.   (2)

As before, prepare the (k−1)ℓ random coefficient bits with H gates and extend the binary linear evaluation injection to an invertible square binary matrix with extra zero input wires. Thus (2) is a Clifford isometry. To encode only an output qubit, identify its two computational values with α=0 and α=1 (choose a field basis with 1 as one basis element and put all other logical bits at zero).

For any set of fewer than k whole outer symbols, the marginal channel of (2) is constant. On any such subset S, evaluation of the k−1 lower coefficients has full rank: arbitrary values at those sites can be interpolated by a polynomial of degree <k−1, regardless of the fixed leading coefficient. Distinct polynomials of degree <k disagree in at least q−k+1 sites, so their cross terms vanish when tracing the complement of S (indeed |S|<k<q−k+1). This proves constancy as a quantum statement, not just equality of the two computational-basis probabilities.

Now apply (1) to each of the q outer symbols separately. Any S of fewer than kd physical bits has fewer than k inner blocks in which at least d bits are retained. On every other block, tracing to the retained positions applies the constant channel from (1), which is equivalent to tracing out its logical outer symbol and supplying a fixed tensor factor. On the fewer than k remaining outer positions, the input to the other marginal channels is itself fixed by (2). Thus the entire reduced state on S is independent of the logical input. The same identity holds when the logical qubit is entangled with arbitrary work left outside the reported register, because the channel on S is a constant-output trace channel. Product local channels do not change the assertion: to compute the new marginal one may simply apply their factors supported on S to the old marginal, since each excluded factor is trace-preserving.

## Efficient readout under endpoint errors

After measurement, the outcome before noise is a concatenated classical codeword. First apply the inner nearest-neighbor decoder to every length-m block. Each incorrect decoded symbol consumes at least d/2 bit errors; hence w≤qd/16 adversarial bit errors can cause at most q/8 incorrect outer symbols. The normal unique Reed–Solomon radius is floor((q−k)/2)=q/4, which is larger. Recover the polynomial f and report its leading coefficient α (in the two-valued use, its designated logical bit).

For completeness, if a received outer word has at most e=floor((q−k)/2) errors, solve the linear equations B(z)=A(z) y_z in coefficients of deg B≤e+k−1 and deg A≤e, taking A monic of degree e. A solution exists by taking the product of the actual error locator with a monic factor to reach degree e and setting B=Af. Every solution then satisfies B−Af=0, because that polynomial of degree≤e+k−1 has at least q−e≥e+k roots at the correct positions. Polynomial division recovers f. This is the standard Welch–Berlekamp decoding argument. All operations are on O(q) field coordinates.

In particular the decoder is correct for every word within Hamming distance w of a computational word in the support of a given logical α state. The corresponding recovered-label sets are disjoint. If each noise Kraus operator only connects pairs with distance ≤w, its action sends each logical label subspace into the corresponding decoded-label subspace. Projective outcome probabilities of that decoded label are therefore unchanged: cross-label terms vanish in that probability, and trace preservation retains the trace of each label block. This addresses arbitrary coherent logical input, with no independent-error assumption for this readout claim. For independent bit flips of rate ≤1/10000, the event of more than w≥N/2000 flips has probability exp(−Ω(N)) by the binomial Chernoff bound. A small final flip layer may be included explicitly as part of a circuit sampling model; no long noisy evolution is being simulated here.

## Consequences and precise scope

Let an arbitrary circuit have logical acceptance p. Its measurement of the complete noisy reported register, followed by the deterministic decoder, gives a bit of probability p±exp(−Ω(N)) in the independent noise model. To preserve any chosen fixed BQP gap, standard amplification before encoding suffices. The output task is therefore PromiseBQP-hard in this ordinary explicit-input setting, and is in PromiseBQP by running the circuit, sampling the specified independent flips and decoding.

The low-weight data alone are provably insufficient, not just hard to compute. Fix the same length and compare logical |0⟩ with |1⟩. For independent flips below threshold their noisy measurement laws have total variation at least 1−2 exp(−Ω(N)) (use the decoder event); yet every reported quantum marginal on fewer than kd positions agrees exactly. Any rule whose only information about the state is those marginals, or all Pauli expectations of weight less than kd, sees identical information in both cases. At least one of its estimates of the decoded probability errs by at least 1/2−exp(−Ω(N)). Equivalently, on the classical outcomes, every degree-<kd parity polynomial has identical expectation under the two laws and cannot uniformly approximate the ±1 decoded answer within 1−2 exp(−Ω(N)). The number of given low-weight coefficients can even be exponential; the obstruction here is the information retained, not the cost of computing it.

This does **not** exclude algorithms inspecting the full circuit, decoding symbolically before simulation, using higher-support information, or exploiting an average-case circuit architecture. It is not a P versus BQP separation and does not contradict Pauli-path algorithms using circuit-dependent information or architecture/noise hypotheses.

The polynomial share code is the [Cleve–Gottesman–Lo](https://arxiv.org/abs/quant-ph/9901025) construction, and concatenated quantum Reed–Solomon/CSS code constructions are an established technique (see, e.g., [asymptotically good quantum codes based on concatenation](https://arxiv.org/abs/0901.0042)). The code family here is chosen for a short explicit derandomization and the exact output-information calculation, not a new coding bound or a claim of positive quantum rate. Contemporary limitations and simulation results include [Pauli path simulations of noisy quantum circuits beyond average case](https://quantum-journal.org/papers/q-2025-05-05-1730/) and [typical-circuit propagation with arbitrary local noise](https://arxiv.org/abs/2501.13101). The restriction here is specifically to final reduced-state information, with a fixed explicit encoder/decoder and endpoint noise only.

Normal replay:

    python3 theoretical-cryptography/verify_factor_low_weight_noisy_decoding.py

The checker validates representative conditional-expectation code construction, complete small quantum marginal equalities (including coherence terms), and exact inner/outer decoding under corruptions. The proof above supplies the asymptotic constants; the tiny checks need not realize those worst-case parameters.
