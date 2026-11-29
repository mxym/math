# BQP computations with exactly maximally mixed local views at every protected step

A local view here is a reduced density matrix of simultaneously visible wire slots, not a string of outcomes from an intervening observer. This note gives a uniform construction at the usual constant decision gap. The local views can be trivial at every individual gate and measurement, including raw measurement records, while a collective classical readout computes the original quantum decision. This is not a complexity lower bound on algorithms with the full gate description.

## 1. Statement and model

A visible slot is either a physical qubit or a raw measurement bit represented by a diagonal qubit. A raw computational-basis measurement replaces its measured qubit by a bit in the same slot; it does not leave a second, duplicate copy in the visible system. We do not count an external classical controller's temporary memory as a slot. Its processing, including all feedback and the final decoder, is uniform deterministic polynomial time. The end of the timeline is *before* outputting the decoded bit. Resource preparation is explicitly polynomial time but precedes the protected timeline.

**Theorem.** Fix \(0<\delta<1\). There is a uniform polynomial-overhead compilation of arbitrary \(H,T,\mathrm{CNOT}\) decision circuits into a resource preparation followed by a protected circuit. The protected circuit uses only at most two-qubit Clifford gates, single-qubit computational-basis measurements, and the classical controller. If \(W\) is its total number of visible slots, then after preparation and after every individual gate or measurement of the protected circuit, the joint, unconditional reduced state on any at most \(\lfloor W^{1-\delta}\rfloor\) visible slots is the maximally mixed state. This includes every subset using both raw bits from prior steps and live quantum wires, and the time immediately after the final physical measurements. Decoding those final bits preserves the original acceptance probability exactly. The corresponding restricted encoded promise decision is therefore PromiseBQP-complete, with the standard bounded decision gap.

Neither adaptive interventions by an observer at a sequence of different times nor privacy against the full classical controller is part of the statement. There is no postselection, unknown advice state, assumption about cryptography, or use of an oracle. The claimed equality of reduced states refers to the specified ideal gates.

## 2. A pure-distance binary code, with a real encoder

Take \(K=\mathbb F_q\) for \(q=2^a\geq 4\), evaluated at all \(q\) field elements. The degree-\(<q/2\) evaluation space is self-dual for the field dot product: the sum over the field of any monomial of degree at most \(q-2\) is zero (the constant case uses the characteristic). Products of two evaluated polynomials in the space have degree at most \(q-2\), and the dimension is \(q/2\).

On the \(q-1\) nonzero evaluation points let \(D\) be the puncturing of this space and let \(C\) be its shortening at zero. Thus \(C\subset D=C^\perp\): orthogonality follows from the self-dual full space and the two dimensions add to \(q-1\). Here \(C\) consists of evaluations of polynomials with zero constant term. Every nonzero vector of \(D\) has at least \(d=q/2\) nonzero field coordinates by the root bound.

Use a field basis over \(\mathbb F_2\) to expand the \(X\) coordinates and its trace-dual basis to expand the \(Z\) coordinates. Write \(C_X,C_Z,D_X,D_Z\) for the expanded spaces, all of length \(N=a(q-1)\) in bits. Trace duality and field linearity give
\[
 C_X^\perp=D_Z,\qquad C_Z^\perp=D_X .
\]
For instance, binary orthogonality to \(C_X\) is orthogonality under the trace to all multiples of every \(C\) word, hence field orthogonality. With \(X(C_X),Z(C_Z)\) as binary CSS stabilizers, the normalizer's Pauli labels are \(D_X\times D_Z\). Every nonzero normalizer label has physical Pauli support at least \(d\), since every nonzero expanded field coordinate contributes at least one bit. This is the *pure* distance bound, including the stabilizer itself.

The code encodes \(a\) qubits: \(D/C\) is the constant-term field coordinate. Its real isometric encoder can be taken to be
\[
 E|u\rangle=|C|^{-1/2}\sum_{c\in C}|\operatorname{exp}_X(c+u\mathbf 1)\rangle,\qquad u\in K .
\]
These disjoint coset superpositions satisfy the specified stabilizers and have the required dimension. The encoder is a uniform Clifford: extend \(X\)-expanded basis words of \(C\) and of constant words to a binary basis, prepare the \(C\) ancillas with Hadamards, and implement the basis map by a CNOT network. A finite-field representation is constructible deterministically in time polynomial in \(q\), even by trying the \(O(q)\) monic polynomials of degree \(a\) and testing irreducibility. All other preprocessing is linear algebra in the displayed coordinates. A designated logical data qubit may be carried with the other \(a-1\) qubits initialized as spectators. Logical Paulis have physical Pauli representatives, computable by binary linear algebra (or by transporting them with the real encoder).

