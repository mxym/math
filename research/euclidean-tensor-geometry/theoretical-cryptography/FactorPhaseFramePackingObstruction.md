# Exponentially small overlap with bounded-degree phase frames at a physical circuit cut

**Theorem.** Fix the following resource exponents: a constant Boolean frame degree \(d\), a logarithmic block-size constant \(b\), and a polynomial ambient-width bound \(n^A\) with \(A>1\). There is an efficiently samplable family of **polynomial-size** local circuits on \(n+O(n\log n)\) wires whose physical intermediate states, with overwhelming probability over the circuit-description seed, have overlap at most \(2^{-n/2}\operatorname{poly}(n)\) with *every* bounded-degree phase-frame product of at most \(b\log_2 N\) qubits per block, for every chosen ambient width \(n\leq N\leq n^A\). Each frame may have an arbitrary global Clifford, arbitrary affine coordinates, and a dense degree-\(d\) Boolean phase. Arbitrary stabilizer padding within that width is permitted. Polynomial absolute coefficient weight cannot repair the failure by coherent superposition.

This complements the explicit [all-Clifford small-block obstruction](FactorCliffordFrameBlocks.md): allowing any fixed-degree phase layer, like the [hybrid frames](FactorPairedCliffordPhaseFrames.md), still does not supply a general physical **state** representation for all trajectories in that width. The hard seed is selected by a probabilistic existence proof; this is not a single explicitly identified deterministic family of hard seeds, a lower bound against arbitrary recompilation, or a separation of \(P\) and \(BQP\).

