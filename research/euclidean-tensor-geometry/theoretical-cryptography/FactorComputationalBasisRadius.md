# The pointwise computational-basis radius: P, a zero-error endpoint, and BQP hardness

For ordinary circuits one can state a precise transition for the promise of being close to **some computational basis state at each gate**. This is more restrictive than being near a product state or a stabilizer state, and the comparison basis label need not be supplied. The threshold is
\[
 \delta_b=\sin(\pi/8)=\sqrt{\tfrac12-\tfrac{\sqrt2}{4}}.
\]
Below it, deterministic recovery of the dominant basis path decides the circuit. Above it, a one-shot constant-gap quantum decision can be encoded even when all comparison labels before the last gate are known. At the precise radius there is a zero-error quantum procedure for pure unitary circuits in the exact gate model, but no claim of a deterministic lower or upper bound at equality.

## Model and statements

Start from a specified computational basis ket and list bounded-locality gates with exact matrix entries in \(\mathbb Q(i,\sqrt2)\). The output is a single computational-basis bit, promised to have probability at least \(2/3\) or at most \(1/3\) of being one. At each primitive checkpoint require some computational ket \(b_t\) with
\[
 \langle b_t|\rho_t|b_t\rangle \ \ge\ 1-\delta^2 .
 \tag{1}
\]
For pure states this is trace distance at most \(\delta\) to that ket. The deterministic statement also permits explicit trace-preserving Pauli-sum Kraus stages, and may include given Cliffords as long as prefix marginals of the channel applied to a basis ket are evaluated as below.

1. For \(\delta<\delta_b\) the promise decision is in deterministic P; all basis centers are recovered exactly.
2. For any fixed \(\delta>\delta_b\) there is a fixed finite gate set of maximum arity three for which the promise is PromiseBQP-complete, by a uniform pure unitary compilation. Before the final gate its comparison basis strings can be classically tracked independently of the unknown source answer.
3. For pure unitary circuits at \(\delta=\delta_b\), in the model where the listed gates and their inverses can be executed exactly, there is a polynomial-time quantum algorithm with three output values, accepting or rejecting correctly with probability at least \(2/3\), or returning “inconclusive” with the remaining probability and **never** giving the wrong decision. It uses only the supplied gates/inverses and a fixed exact auxiliary alphabet. In particular for usual exact finite-gate circuits this is the zero-error quantum guarantee with classical control and no approximation to a zero-probability event. It does not imply deterministic P or decide the class at that endpoint.

## 1. The deterministic side

Write \(\alpha=\arcsin\delta\), and use the Bures angle \(a(\rho,\sigma)=\arccos\sqrt{F(\rho,\sigma)}\) with squared fidelity \(F\), as in the [stabilizer center result](FactorPointwiseStabilizerRounding.md). If the preceding center \(b_{t-1}\) is known, apply the next channel to it alone, forming \(\sigma_t\). From angle contractivity and its triangle inequality,
\[
 a(\sigma_t,b_t)\le2\alpha.
\]
When \(\alpha<\pi/8\), the new center has probability \(>1/2\) in the computational measurement of \(\sigma_t\) and is the unique such label. So the previous center can be discarded and replaced by the newly recovered exact label, without accumulating any error.

For a fixed-local gate, simply examine the constant number of possible flipped strings. For a channel with explicitly listed Pauli terms on a basis input, possible flips are among those terms; add their contributions within each Kraus operator coherently, and across Kraus outcomes incoherently. If a Clifford is also given, one may track the basis image as a stabilizer ket; each Pauli term gives a stabilizer ket, and a joint computational prefix probability is the sum of exact pairwise stabilizer projector matrix elements within the Kraus branch. These are computed by affine binary quadratic Gauss sums, as in the [anchor oracle](FactorAtomicExtentTrajectoryProjection.md). Follow just prefixes of probability at least \(1/2\): there are at most two per depth, and any candidate label must survive the pruning. Exact fixed-field arithmetic therefore covers the equality case in the next section as well. Once the final center is known, its measured bit agrees with the decision: (1) puts probability at least \(1-\delta_b^2>2/3\) on that bit.

## 2. The pure-state endpoint and exact unambiguous testing

