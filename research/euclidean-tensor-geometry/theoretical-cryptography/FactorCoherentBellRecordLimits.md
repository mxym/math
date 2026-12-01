# Coherent Bell records: a uniform-birth compilation and a whole-record readout obstruction

We test two ways to avoid the immutable control assumption in [coherent control elimination](FactorCoherentControlElimination.md). Compiling through coherent Bell records does preserve the full source gap and permits actual intermediate control writes and cross-round feedback, but does not meet the hypotheses of that deterministic algorithm. Omitting feedback and replacing it by a whole-record recovery step has a quantitative obstruction on a complete, fixed-input, one-bit problem, even when the record processing and its few correction choices may depend on the *entire explicit gate table*.

## 1. An exact native circuit with independently born records

Let `P(a,b)=X^a Z^b` (a real Pauli, including its order). For a real unitary `U` on a block of `k` bits, prepare the resource
~~~text
Omega_U = d^(-1/2) sum_z |z> U|z>,   d=2^k.
~~~
On a data input `psi` and the first half of the resource, apply the ordinary Bell CNOTs and Hadamards *without measuring*. The first two registers store `b,a` in the computational basis. The exact isometry is
~~~text
psi -> (1/d) sum_{a,b} |b,a> U P(a,b) psi .
~~~
Indeed the CNOT changes the resource label to `a=z+i` on input basis label `i`, and the H bank contributes `(-1)^(b dot i)`. This identity holds against arbitrary entangled surroundings. Every new record has the uniform conditional law independently of the entire previous record history, since every uncorrected branch is a unitary on the conditional data with common amplitude normalization. Uniformity is at the **birth cut after the Bell gates**; it does not say the record was an independent, read-only plus bit throughout the actual gate sequence.

The correction `U P(a,b)^T U^T` restores the ideal `U psi` and leaves the coherent record in a plus state, with global branch signs included. For the native `U=CCZ`, write `f(i)=i1*i2*i3`. The correction sends an active label `i` to `i+a` with sign exponent
~~~text
a dot b + b dot i + f(i)+f(i+a).
~~~
Expand the last term:
~~~text
a1*i2*i3+a2*i1*i3+a3*i1*i2
 + a1*a2*i3+a1*a3*i2+a2*a3*i1+a1*a2*a3 .