The binary phase ensemble and limited-independence method are classical ingredients, e.g. [Brakerski–Shmueli's binary phase states](https://arxiv.org/abs/1906.10611). The application here is the simultaneous near-optimal overlap bound for the stated continuous/discrete hybrid representation classes with a controlled physical workspace. We use a direct signed moment bound, not an identification of the ensemble's moments with Haar moments.

## 1. Explicit seeded polynomial-size phase preparations

Use \(n\) ranging over powers of two and a deterministic binary model of \(\mathbb F_{2^n}\), for example successive quadratic extensions with a trace-one coefficient as in the earlier note. Choose \(2m\) independent field coefficient words, namely \(a_0,\ldots,a_{2m-1}\) independently uniform in \(\mathbb F_{2^n}\), with \(2m\) polynomial in \(n\) and at most \(2^n\). Define
\[
 P_a(x)=\sum_{j=0}^{2m-1} a_j x^j,\quad
 \sigma_a(x)=(-1)^{\operatorname{Tr}(P_a(x))},\quad
 |\Psi_a\rangle=2^{-n/2}\sum_x\sigma_a(x)|x\rangle.
\]
For any at most \(2m\) distinct field points, polynomial evaluation has full row rank by the Vandermonde determinant, so the field evaluations are independent uniform values. The trace is a surjective binary linear functional, and hence the signs are exactly \(2m\)-wise independent fair signs.

A deterministic compiler takes the seed as **classical circuit description** and hardwires its coefficient words into gates. It first applies Hadamard to the \(n\) data qubits. Then for each \(j\), reversibly compute \(x^j\) with field multiplications and squaring, apply the phase for the known binary linear functional \(\operatorname{Tr}(a_j\cdot)\), and uncompute. A multiplication into a fresh target register is a binary bilinear map on basis coordinates and can be implemented by Toffolis, one per contributing coordinate product. Squaring is linear. Storing repeated-squaring and multiplication intermediates needs only \(O(n\log(2m))\) scratch bits per term, reusable across all terms. Each term takes \(O(\operatorname{poly}(n)\log(2m))\) local gates; the total is polynomial in \(n\) for the fixed exponent of \(m\). At the stated cut the scratch registers are exactly clean. Thus width \(n+O(n\log n)\), and polynomial size, do not require physical registers for the whole seed. They fit \(n^A\) for any fixed \(A>1\) and sufficiently large \(n\).

One can append the inverse preparation and a designated bit readout, making the final acceptance deterministic. This places the hard-to-represent state at an ordinary cut of an allowed quantum circuit, with no postselection or exceedingly small acceptance signal. Of course this particular output is easy to compute without representing its intermediate state.

## 2. A direct signed overlap moment

Fix any one vector \(v\) of norm at most one on \(N\geq n\) qubits, independent of the seed, and write \(a_x=\overline{v(x,0^{N-n})}\) so that \(\sum|a_x|^2\leq1\). If \(Y=\langle v|\Psi_a,0\rangle\), expand
\[
 \mathbb E|Y|^{2m}=2^{-nm}\mathbb E\left|\sum_x a_x\sigma_a(x)\right|^{2m}.
\]
The sign independence implies only lists in which each index occurs an even total number of times can survive. Taking absolute values of their coefficients, every such list has at least one pairing of equal indices, and summing over all pairings overcounts nonnegative terms. Each fixed pairing has total absolute coefficient at most \((\sum_x|a_x|^2)^m\). Therefore
\[
 \mathbb E|Y|^{2m}\leq 2^{-nm}(2m-1)!!
 \leq \left(\frac{2m}{2^n}\right)^m.
\]
This works for complex \(v\) and does not require separate equality of ket and bra multiplicities as in a Haar integral.

Choose a large fixed integer \(L\) with \(m=n^L\), and set \(t=2^{-n/2}n^{(L+3)/2}\). Markov's inequality gives, for a fixed \(v\),
\[
 \Pr[|Y|\geq t]\leq(2/n^3)^m.
\]
The width proof above is independent of this choice of the exponent \(L\) except for a constant factor in the workspace scale.

## 3. Cover all small-block states in all hybrid frames

In the ambient \(N\)-qubit space, the normalized candidates are
\[
 C D_f A_0 \left(\bigotimes_{j=1}^{h} v_j\right)
\]
where \(C\) is any Clifford, \(A_0\) any affine computational permutation, \(f\) has Boolean degree at most \(d\), and each block has at most \(b\log_2 N\) qubits. Unit global phases can be ignored for an overlap magnitude; subunit norm vectors only improve the bound. The Clifford choices modulo global phase number at most \(2^{O(N^2)}\) by specifying all signed Pauli-generator images. Affine permutations contribute at most \(2^{N^2+N}\), the Boolean phase choices \(2^{O(N^d)}\), and the partitions at most \(N^N\).

For a fixed partition, use a Euclidean net of normalized complex vectors in each block with mesh \(t/(2N)\). The net size in dimension \(D\) is at most \((1+4N/t)^{2D}\) by the usual disjoint-ball volume argument on the unit sphere. Taking the product of these nets, the whole product vector's norm error is at most \(t/2\) by telescoping. Applying the frame keeps that error. Thus the log of the total net size, also summing over all integral widths \(N\leq n^A\), is
\[
 O\!\left(n^{2A}+n^{Ad}+n^A\log n+
                n^{A(1+b)}(n+\log n)\right).
\]
Here the individual local Hilbert dimensions are at most \(N^b\); constants can depend on \(A,b,d\).

Choose \(L\) larger by a fixed margin than every polynomial exponent in this expression. The union bound and Section 2 now show that the probability some net vector violates its \(t\) bound is at most \(n^{-m}\) for sufficiently large \(n\). On the complement of this event, every candidate vector at every such width has overlap at most \(3t/2\) by the net proximity. Changing the clean padding to any stabilizer padding of the same width is absorbed by a Clifford on those wires, already allowed among the candidate frames.

The exponent \(2^{-n/2}\) is near the most one can ask for uniformly over the candidate family: the candidate set already contains every computational basis vector, each having overlap magnitude \(2^{-n/2}\) on the active support. The remaining polynomial factor is explicit in \(L\).

## 4. Coherent weight, and another representation class it also excludes

If a linear combination of candidates \(\psi=\sum_i c_i v_i\) approximates \(|\Psi_a,0\rangle\) to Euclidean error \(\eta<1\), then
\[
 \sum_i |c_i|\ \geq\ \frac{2(1-\eta)}{3t}
                 = (1-\eta)\,\frac{2^{n/2}}{\operatorname{poly}(n)} .
\]
The frame and partition may differ independently in every summand. This does not bound the number of terms when their individual absolute weights may be arbitrarily huge.

The same seed construction with a possibly larger fixed \(L\) can simultaneously impose the overlap bound on the [decoded flat charts](FactorDecodedQuantumHistory.md) having constant Boolean degree and at most \(n^A\) binary parameters. A bounded-degree encoder, decoder, and phase specification have \(2^{\operatorname{poly}(n)}\) possible choices in the given widths. Even an arbitrarily long list of validation equations has only \(2^{\operatorname{poly}(n)}\) effective possibilities: it is encoded by the span of its coefficient vectors in the polynomial-size degree-bounded monomial space; the common zero set depends only on that span. Such a chart already has norm at most one by its decoded injection, and this finite class needs no additional continuous net. The moment union proof therefore covers it and the hybrid-frame products simultaneously if desired. One may likewise allow the frame phase any Boolean degree but a fixed polynomial ANF term limit \(n^B\): there are at most \(2^{O(N n^B)}\) such phase choices because each monomial is selected by an \(N\)-bit subset. This still needs a fixed sparsity exponent, not an unrestricted polynomial-size phase-description family.

All exponent choices are fixed before the seed is sampled. In particular \(A\) bounds ambient width as a polynomial **in data width**, chosen independently of the size exponent of this circuit family. We do not rule out a recompilation that changes the trajectory, a different physical observable-specific simulator, a larger ancillary exponent depending on the constructed circuit size, or an entirely different basis or representation. The high-probability family says exact physical small-block snapshots in these languages are not a universal intermediate step; it is not a complexity-class lower bound or a proof against the affirmative target.

**Checks.** Run `python3 verify_factor_phase_frame_packing.py` normally with the earlier field and phase checkers. It checks exact four-wise signs and a complex fourth moment on GF(4), five full four-position independence slices on GF(16), 3,808 reversible per-term operations including clean scratch, and a concrete cover-exponent profile. The union over all continuous block vectors is mathematical, not replaced by finite sampling.
