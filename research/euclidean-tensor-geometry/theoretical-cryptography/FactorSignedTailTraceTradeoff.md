# A sharp clean-input tradeoff for normalized probes of signed Pauli tails

**Tested bridge.** Can the pure-input signed coefficient sum of a full low-\(\ell_1\) trajectory be converted into a constant-gap normalized Pauli trace, or a readout with logarithmically many clean qubits, by composing a polynomial number of whole-word probes of the circuit or its Heisenberg observables? For this specific rewrite, **no**. The following pair of explicit Clifford+\(T\) gate tables has a known polynomial Pauli \(\ell_1\) bound at every real primitive. Its physical pure-input biases are opposite despite identical heavy coefficients and individually tiny signed tails. The resource needed to see the difference by this type of probe has a matching exponential-size tradeoff.

The two gate tables are explicit and can be distinguished by inspecting their primitive words. This is a restriction on the proposed **normalized-probe identity**, not on algorithms that use that internal structure. No oracle separation, PromiseBQP hardness of the full low-norm promise, or lower bound on general deterministic simulation is asserted.

## 1. Actual full trajectories carrying a hidden signed tail

On \(m\) control bits and target \(t\), let \(F_0\) flip \(t\) just when the control word is \(0^m\), and let \(F_1\) flip it just when the word is \(e_1=(1,0,\ldots,0)\). These represent exact native gate tables on extra dirty scratch and one dummy, tensor identity on all those extras. For alignment of **every** primitive cut use the same dirty-scratch compilation of \(F_0\), wrapped by \(X_{\rm dummy}\) at both ends in word 0 and by \(X_1\) at both ends in word 1. Both end wraps commute with the final \(Z_t\) on the output side. Thus the two true Heisenberg trajectories \(O_{b,j}\) agree until the last backward primitive; at that cut,
\[
   O_{b,T}=Z_t(I-2|x_b\rangle\langle x_b|),\qquad x_0=0^m,\quad x_1=e_1 .
\]
The physical input is all zero. Hence \(\beta_b=\langle0|O_{b,T}|0\rangle\) is \(-1\) for \(b=0\) and \(+1\) for \(b=1\). In the Pauli coefficient convention,
\[
       O_{b,T}=(1-2^{1-m})Z_t
           -2^{1-m}\!\sum_{\varnothing\ne S\subseteq[m]}
                    (-1)^{\sum_{i\in S}(x_b)_i}\,Z_t Z^S.          \tag{1}
\]
The heavy term is identical. All other individual coefficients have absolute value \(2^{1-m}\), but their signed contribution to the specified input is different by two.

For completeness the [balanced dirty-scratch word](FactorCriticalPauliL1.md) for an \(m\)-controlled flip is exact on **all** scratch values. Split the control conjunction into \(f,g\) and borrow \(d\): in chronological order use \(X_d^f, X_t^{dg}, X_d^f, X_t^{dg}\). The bit \(d\) is restored and the target adds \(fg\). Recursing with groups chosen so the child control number minus one is at most the ceiling of half its parent's gives \(O(\log m)\) depth, \(O(\log m)\) reusable dirty bits and polynomial leaf count. Leaves have at most two controls and are exactly compiled in Clifford+\(T\); initial complements implement a zero-control pattern. For depth \(D_0=\lceil\log_2(m-1)\rceil\), a physical suffix starts in at most one partial leaf and then has at most \(3D_0+1\) complete controlled-flip subwords, apart from the end complements and wraps. A complete controlled flip itself has Pauli norm at most three because it equals \(I-2\Pi\), where \(\Pi\) is the tensor projector on its fixed controls and the target minus state, with Pauli norm one. By submultiplicativity, its adjoint \(1\)-to-\(1\) Pauli norm is at most nine. A partial native leaf contributes at most \(64\) by its support on at most three qubits. Complements and wraps are Clifford isometries. Thus \(64\cdot9^{3D_0+1}\) is a known polynomial upper bound for the actual Pauli \(\ell_1\) at **each** primitive of both lists. This is not a bound only after abstract high-arity macros.

## 2. The dimension-normalization obstruction

Define \(\|A\|_{1,\rm av}=D^{-1}\operatorname{Tr}|A|\) on dimension \(D\); this is **not** Pauli coefficient \(\ell_1\). The unitary difference \(F_0-F_1\) has two exceptional control blocks, each with the singular value \(2\) once (the matrix is \(X-I\) or \(I-X\)). Thus
\[
  \|F_0-F_1\|_{1,\rm av}=2^{1-m},\qquad
  \|O_{0,j}-O_{1,j}\|_{1,\rm av}
     =\begin{cases}0&j<T,\\2^{2-m}&j=T.\end{cases}                \tag{2}
\]
Identity extension to arbitrary-size extra registers leaves these norms unchanged. The second value follows from two changed control projectors and both target labels.