~~~
The corresponding controlled operation consists of actual CZ, CCZ and CNOT gates acting with the record only as a control or a diagonal phase input. All its branches on the active block are Clifford. Resource preparation uses H and CNOT on fresh wires followed by a resource-only CCZ. Bell preparation and record birth are actual H/CNOT gates; they write old data and one resource half. This is a fully unitary native gate table: no intermediate measurement, oracle, or postselection. It is the gate-teleportation primitive of [Gottesman and Chuang](https://arxiv.org/abs/quant-ph/9908010) and [Zhou, Leung and Chuang](https://arxiv.org/abs/quant-ph/0002039) specialized here with explicit real signs and record restrictions.

Every real Clifford/CCZ circuit (a universal basis via [Hadamard and Toffoli](https://arxiv.org/abs/quant-ph/0301040)) can therefore be simulated exactly by making a fresh six-bit record at each CCZ. The input/active wires of a teleported block are simply relabeled to its receiver wires. On source size `t` gates and `n` named bits, immediate corrections cost `O(t+n)` native gates and wires, with `O((t+n) log(t+n))` table bits in an ordinary indexed encoding. The physical single-bit source acceptance is unchanged. Initial resources can all be prepared before the source processing; their eventual record labels are still modified at Bell birth. Thus merely assuming uniform records that are read-only *after birth*, and conditioned Clifford corrections, includes full PromiseBQP.

Actual cross-round feedback can be included without increasing the bit complexity exponentially. Keep a Pauli frame `P(A,B)` on the current logical data instead of returning to the identity immediately. Fixed intervening Cliffords update its binary labels linearly. At the next teleportation with Pauli `P(a,b)`, the uncorrected frame before the next CCZ is exactly `P(a,b) P(A,B)` on that block, with sign `(-1)^(b dot A)`. The same conditional Clifford correction, with this full Pauli product transposed in place of `P(a,b)^T`, removes it; optionally append another known Pauli frame (e.g. the new Bell Pauli) to be corrected later. Old record bits can continue as controls and never need rewrites. Each label is specified by a binary matrix on the earlier records; computing needed parities into scratch, applying the correction, and uncomputing scratch is reversible. All signs are explicit and can be implemented by diagonal record operations. Even a straightforward dense parity-frame implementation has polynomially many gates and bits, e.g. `O(n(t+1)^2)` elementary operations before wire-name encoding. This accounts for feedback rather than assuming one provided conditional branch or an exponentially long storage table.

It does **not** compile into the earlier deterministic class. The fixed-resources/Bell stage mixes the control labels with data before their birth, and the conditional active operation is generally not Pauli on the common real Clifford body. In fact for any nonzero three-bit `a`, the derivative of `f` has a nonzero quadratic part, so the required correction is not a Pauli. This happens on 7/8 of uniform records. Even replacing it by an arbitrary choice of Pauli per branch yields average entanglement fidelity to CCZ at most `11/32`: on a nonzero shift the Walsh spectrum of the quadratic has polar rank two, giving maximum overlap magnitude `1/2` for the matching X label, and zero for a different X label. For zero shift fidelity can be one. This bound is for this Pauli-only replacement with the records forgotten, not for arbitrary coherent reuse of records or an unrelated compilation.

## 2. A whole-record bound, independent of how the record is processed

Consider the other natural workaround: execute a full-register uncorrected teleportation, keep all record coherence, and process only those records by any whole-word scheme, with at most `M` different possible data unitary corrections before a fixed rank-one test. The record computation, positive measurement effects, ancillas and correction choices may depend arbitrarily on **the whole explicit source word**, not just on local gates or on a randomly sampled syndrome. We count the allowed number or span of terminal data readouts, not the complexity of this record computation.

In the formula above let `k=n` be the data width, and allow any source unitary `U` to run on the receiver (equivalently absorb it into the entangled resource). Before corrections the *unconditional* receiver is `I/d` for every input: averaging the complete real Pauli basis conjugations twirls any state to its trace times `I/d`. Any record-only quantum instrument yields positive subnormalized states `sigma_j` on the data, with `sum_j sigma_j <= I/d` over its retained outcomes. This remains true if the whole record is processed coherently before anything is read, if it is re-encoded or compressed, or if the output of a record-only multi-step algorithm is used to select a correction. It follows from positivity and ignoring all outcomes restoring the unchanged receiver marginal. Group outcomes with the same correction if desired.

Write `Q` for the specified rank-one reader and `V_j` for the selected data unitary. The actual joint mass of selecting a retained outcome and passing the readout is
~~~text
J = sum_j tr(V_j^T Q V_j sigma_j) <= M/d .
~~~
For complex unitary corrections replace the transpose by the adjoint. More strongly, if those pulled-back rank-one readers span only a subspace of dimension `r_*`, their projections are bounded above by the common span projector, so `J<=r_*/d`. For `1<=M<=d`, the cap `M/d` can be attained for identity teleportation on zero input, by selecting `M` particular shift labels and correcting each to the zero state. The observation is not an assertion that exponentially many different corrections require exponential *address bits*. A suitable succinct family can index all of them. It is a bound against a polynomial-size *set of possible distinct readout choices*, an `O(log L)`-bit terminal message with no further record-data feedback, or a low-dimensional common readout span, not against arbitrary algorithms with polynomial bit-space.

For completeness there is also an exact operator-level version with no data correction. On a maximally entangled input the branch Choi vectors of `U P(a,b)` are orthonormal. For any record-only success effect `0<=E<=I`, conditional entanglement fidelity to `U` times the success probability is `E_{00,00}/d^2<=1/d^2`. No record phase erasure, even one dependent on the whole gate table, can replace the original corrections in that sense. The next subsection needs only the weaker fixed-input rank-one statement, not preservation of any other input state or of a process matrix.

## 3. The fixed-input reader is a complete unrelativized problem

For an arbitrary real explicit source `C` from zero with ordinary acceptance `p`, adjoin one zero marker bit and set
~~~text
U = (C^T tensor I) R (C tensor I),
R = flip the marker iff the source decision bit is zero.
~~~
The zero-to-zero amplitude of `U` is exactly `p`. In the standard basis all branches where the source would reject leave the marker orthogonal to zero; all other branches contribute their Born mass to the return amplitude. Consequently a rank-one all-zero return has actual probability `p^2`, giving the complete fixed-gap promise `<=1/9` versus `>=4/9`. The physical test is one bit: reversibly compute whether all output bits, including the marker, are zero into a fresh reader bit, then measure it. Its corresponding projection on the data before the reader circuit is rank one. No semantic information about the source output is assumed in writing the word. The width and table length grow only polynomially. This is a complete PromiseBQP decision task on an explicit gate table without oracles or postselection.

Apply the uncorrected whole-register teleportation at this circuit's input and execute `U` on the receiver. To preserve even the YES return probability to additive `1/9`, the conditional reader must return one with probability at least `1/3`. If the total probability of retaining a record is `s`, the above bound gives `s<=3M/2^n`, or `s<=3r_*/2^n`. An inverse-polynomial success probability with only polynomially many correction choices does not suffice when the data width is superlogarithmic in the gate-table bit length. If the record is erased without corrections, the cost is at least exponential in that width on YES instances. This does not require high-fidelity simulation of a unitary: it is the actual one-bit return for the complete rank-one family. Nor is this a ban on adding arbitrary record-dependent corrections to the data, on directly eliminating the source word, or on redesigning its physical reader. Such changes leave the tested scheme.

The two tests locate the missing part of the static-control theorem. Coherent native Bell birth coupled to the data plus cross-round data feedback can carry all the quantum computation, despite a simple distribution on the records. Trying to remove that feedback by a small set of whole-record terminal corrections can kill the actual gap. Neither result is an unrelativized class separation. [The exact finite verifier](verify_coherent_bell_record_limits.py) replays the native three-bit gadget, checks the Pauli replacement bound and frame formulas, and tests the fixed-input normalization and record-choice readout bounds.
