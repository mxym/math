# A finite-word obstruction to compositional passive optical compilation

This tests the bridge from arbitrary circuits to [deterministic bounded-mean passive readout](FactorPassiveCountBudget.md). A natural proposal is to replace each incoming source gate by a passive optical block on reused modes, with a small classical controller and only a final count reader. The following obstruction concerns the **actual constant acceptance gap**, not the impossibility of reproducing a logical state encoding or an individual entangling gate. It holds even without a bound on the monitored mean.

## 1. Model and statement

Fix the logical width, the total input word length (or let it be known to the compiler), an optical budget `m` modes and `N` photons, and `K` classical compiler states. At each source position the deterministic compiler may update its state and emit any passive mode unitary, using the gate symbol, current state and position. It cannot retain other information about the already-read source or inspect future symbols. The family may be nonuniform in width and length; no running-time limit is placed on any of its transitions. An emitted block may itself have any length. All optical effects before the reader are passive and in the same fixed mode space. The initial N-photon state is fixed for the chosen width and length. Allow an arbitrary final reader depending on the final compiler state, including any predicate of photon counts. To allow heralding, model this reader by effects `0<=A_q<=H_q<=I`; for each promised input require herald success at least `s>0`, and let the reported probability be `tr(A_q rho)/tr(H_q rho)`. No-heralding is the case `H_q=I,s=1`. Neither source configurations outside the promise nor heralding below s enter a supposed successful decoder.

Set `N_+=max(1,N)`. A sufficient condition for failure at an explicitly specified common source length is
~~~text
1 <= k <= 2^(n-1),
k > K log_2 K + 2 K m^2 log_2(ceil(192 m N_+ / s)+1).
~~~
There is a family of same-length source circuits on `n+O(n)` wires and `O(nk)` gates (hence `O(nk log n)` source bits), with exact probabilities in `{0,1}`, on which the compiler cannot preserve the usual conditional gap `<=1/3` versus `>=2/3`. The number of logical bits n here names the address register, not auxiliary wires; the latter have linear size and start at zero. The source uses only real elementary gates H, X, Z, CNOT and Toffoli. The physical lower bound holds for arbitrary N-photon inputs, not only the Fock product input of the positive theorem.