Two useful consequences are as follows.

* If a possibly entangled state is supported in a product of such code blocks, then every subsystem using fewer than \(d\) physical qubits **in each block** is maximally mixed. Indeed, a nonidentity Pauli on that subsystem has some nontrivial block restriction of weight \(<d\); conjugation by an anticommuting stabilizer changes its sign, making its expectation zero.
* A uniformly random \(D_X\times D_Z\) label, interpreted as a two-bit record per physical coordinate, has all fewer-than-\(d\)-bit marginals uniform. Its binary-dual space is \(C_Z\times C_X\), whose nonzero words have Hamming weight at least \(d\). A failure of surjectivity of a small coordinate projection would exhibit a dual word supported on those coordinates.

## 3. Physical Bell teleportation and feedback

For a target logical unitary \(U\) on a fixed number of data blocks, prepare its encoded Choi resource. For one block it is
\[
 2^{-a/2}\sum_{u\in\mathbb F_2^a} E|u\rangle\otimes EU|u\rangle .
\]
Use tensor products of the input encoders for two or more blocks. In the construction each logical \(U\) acts on one or two designated qubits, leaving spectators alone. Its resource is prepared by ordinary small logical gates and the encoders. The left encoder is real, as used in the contraction below.

Bell-measure each incoming block against the left resource block, physical coordinate by physical coordinate, each pair using a CNOT, a Hadamard and two single-qubit computational measurements. For a physical Pauli label \(P=X^xZ^z\), contraction by the corresponding normalized physical Bell bra gives the unnormalized vector on the right
\[
 2^{-(N+a)/2} EU(E^{\mathsf T}PE)|\psi\rangle
\]
up to the choice of an irrelevant Bell phase. This follows by expanding the physical Bell bra and the logical Choi sum; the formula holds with identity tensored on any external registers. If \(P\) is outside the normalizer the compression is zero, by anticommutation with a stabilizer. Otherwise \(E^{\mathsf T}PE\) is a logical Pauli \(L_P\) up to phase, and the conditional right state is \(EU L_P|\psi\rangle\). Thus the raw physical labels are exactly uniform on the normalizer, no matter the input, the target \(U\), or entanglement outside the teleportation. The normalizer has size \(2^{N+a}\), consistent with the outcome norm. Multiple input blocks give the product uniform law on their labels: compression by their product is zero if any one misses its normalizer, and a logical Pauli unitary otherwise. There is no rejection or conditioning on a rare event in the computation.

If \(U\) is Clifford, undo \(U L_P U^\dagger\) using a product of physical one-qubit Paulis. For a logical \(T\) on one designated qubit the correction \(T L_P^\dagger T^\dagger\) is Clifford. Up to phase it is \(S^b L_P^\dagger\), where \(b\) is the \(X\) label on that qubit: \(TXT^\dagger\) is proportional to \(SX\), and \(T\) commutes with \(Z\). Apply the Pauli first; then teleport through \(S^b\in\{I,S\}\) in a second round, which needs only Pauli correction. Both Choi resources can be prepared before the protected stage. For a fixed layout and fixed number of slots, the controller can route the selected pair into the same scheduled roles by pairwise transversal SWAPs between corresponding physical coordinates, leaving the unchosen blocks untouched afterwards. The SWAPs can also be implemented with their usual two-wire Clifford decomposition. Any variable Pauli correction can use a fixed schedule padded by identities. Control is computed only from already completed Bell batches. These actions exactly implement the original logical gates, not a randomized variant.

## 4. From whole batches to every atomic operation

At a completed teleportation and after each following completed block correction or routing operation, the following invariant holds.

1. The joint list of completed raw Bell records has uniform marginal on any collection of fewer than \(d\) of its bits.
2. Conditional on the full completed record, all unconsumed blocks (data and remaining resources) are supported in their product codes.

The initial case holds by preparation. The Bell contraction proves the second property before any Pauli correction and shows that the newly completed record has the same product-normalizer distribution for every old record. The second bullet of §2 and independence from the old record prove property 1 after concatenation. Completed Pauli correction acts by logical Pauli, and completed routing permutes entire blocks, so both preserve the invariant.

