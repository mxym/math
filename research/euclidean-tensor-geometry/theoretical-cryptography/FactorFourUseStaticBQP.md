# Four shared phase uses suffice for static one-bit BQP completeness

The task is to distinguish whether the zero Fourier coefficient $p_{\mathbf0}$ of one terminal computational-basis bit is at least $2/3$ or at most $1/3$. The input is a nonadaptive unitary circuit with stabilizer initial state, fixed Clifford gates, and single-qubit $T_\theta=\operatorname{diag}(1,e^{i\theta})$ gates. Each label $\theta$ is independent and uniformly distributed, and all gates with that label use the same angle. The zero coefficient is ordinary averaged acceptance, **not** a postselected or normalized conditional probability.

**Theorem.** With at most **four** occurrences of each label, the task is PromiseBQP-complete under deterministic uniform polynomial-time reductions. With at most **three** occurrences it is in PromiseBPP by the exact four-angle Clifford quadrature. This is an upper and lower classification of the simulation task, not an unconditional separation between the classes. In particular a deterministic polynomial-time solution at four occurrences would imply the standard $P=BQP$ for total languages; that solution is not supplied here.

This sharpens the [large constant-multiplicity static construction](FactorBoundedAngleZeroModes.md). Four uses per label can supply mixed magic in the presence of real feed-forward [as proved separately](FactorPhaseMultiplicityMagicThresholds.md). Here the short new bridge is a two-Pauli measurement instrument made from the same four-use budget. It replaces the real feed-forward; neither global postselection nor intermediate actual measurements occur in the final circuit.

## 1. The four-phase primitive

For three computational bits $a,b,t$ with $t$ a probe, compute and uncompute parities by CNOT. Four occurrences of the same angle, with signs $+,-,-,+$, implement the phase with exponent
\[
 t-(t\mathbin\oplus a)-(t\mathbin\oplus b)
       +(t\mathbin\oplus a\mathbin\oplus b)
       =-2ab(-1)^t .
\]
A negative occurrence uses $X T_\theta X=e^{i\theta}T_\theta^{-1}$; the scalar is irrelevant. In operator form this is $\exp(-2i\theta P_1\otimes Z_t)$, where $P_1$ projects onto $a=b=1$. Fixed Clifford conjugations allow $a,b$ to denote the eigenvalue bits of two independent commuting signed Pauli observables. This follows by conjugating them to two separate $Z$ operators. The cases used below are one classical record and one nontrivial data Pauli on disjoint wires. Write $P_0=I-P_1$.

Initialize the probe in $|+\rangle$, then apply the primitive followed by $H$ on the probe. The exact channel averaged over $\theta$ satisfies, for any input $\sigma$ including a reference,
\[
 \sigma\longmapsto
     P_0\sigma P_0\otimes|0\rangle\langle0|
       + P_1\sigma P_1\otimes I_t/2.                    \tag{1}
\]
Indeed the off-block terms average to zero by the phases $\exp(\pm2i\theta)$, and the two probe coherences in the second block average to zero by $\exp(\pm4i\theta)$. No matrix within either input block changes. All tensor products with a reference carry its identity. Independent blocks can therefore obtain fresh, independent fair probe bits in the $P_1$ sector, and only zeroes in the $P_0$ sector; the first block already removes exactly the inter-sector coherence of a Lüders measurement.

For classical $a,b$ this also gives a static randomized AND into a fresh classical register: zero is exact if $ab=0$, and if $ab=1$ the result is a fair bit. Inputs are preserved on every computational basis assignment. We use this elementary gate in two different ways below.

## 2. Reliable classical logic and a flagged measurement

Let $B(x,y)$ denote one fresh copy of the randomized AND, and use exact XOR, copies of classical registers, and NOT by Clifford gates. To compute the AND of two classical inputs, generate two independent raw copies $x,y$ of the output and combine as
\[
 x\oplus y\oplus B(x,y).
\]
If the correct bit is zero the result is zero. If it is one, this result is one whenever exactly one raw bit is one, and with probability $1/2$ when both are one. Its success probability is $5/8$.

An approximate majority on three independent candidate bits is
\[
 M(x,y,z)=x\oplus B(x\oplus y,x\oplus z).
\]
It outputs the common value on unanimous inputs. If $x$ is already a majority value it outputs $x$ exactly. If $x$ is the minority it chooses the majority with probability $1/2$. Thus iid candidates whose probability of being one is $p$ are transformed to probability
\[
 F(p)= p+\tfrac12p(1-p)(2p-1).
\]
This also gives the same update for probability of being correct, by complement symmetry. For $p\ge5/8$, $1-F(p)\le(59/64)(1-p)$. Iterating independent triples to depth $O(\log(1/\delta))$ therefore gives error $\delta$ using $\operatorname{poly}(1/\delta)$ blocks. The constructions never change the original classical input registers. Controlling the error of each AND in a polynomial-size Boolean circuit by $\delta$ simulates that circuit with error at most the number of gates times $\delta$, uniformly for every assignment and every system correlated with its classical registers.