At \(\alpha=\pi/8\), the true new center has probability at least \(1/2\) in \(\sigma_t=U_t|b_{t-1}\rangle\). If just one label qualifies, choose it. In the only ambiguous case there are two labels \(k,l\), each of probability \(1/2\), and the entire predicted ket is
\[
 |\sigma\rangle=(u|k\rangle+v|l\rangle)/\sqrt2,\qquad |u|=|v|=1.
\]
Put \(c=\cos(\pi/8)\) and \(s=\sin(\pi/8)\). The actual ket at that checkpoint is, up to a global phase, **one of exactly two kets**:
\[
 \psi^k=c\,u|k\rangle+s\,v|l\rangle,\qquad
 \psi^l=s\,u|k\rangle+c\,v|l\rangle .                        \tag{2}
\]
Indeed the true ket is at angle at most \(\pi/8\) from its chosen label and from \(\sigma\), while those two kets are at angle exactly \(\pi/4\). More explicitly, if \(a=|\langle k|\psi\rangle|\ge c\), then the largest possible \(|\langle\sigma|\psi\rangle|\) is \((a+\sqrt{1-a^2})/\sqrt2\le(c+s)/\sqrt2=c\), with equality only at \(a=c\), with no other labels, and with phases aligned to \(\sigma\). The promise forces equality; exchanging \(k,l\) proves the other option. Their overlap modulus is \(2cs=1/\sqrt2\).

One can unambiguously test each option without computing or synthesizing the input-dependent phases \(u,v\). To test the possibility that the actual state is \(\psi^l\), use the vector \(\omega^k=s\,u|k\rangle-c\,v|l\rangle\), orthogonal to \(\psi^k\), and with inner product of modulus \(1/\sqrt2\) against \(\psi^l\). Here is a fixed-gate exact way to implement the test. Append a flag \(|0\rangle\), and define a unitary \(G\) that first applies the supplied \(U_t\), then applies a fixed flag rotation controlled on whether the register is \(k\) or \(l\). Choose the two rotations' flag-zero amplitudes to be \(e^{i\pi/8}s\) and \(-e^{i\pi/8}c\) respectively. They are the \(00\) matrix entries of \(iXHTH\) and \(-HTH\), respectively; here \(T=\operatorname{diag}(1,e^{i\pi/4})\). These are fixed unitaries in the same field. The two basis-label controls are reversible classical equality checks, uncomputed after the rotation. Thus the flag-zero component of \(G|b_{t-1},0\rangle\) is \(e^{i\pi/8}\omega^k/\sqrt2\).

Re-run the actual source prefix, append a fresh zero flag, apply \(G^\dagger\), and check the computational string \(b_{t-1},0\). The probability of obtaining it is zero for \(\psi^k\) and \(1/4\) for \(\psi^l\), by the overlap just computed. A success therefore identifies \(\psi^l\) without error. Interchanging \(k,l\) gives the other test. Alternate the tests with fresh executions: each pair has success probability at least \(1/4\), always with correct center, and \(O(\log T)\) pairs per ambiguity keep the total inconclusive probability below \(1/3\) by a union bound. The letters \(T\) for gate and circuit length are distinguished by context. Between ambiguities the classical path is again recovered deterministically. Each execution uses a source prefix of polynomial length and a fixed exact circuit for the test. The exact inverses and exact controlled auxiliary gates matter: replacing the test by a merely approximate gate could introduce a false outcome. The argument is for pure states and does not give unambiguous discrimination of full-rank mixed endpoint candidates.

## 3. Coherent hardness above the radius

Choose a fixed \(a\) with \(\pi/8<a<\min(\arcsin\delta,\pi/6)\) and a rational \(H\) with \(\pi/4-a<H<a\). Amplify a BQP source circuit coherently to acceptance probability \(p\) with \(|z|=|2p-1|\) close enough to one that \(H|z|>\pi/4-a\) on both promised cases. A fixed number of independent coherent copies and reversible majority suffice for this constant. No measurements are added on the work register.