Within any block operation of the construction, work in disjoint *tiles*: an individual physical coordinate in a single block or the paired coordinates of two blocks. Each tile contains at most one physical qubit of each block. There is no coupling across tiles in a single Bell batch, Pauli correction, or routing operation. Conditional on the pre-batch completed record, at any prefix of the individual operations the action is a tensor product of incomplete tile channels. Physical measurements in a tile replace the measured wires by raw classical slots, equivalently dephase in the measurement basis with the same binary dimension. All tile channels, including incomplete ones, are unital on their tile spaces. The choice of a routing or feedback channel is fixed once the pre-batch record is fixed.

Take any collection of fewer than \(d\) visible slots. Any live or newly measured slot in the collection touches one tile. Pulling all such slots back to their entire tiles before the batch uses at most one coordinate of any particular block per touched tile, thus fewer than \(d\) coordinates per block. Their joint pre-batch marginal, conditional on the full pre-batch record, is exactly the maximally mixed state by the first bullet of §2. Acting on these entire tiles by the relevant incomplete unital channels preserves identity, and tracing to the selected outputs preserves their normalized identity. The selected old recorded bits already have uniform marginal by the induction invariant. Since the selected other outputs are maximally mixed for each full old record, the joint marginal with those recorded bits is a tensor product of identities. This proves the assertion at every atomic prefix, not just at complete layer boundaries. Keeping a duplicate of a measured wire, or exposing the controller's scratch bits, would not be justified by this argument.

For the final readout, measure the full physical computational word of the designated output block. Up to the external decoder, this is another partial or completed product of unital one-coordinate channels, so the same view proof holds, even though the full final word is not an independent Bell record. Each coset \(c+u\mathbf 1\) reveals the logical \(u\) under an explicit binary linear map on the \(D_X\) subspace. The chosen coordinate of \(u\) yields the original decision bit with its exact probability. Other output/control wires need not be disclosed or duplicated.

## 5. Overhead and interpretation

Let \(s\) bound the original gate count plus input width. There are \(O(s)\) blocks in total if all resources, including unchosen ones, and all records are retained. A consumed physical wire becomes a record slot in place. Hence \(W=O(s\,a q)\). Choose \(q\) as a power of two of order \(s^c\), with fixed \(c>(1-\delta)/\delta\). For all sufficiently large \(s\),
\[
 d-1=q/2-1\ \ge\ W^{1-\delta}.
\]
Any bounded number of smaller sizes can be handled by enlarging \(q\). Resource generation, logical Pauli selection, and all gates and measurements have polynomial bit-time descriptions. In particular a uniform ordinary BQP procedure can perform the preparation and protected stage, and a many-one compilation of an arbitrary bounded-gap circuit gives the opposite hardness direction.

The user of the local marginal data gains no distinguishing information even if given the whole table for each clock time. This can also be seen with the same protected logical gate schedule and two encoded inputs giving different decoded outputs. This information statement does not exclude algorithms using the full circuit, resource structure, higher-order information or nonlocal contractions. The hidden correlation is not a relativizing oracle separation and does not decide \(P\) versus \(BQP\). Uniformity cannot include a raw product-state preparation prefix or the final one-bit answer, and the assertion does not imply fault tolerance under arbitrary errors or indistinguishability for time-separated interventions.

The standard-library checker independently enumerates two small expanded CSS codes. It compresses all 4096 physical Paulis using the actual codeword superpositions in the shortest instance; checks nonzero amplitudes and logical byproducts; checks 256 two-round \(T\) correction identities modulo 8; and in the next size checks all 12383 raw transcript projections of size up to three and 61915 Pauli pullbacks across different partial Bell prefixes. The large-distance and uniformity claims rely on the proofs, not on extrapolation from the checker.

### Prior ingredients

- Gottesman and Chuang, [Quantum teleportation is a universal computational primitive](https://arxiv.org/abs/quant-ph/9908010), establish gate teleportation and teleportation-based logical feedback. These primitives are used as known.
- Grassl, Geiselmann and Beth, [Quantum Reed-Solomon codes](https://arxiv.org/abs/quant-ph/9910059), develop the code family; the field evaluation and binary-expansion facts required here are proved above.
- Shi et al., [\(k\)-uniform states and quantum information masking](https://arxiv.org/abs/2009.12497), study the code/masking connections for individual states. The invariant considered here includes individual physical prefixes and simultaneous raw-record and quantum marginals in a uniform universal decision compilation. It is stronger in time and visibility than a claim only about the final encoded measurement sample.
- Eastin and Knill, [Restrictions on transversal encoded quantum gate sets](https://arxiv.org/abs/0811.4262), concern transversal gate sets in a fixed code. Consuming resource blocks, measurement and feedback are essential distinctions in this construction.