The same two-probe combiner and majority tree applied to (1) approximate the two-outcome measurement of $(P_0,P_1)$: the physical input is projected into the correct blocks exactly, and the reported new classical bit is wrong with conditional probability at most $\delta$ in block $P_1$, never in block $P_0$. This is a statement about the **joint** quantum data and new record. The trace-norm difference from the ideal measurement channel is at most $2\delta$ on any joint state with a reference, since only the label of a positive subnormalized block can be wrong. Unused probes and classical work are never used again.

In particular take $a$ to be a classical selector and $b$ to be the negative-eigenvalue bit of any signed data Pauli $B$. For selector zero, (1) acts as identity on the data and reports zero. For selector one it measures $B$ in the Lüders sense and reports the negative outcome, with error as above. The comparison is on states block-diagonal in the selector, as is appropriate for a genuine classical feed-forward record. If needed one can make any designated record classical by averaging a single fresh $T_\theta$ on it, which exactly dephases that bit. All visible records here can be taken to be classical.

## 3. Turning classical choice of a Clifford into static flagged Pauli measurements

A conditional *unitary* must not be replaced by a measurement of its quantum control. We instead use ordinary Bell teleportation with an outcome-dependent choice of the measured Pauli basis.

For a known Clifford $C$ on $k=1$ or $2$ specified data wires $D$, let $A_i,B_i$ be fixed maximally entangled pairs. The desired output will always be on the same new wires $B_i$, whichever action is selected. If the classical selector is zero, measure the standard Bell observables $Z_{D_i}Z_{A_i}$ and $X_{D_i}X_{A_i}$. If it is one, measure the same observables conjugated by $C$ on $D$ in the form
\[
 (C^\dagger Z_{D_i}C)Z_{A_i},\qquad
 (C^\dagger X_{D_i}C)X_{A_i}.
\]
In both cases these are a commuting family. The second choice is mathematically first applying $C$ to $D$ and then doing the ordinary Bell measurement; this follows by conjugating the projectors. For either choice, the output on $B_i$ is the desired $I$ or $C$ applied to the data, followed by the ordinary Pauli determined by the recorded eigenvalues. This teleportation identity is channel-level, including a reference.

Implement both lists of measurements in a fixed order, using the selector and its complement with the preceding flagged construction. The inactive list does not measure anything on the data and emits zero records. XOR corresponding records, and then perform the ordinary Pauli corrections on $B$ with single classical controls, which are exact Clifford gates (CNOT and CZ suffice). No controlled $C$ or controlled-SWAP appears as a physical gate. The logical-to-physical wire map advances to the fixed new locations regardless of the branch. Old data and Bell halves remain unused. Replacing the exact measurement records by the approximate records costs at most $4k\delta$ in trace norm, by composing the $2k$ active instruments; counting both lists would give the harmless upper bound $8k\delta$.

These pieces implement arbitrary classical control of Clifford circuits and Pauli measurements with fixed schedules. For clarity, a polynomial-time adaptive algorithm of bounded duration on a polynomial register can first use just a fixed elementary Clifford alphabet and one-qubit Pauli measurements, preparations, and classical Boolean logic. A longer Pauli observable can also be measured directly by the preceding conjugation. At each time step the selector for each possible elementary operation and address is a Boolean function computed by the updated classical controller. There are polynomially many choices for one or two wire addresses. Execute every possible choice with its indicator, exactly one active in the ideal calculation. Append fixed fresh slots for initialization/reset/discard; a branch-dependent reset can instead use a conditional SWAP with a fresh slot, itself a two-wire Clifford handled above, and the discarded slot can remain unused. This is polynomial program unrolling over *steps and addresses*, not over exponentially many histories. The classical output decision is a designated computational register, computed in the same way.

## 4. Uniform polynomial reduction and preserved decision gap