Use the [shared-vacuum commutator construction](FactorCoherentNearProductBQP.md), with a change of control basis on the readout qubit \(O\). The work and flag start in \(|0_F,0^n\rangle\). The vacuum couplings are as there: \(A\) connects it to \(|1_F,0^n\rangle\); \(B=VAV^\dagger\) connects it to \(|1_F\rangle W|0^n\rangle\), with \(W=iU^\dagger(2\Pi_{\rm acc}-I)U\) applied by \(V\) on flag one. The commutator eigenvalue at the vacuum is \(2iz\). **Control all the weak couplings on \(|+\rangle_O\)**, but initialize \(O\) to the computational ket \(|0\rangle\). There is no initial \(H\) on \(O\). For the \(A\) rotation, compute the work-zero bit \(J\) and apply the primitive
\[
 I+|+\rangle\!\langle+|_O\otimes|1\rangle\!\langle1|_J
       \otimes(e^{\pm i\theta X_F}-I).
 \tag{3}
\]
Then uncompute \(J\). This is an explicit three-qubit unitary with rational coefficients for the rational half-angle used below. Treat it as one gate; synthesizing the \(X\)-basis control by surrounding it with \(H_O\)'s would fail the desired checkpoint property. For \(B\) conjugate the whole predicate rotation by \(V\), just as before. All source gates in \(V\) and \(V^\dagger\) are listed as their flag-controlled versions with maximum arity three, sharing a fixed finite set. Scratch computes only on work independent of \(O,F\).

Choose a fixed integer \(M\) large enough and \(\theta=2\arctan(1/M)\), \(L=\lfloor H M^2/4\rfloor\). The \(j\)-th closed cycle ideal action on \(O\) is \(\exp(-2ij\theta^2z|+\rangle\!\langle+|)\), since it acts only on that arm and returns the vacuum. The commutator product error is at most \(32L\theta^3=O(1/M)\). Up to global phase the ideal readout is
\[
 \cos\beta_j|0\rangle-i\sin\beta_j|1\rangle,\qquad \beta_j=j\theta^2z .
\]
Before the last basis change its distance from \(|0\rangle\) is at most \(\sin H\). Within a cycle omit the at most four small primitives (3) to track a product comparison on \(F\) and work/scratch: the flag is zero, controlled source gates are inactive, and predicate computations only move known computational bits. This reference stays within distance \(\sin H\) of a known basis label, while the omitted rotations contribute at most \(4\theta\) additional norm discrepancy. Together with the commutator error, the total is less than \(\delta\) for sufficiently large \(M\). Thus the comparison basis strings before the final gate can be tracked without knowing \(p\).

Apply \(S\) to \(O\), changing \(-i\sin\beta_L\) into real \(+\sin\beta_L\), and then the fixed real Clifford rotation of amplitude angle \(\pi/4\) (matrix \(HZ\)). The first of these preserves the preterminal distance to \(|0\rangle\). The ideal final angle is \(\pi/4+\beta_L\). Since \(L\theta^2\to H\), choose \(M\) so that
\[
 \pi/4-a<|\beta_L|<a
\]
on the source promise. If \(z>0\), the final ket lies within trace distance \(\sin a\) of basis label one; if \(z<0\), of basis label zero. The ideal output probabilities are respectively \(>\cos^2 a>3/4\) or \(<\sin^2 a<1/4\). The remaining commutator error can be chosen small enough that both the final proximity \(\delta\) and the \(2/3\)-versus-\(1/3\) gap hold. The particular value of \(M\) may depend on the fixed \(\delta\), not on the source circuit size. The controlled rotations (3) therefore belong to a fixed finite three-local alphabet. The compiler is uniform and uses only a polynomial number of gates, with one final standard measurement.

The crucial change from the previous [pure stabilizer radius](FactorPointwiseStabilizerRounding.md) is that the final dominant **basis label itself changes**, rather than a small bias around an unbiased stabilizer measurement. Here the strict boundary comes from the separation of orthogonal basis labels and the last known local basis change. [Van den Nest](https://arxiv.org/abs/1204.3107) gives weak-branch computations close to a fixed computational vacuum with a small readout probability gap; this construction instead obtains a conventional, one-shot gap while keeping all checkpoints close to a basis label, not necessarily the same label. These are statements about restricted finite circuit promises, and leave general \(P\) versus \(BQP\) unresolved.