Consider a unitary probe word \(W_b\) with \(q\) slots for calls to the full \(F_b\), to any aligned cut \(O_{b,j}\), or adjoints or coherent controls of these, on named registers. All intermediate known gates, cut choices within a fixed word, extra states and wiring apart from these slots are identical in the two cases. They can be arbitrary, not only Cliffords. The controlled version reduces the normalized trace difference by the fraction of the active control subspace, so does not enlarge it. Adjoints preserve it. Telescoping the product and using the unitary invariance of trace norm gives
\[
                     \|W_0-W_1\|_{1,\rm av}\le4q\,2^{-m}.        \tag{3}
\]
If the probe is a normalized trace \(\tau(AW_b)\), the difference in values is at most \(4\|A\|_\infty q\,2^{-m}\). This includes a normalized Pauli coefficient of a conjugated observable when the probe word is written out as the forward and backward calls; all such uses are counted. A polynomially conditioned combination of polynomially many such probes cannot have a constant distinguishing margin. More generally, when only additive inverse-polynomial-accuracy guarantees are supplied for the probes, the same values (e.g. midpoints) can be given in both cases, also along an adaptively chosen sequence with the same previous replies. This limitation is about the information in those numerical guarantees, not the internal execution of a coefficient estimator on the explicit gate table.

For a physical probe with initial density \(\rho\) and a measurement effect \(0\le E\le I\), set \(k=\log_2(D\|\rho\|_\infty)\). In particular \(k\) ordinary clean qubits and all other qubits maximally mixed have this value. Write \(\tau_b=W_b\rho W_b^\dagger\). By another telescope, \(\|\tau_0-\tau_1\|_1\le2\|\rho\|_\infty\|W_0-W_1\|_1\). Since the difference is traceless, the event probability separation is at most half this trace norm. With (3),
\[
       |\operatorname{Tr}(E\tau_0)-\operatorname{Tr}(E\tau_1)|
                                      \le 4q\,2^{k-m}.            \tag{4}
\]
A constant distinguishing gap thus requires \(q\,2^k=\Omega(2^m)\). The same bound applies to the total variation of a sequence of such independent shots with the same clean-qubit cap, controlled adaptively by previous classical messages, if \(q\) counts their total calls: telescope the conditional laws at each common history. This is a fixed-entropy unitary model within each shot, not a model that supplies free new purity or an unbounded number of resets midshot. Conditioning at the end on an event of probability at least \(u>0\) in both cases can increase (4) by at most \(2/u\), using the elementary conditional-probability ratio bound. Inverse-polynomial-probability postselection does not bridge the exponential scale.

For physical probes the same bound survives arbitrary common **unital channels** placed between the unitary calls: in a per-call hybrid the shared pre-call state still obeys \(\rho_{\rm pre}\le(2^k/D)I\), and subsequent channels contract trace distance. More generally, if a common intermediate channel \(\Phi_\ell\) obeys \(\Phi_\ell(I)\le c_\ell I\) on the fixed-size register, the \(q\) in (4) is replaced by \(\sum_{j=1}^q\prod_{\ell<j}c_\ell\), taking the product over channels before the \(j\)-th call. This follows by positivity on the inequality for the pre-call density. A fresh single-qubit reset can have \(c_\ell=2\); it is not a free resource in the fixed-purity result.

The result applies even if the interleaved probe circuits are not themselves low Pauli norm. Thus keeping those circuits inside the [constructive heavy-coefficient algorithm](FactorCriticalSoftThreshold.md) would not fix the scale loss. A positive bridge by that algorithm needs information beyond normalized bulk probes of whole words or aligned-cut operators with a common scaffold.

## 3. Matching sweep and scope

For \(1\le k\le m\), prepare the target clean zero and \(k-1\) controls **other than bit 1** clean zero. Keep bit 1 and the remaining \(m-k\) other controls maximally mixed. Sweep all xor masks of those \(m-k\) mixed other controls, calling \(F_b\) once at each mask and undoing the mask. In each computational component of the mixture, exactly one mask makes all the other controls zero. The target is flipped exactly when the unchanged bit 1 is \(b\). Taking the parity of target and bit 1 distinguishes \(b=0\) from \(b=1\) deterministically, with \(q=2^{m-k}\) calls and the stated \(k\) clean bits. For all bits initially clean, a single ordinary call suffices. This matches (4) up to a constant factor on the entire intermediate range.

So the loss has a sharp origin: each whole-word call acts differently on only a \(2^{-m}\) fraction of the dimension, and the initial-state eigenvalue budget limits how much the probe can weight that fraction. Equation (1) can still deliver unit signed bias on the chosen rank-one input. This does not exclude an explicit classical rewrite that **uses** the predicate for the exceptional control subspace or more general internal gate identities. A compiler permitted to inspect the changing wrapper \(X\)'s can certainly beat the tradeoff on this pair; it is not within the common-scaffold assumption. No general lower bound or simulation algorithm for the true full \(\operatorname{poly}(\ell_1)\) trajectory promise follows.

**Relation to prior work.** The low-rank normalized-trace hybrid is the same sensitivity mechanism used in [Shao's DQC1 query polynomial method](https://arxiv.org/abs/2611.26231), whose Section 2 already discusses the clean-qubit factor. The application here is to the simultaneous promises on explicit gate tables: both words have genuine all-cut polynomial coefficient norm, all their aligned cut observables may be used as slots, the physical sign difference comes entirely from exponentially tiny coefficients, and the sweep gives the matching tradeoff for this pair. We do not claim the query hybrid or general DQC1 sensitivity as new.

The exact regression checks the actual signed coefficients, normalized ranks, coherent control, and the matching mixed-input sweep on the explicit small gates.