The one genuine nonstabilizer resource in the adaptive calculation is prepared ahead of time from independent groups of four copies of $(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2$. In each group, measure $X,X,Y$ on three copies and mark the branch of three positive outcomes. As calculated in the linked magic threshold note, success has probability $3/16$ and the fourth copy conditional on success has Bloch vector $(2/3,5/12,0)$. Phases are never used again in these groups; every later decision depends only on the record. Reserve a polynomial supply of candidate groups and allow an explicit abort bit. Outcome-dependent magic distillation and injection can use only Clifford gates, Pauli measurements, and a classical controller.

For an explicit worst-case polynomial budget, rotate the last state to have nonzero $X,Z$ coordinates and twirl by $H$, giving the common coordinate $t=13/24>1/2$. The Steane-code protocol in Reichardt's 2005 paper gives, on successful syndrome, the coordinate map and success probability
\[
 G(t)=\frac{t^3(7+8t^4)}{1+14t^4},\qquad
 s(t)=\frac{1+14t^4}{64}\ge1/64 .
\]
This starts from a fixed constant. On $(1/2,1/\sqrt2)$ the difference $G(t)-t$ is positive because, with $y=t^2$, its sign is that of $(2y-1)(4y-1)(y-1)$. Valid Bloch vectors give $G(t)\le1/\sqrt2$; there is no internal fixed point. The derivative at the limit is $7/9$, so $O(\log(1/\nu))$ successful levels suffice for trace-norm error $\nu$, with constant overhead in the starting levels independent of the input and requested precision. Recursively preparing seven independent lower-level successes and retrying the fixed syndrome needs at most a constant factor per level in expected work. This is $\operatorname{poly}(1/\nu)$, including the constant success-probability initial trials. Choose precision inverse polynomial in the source size. Bound total duration by a sufficiently large polynomial multiple of the expectation and abort beyond it; Markov's inequality makes the abort probability a fixed small constant. The accepted H-state target is Clifford-equivalent to $(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$. Its usual injection uses a CNOT from data to ancilla, a Pauli measurement and a conditional $S$ correction, and unitary-channel error at most the ancilla's trace-norm error. An inverse $T$ can be obtained by Clifford conjugation up to phase. This establishes uniform polynomial adaptive simulation from the four-copy resources, not a computation conditioned on a rare global event.

For the classical compiler, amplify the original bounded-error quantum computation to error at most $1/100$. Set the distillation precision and duration budget so their total acceptance error is at most $1/20$. Unroll the ideal adaptive calculation as in §3; call the resulting polynomial count of classical, measurement, and teleportation primitives $N$. Use the independent-angle realizations with precision $\delta=1/(1000(N+1))$ (or absorb a fixed factor in $N$). Each is within $O(\delta)$ of its ideal operation on the appropriate classical-record states, and $N$ steps have total error at most $1/20$. One can apply the usual telescoping trace-norm bound: every ideal intermediate record is classical, every stage is a channel and hence contractive, and the local error comparison includes all relevant reference registers. The compiler needs polynomial gates since each primitive uses $\operatorname{poly}(1/\delta)$ fresh labels. These constants leave acceptance in the promised gap. A deliberate abort is an ordinary recorded computation result, not postselection.

All Clifford gates and repetitions of $T_\theta$ are in a deterministic sequence. Each unitary block gets independent fresh labels, and each label is used at most four times. Previous work can be left unused to the end; all intermediate channels were proofs about uniform averaging and reduced states, not instructions to actually measure. Independence implies that the iterated averages are precisely the zero Fourier coefficient of the full unitary circuit. There is just one final measured bit.

## 5. Upper bounds and attribution

For any fixed label of multiplicity $K$, the true probabilities of a single bit have trigonometric degree at most $K$ in that label, since each branch amplitude is a polynomial of degree at most $K$ in $e^{i\theta}$. At $K=4$, the independent eight-point quadrature is exact: choosing $T^j$ with $j$ a uniformly sampled three-bit value implements each grid substitution. This is a uniform bounded-error quantum procedure under the specified promise. At $K\le3$ use the independent four-point Clifford grid; the analogous algorithm uses only a randomized classical stabilizer simulation. No deterministic upper bound for all four-use circuits, and no class separation, is claimed.

- Reichardt, [Improved magic states distillation for quantum universality](https://arxiv.org/abs/quant-ph/0411036), §II, supplies the Steane update and successful-syndrome probability. [Quantum universality by state distillation](https://arxiv.org/abs/quant-ph/0608085), Theorem 2, gives the two-coordinate threshold as a general sufficient condition.
- Bell teleportation as a computational primitive predates this note; see Gottesman–Chuang [Quantum Teleportation is a Universal Computational Primitive](https://arxiv.org/abs/quant-ph/9908010) and Leung [Two-qubit Projective Measurements are Universal for Quantum Computation](https://arxiv.org/abs/quant-ph/0111122). Here the resource is the flagged Lüders instrument and its reliable static records in the shared-angle model, not teleportation per se.
- Aaronson–Gottesman [Improved Simulation of Stabilizer Circuits](https://arxiv.org/abs/quant-ph/0406196) supplies the grid simulation. The relative occurrence bound is on single-qubit phase gates as specified here, not on a generic projective-measurement oracle.

Run `python3 verify_factor_four_use_static_bqp.py` for exact checks of the signed phase polynomial, the full flagged-instrument matrix elements, the reliable Boolean gate rules, rotated Bell measurements, and the Steane recurrence. These finite checks supplement the channel and complexity arguments.