This differs from restrictions on particular logical rail encodings or exact encoded gates, such as [the single-rail impossibility theorem](https://www.nature.com/articles/srep01394), and from invariants of individual state conversions in [Parellada et al.](https://arxiv.org/abs/2307.11478). We impose **only gap agreement on the tested final bit**, not state equivalence, code preservation, universality of exact process synthesis, or a restriction on which optical modes can mix. The proof combines a finite-word continuation test (cf. [measure-once quantum automata](https://arxiv.org/abs/quant-ph/9903014)) with the passive sector's quantitative mode-space metric.

## 2. A fixed-length logical word with k independently testable phase bits

For logical address width n at least two, choose k distinct binary strings `x_j` of length n with first bit one. For every Boolean table `a=(a_1,...,a_k)` make a diagonal middle word with data action
~~~text
D_a |x> = (-1)^(sum_{j : x=x_j} a_j) |x>.
~~~
For each j, compute equality with `x_j` into a scratch bit using a Toffoli ladder, apply Z iff its dictionary bit is one, and uncompute. Use a common dummy wire in a plus state. When the dictionary bit is zero replace that single Z with X on the dummy, which leaves it unchanged. This ensures the same middle length and same positions for all tables even without a syntactic identity gate. No equality or reading operation requires knowing the final answer.

For index j choose a prefix W_j preparing `(|0>+|x_j>)/sqrt(2)` on the data and plus on the dummy, and its inverse as suffix. Apply H on the first data bit and CNOT from it to each other data wire in the support of the chosen label. In positions for data bits outside the support, apply CNOT to the dummy plus instead, a harmless operation. So all contexts have the same length and the same final measured bit (the first data bit). All scratch bits uncompute. Running W_j, then D_a, then W_j inverse sets that bit to `a_j` exactly. The words are ordinary instances of the explicit bounded-gap circuit problem, not phase-oracle inputs. The equality ladders have length O(n) per record and share O(n) scratch bits.

## 3. Physical continuity and a bounded transfer record 

The N-photon unitary of mode transformation U is its action on the symmetric tensor sector, denoted `Gamma_N(U)`. For any mode unitaries U,V, telescoping one factor at a time in `U^tensor N - V^tensor N` gives
~~~text
||Gamma_N(U)-Gamma_N(V)||_op <= N ||U-V||_op .
~~~
For any fixed input state and measurement effect between zero and identity the probability difference is at most `2N ||U-V||_op` (expand the two unitary factors). Prepending and appending identical mode unitaries preserves the norm distance. If two final readers have identical effects and both herald with probability at least s, the conditional probability difference is at most `4 N ||U-V||_op/s`: separately bound the differences of the unconditioned numerator and denominator, and use that the numerator is at most the denominator. Thus extremely small herald probabilities are precisely where this continuity test would require extra precision.

Take `eta=s/(48 N_+)` and grid each real and imaginary matrix coordinate in cells of width `eta/(2m)`. If two m-mode unitaries are in the same cell on all entries, their Frobenius and hence operator distance is at most eta. There are at most
~~~text
G = (ceil(192 m N_+ / s)+1)^(2 m^2)
~~~
cell codes. The grid assigns finite codes even if a compiler is given exact arbitrary real parameters. The precision scaling uses log N, not N effective bits per entry.

For each middle word a, record its transfer for **every** possible incoming compiler state: the ending compiler state, and the grid code of the complete passive matrix emitted by the middle. There are at most `(K G)^K` profiles. The source's position-dependent schedule causes no trouble because both contexts put the middle at identical positions. The starting state and emitted passive prefix for a given j are common to all a. If `2^k>(K G)^K`, two distinct phase tables have the same profile. Choose j where they differ. Under W_j both enter the middle from the same state, leave from the same state, and hence execute the identical compiled suffix before the same physical reader. Their physical conditional probabilities differ by at most 1/12, while one must be at least 2/3 and the other at most 1/3. This is the contradiction. It uses the circuit that actually implements the measured bit; it does not compare an incorrectly scaled intermediate amplitude.

## 4. Resource interpretation and randomized variants

If the optical hardware and controller are fixed per logical width, and `m,K,log N_+,log(1/s)` are polynomial in that width, then a sufficiently large k polynomial in the width satisfies the displayed inequality and is still far below `2^(n-1)`. Thus this word-compositional fixed-resource route fails already on **polynomial-size source words** (with polynomial degree allowed to depend on the proposed budgets), not only in a dense-group limit with unbounded word length. For fixed length the inequality is a trade-off; if the compiler increases m with source length, the particular profile proof may give no contradiction. If the controller has b bits, then K can be as large as `2^b`; in particular a polynomial profile-state bound is not a lower bound against arbitrary polynomial *bit* memory. The profile is just a counting device; there is no claim that a successful compiler must implement all state profiles as an explicit table.

There is also a randomized unheralded version. Suppose passive-block and controller choices depend on fresh private or shared randomness at each source position, and the averaged acceptance of the returned passive experiments must have the same constant gap. Expose the randomness per position as shared coins. For a fixed coin tape the same transfer encoding has length at most `B=ceil(K(log_2 K+log_2 G))` bits with s=1. Alice given a can send that profile to Bob given j without knowing which prefix Bob will use. Bob runs the prefix controller, reads its middle transfer entry, and uses any fixed unitary representative of the optical grid cell, then the corresponding logical context's compiled suffix and reader. Such a representative exists for any used cell. The argument is information-theoretic; Bob need not classically simulate this experiment efficiently. Using its physical acceptance law loses at most 1/24 relative to the exact public-coin compilation. Thus for independent uniform a, Bob can recover each requested bit with error at most 3/8 on average, and the same profile serves all bit indices. Elementary entropy bounds give
~~~text
B >= k (1-h_2(3/8)),
~~~
where h_2 is binary entropy. Indeed each conditional bit entropy given the message and shared randomness is at most h_2(3/8) by the binary decoding error bound, so joint conditional entropy is at most their sum. This is a constant-factor version of the same trade-off, not a statement about arbitrarily tiny or seed-dependent herald probabilities.

**What is left.** The result excludes one natural gap-preserving route to the bounded-count optical theorem: a sequential substitution with fixed reused modes, small finite controller, and bounded terminal herald cost for all source words. It neither excludes a whole-gate-table preprocessing compiler with growing optical resources nor proves that arbitrary passive output predicates are easy or hard. The family is explicitly solvable by a global classical computation that inspects the middle and later tested address, so it is not offered as a computational separation between P and BQP. In particular it does not exclude the adaptive optical resources in [KLM](https://arxiv.org/abs/quant-ph/0006088).

[Exact finite checks](verify_passive_compositional_gap.py) verify actual source word context bits and phases, and the sector normalization and reader stability on passive Fock instances. The universal counterexample follows from the metric and continuation counting, not from the finite fixtures.
