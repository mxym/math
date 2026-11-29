# BQP paths close to one fixed two-dimensional symmetric space

The [strict mean-excitation threshold](FactorMeanExcitationThreshold.md) can coexist with proximity not just to the whole one-excitation sector, but to an explicitly supplied **two-dimensional** space. The space is fully permutation symmetric, independent of the source's gates, and fixed throughout the actual nearest-neighbor primitive words.

## Statement

For \(N\) qubits let
\[
      \mathcal S_N=\operatorname{span}\{|0^N\rangle,\ |W_N\rangle\},
       \qquad |W_N\rangle=N^{-1/2}\sum_{j=1}^N|1_j\rangle .
\]
Fix a positive margin \(\gamma\le1/12\) and a desired proximity \(\epsilon_{\mathrm{req}}>0\), or supply them as positive rationals with polynomially bounded reciprocals in the source length. Ordinary PromiseBQP reduces uniformly in polynomial time to the following **unrelativized** class:
- all-zero initial state, two-local nearest-neighbor primitives with polynomial-bit entries in \(\mathbb Q(i,\sqrt2)\);
- one final specified \(Z\)-parity, accepted on its minus outcome at the standard \(1/3\) versus \(2/3\) thresholds;
- at every primitive before measurement the mean number of excitations is at most \(2/3+\gamma\), and every physical site's occupation is at most \(4/N\);
- at every such checkpoint the pure state is within trace distance \(\epsilon_{\mathrm{req}}\) of some state in the **same known** \(\mathcal S_N\). Consequently every pair-swap deficit is at most \(2\epsilon_{\mathrm{req}}^2\), since its antisymmetric projector annihilates this space.

In particular the sum of two fixed basis rays suffices as a pointwise comparison model even with arbitrary inverse-polynomial closeness in the source size. This is not a classical simulation result; exact confinement to \(\mathcal S_N\) instead would allow deterministic two-dimensional tracking.

## 1. A single vacuum–\(W\) readout register

Keep the amplified source work, OR scratch, and flag of the mean-excitation construction; let their joint width be \(m\). Their logical reference is always all-zero. The output register has \(q\) sites, with \(q\) a square satisfying \(q\ge16\), \(q\ge m\), and \(m/q\le\epsilon_{\mathrm{req}}^2/100\). It uses just one rail. Write \(|0\rangle_L=|0^q\rangle\), \(|1\rangle_L=|W_q\rangle\) for its two-dimensional readout code, and \(N=q+m\).

Use the [root-average selection](FactorAlmostVacuumBQP.md) for sum of \(Y\)'s as well as for sum of \(X\)'s. Conjugating each by the roots of the diagonal \(K=\sum_{i<j}n_in_j\) deletes all its edges except those between vacuum and one excitation. The two projected Hamiltonians are respectively \(\sqrt q\,Y_L\) and \(\sqrt q\,X_L\). Their small-step product formula works for an arbitrary initial comparison state in the code, not just vacuum: the same operator-norm bound holds at repetition boundaries, every diagonal constituent fixes the whole code, and the within-word non-diagonal displacement has the same bound. Thus logical \(e^{-i a X_L}\) and \(e^{-i a Y_L}\) for \(a\le\pi/2\) can be approximated by explicitly listed two-local words such that every true primitive is close to the corresponding (last whole-step) ideal code state. The ideal reference evolves along the relevant Rabi curve. With square \(q\) and rational multiples of \(\pi\), the primitive phases are efficiently evaluable algebraic numbers. The fixed-field rounding of the [two-local implementation](FactorTwoLocalExcitationThreshold.md) will be applied at the end.

Use \(e^{-i\pi Y_L/4}\) to prepare logical \(|+\rangle_L\). Along this ideal preparation the excitation probability increases from zero to \(1/2\). Set
\[
       e=\min\{q^{-2},\ \gamma/(100N),\ \epsilon_{\mathrm{req}}/10\}.
\]
Choose the preparation repetition count to give total endpoint and worst partial-word Euclidean error at most \(e/10\) from the ideal path. This takes a polynomial number of elementary gates (for example use \(\lceil 80q/e\rceil\) repetitions).

## 2. Interleave the spatial controls rather than finishing one position first

Use the source and the zero-preserving work predicates of the [mean-excitation proof](FactorMeanExcitationThreshold.md). Amplify the source so \(p\le\gamma/100\) or \(p\ge1-\gamma/100\), and put \(z=2p-1\). Set \(\theta=2\arctan(1/M)\), with integer \(M\ge\max(10^4,1000/e)\). As in that proof take \(c_0\) within \(\gamma/100\) of \(\pi\) and \(L=\lfloor c_0 M^2/16\rfloor\). Then \(\beta=2L\theta^2\) is within \(\gamma/50\) of \(\pi/2\) and \(L\theta^2<1\).

Each commutator cycle controlled by site \(j\) is exactly identity over the whole completed cycle when that site is zero, for any work input with initialized scratch. When it is one, the work vacuum acquires the phase \(e^{-2i\theta^2 z}\) in the ideal approximation, with operator error at most \(32\theta^3\). Run \(L\) **sweeps**, each containing one cycle for each site of the readout register in fixed order. During the sweeps all readout occupations are conserved, and each basis position of the one-excitation superposition triggers just one of the \(q\) cycles in each sweep. Accordingly a spatial sector has at most \(L\) active cycles, giving accumulated work error \(64/M\), not \(64q/M\). These orthogonal sectors combine with no loss in Euclidean error.

At a completed-cycle boundary in a given sweep, the spatial positions have received either the same number of active cycles, or numbers differing by one. Comparing each position to the uniform phase of the smaller count therefore costs at most \(2\theta^2\) in Euclidean norm. At any partial cycle the small rotations cost at most \(4\theta\), and replacing just those by identities gives a word fixing the reference work vacuum at every primitive; this remains true of the exact two-local decompositions. Hence the phase stage has total error at most
\[
                64/M+2\theta^2+4\theta\le73/M< e/10
\]
relative to a pure comparison state with work vacuum and readout in the fixed span of vacuum and \(W_q\). The comparison's readout occupation is exactly \(1/2\). At the completed phase endpoint the ideal code state is
\((|0\rangle_L+e^{-i\beta z}|1\rangle_L)/\sqrt2\).

## 3. Final small rotation, true resources, and fully symmetric routing

Choose \(a\in(0,\pi/4)\), a rational multiple of \(\pi\), so that
\[
       \nu=\frac{1+\sin(2a)}{2}\in[\,2/3+\gamma/3,\ 2/3+\gamma/2\,].
\]
A polynomial mesh and accurate function evaluation suffice. Apply \(e^{-i a X_L}\) by the same explicit root-average word, to error at most \(e/10\) at all primitives as in preparation. Along the final ideal curve at angle \(b\in[0,a]\), the one-excitation probability is
\[
                    \frac12+\frac{\sin(2b)\sin(\beta z)}2 .
\]
This is at most \(\nu\) even if \(z\) is off the promise. At terminal, measuring odd parity of all \(q\) output sites accepts exactly its one-excitation component in the comparison. On the two source promises \(\beta z\) is within \(\gamma/16\) of the indicated \(\pm\pi/2\); thus the ideal yes probability is at least \(\nu-\gamma/32\) and the ideal no at most \(1-\nu+\gamma/32\).

Use the exact vacuum-preserving two-local decomposition for the phase stage, then rational unit-circle rounding as in the two-local implementation, with total error at most \(e/10\). Combining main stages gives global trace distance at most \(e\) from a pure comparison state in \(\operatorname{span}\{|0^N\rangle,|W_q\rangle|0^m\rangle\}\) at every un-routed primitive. The endpoint gap survives since \(e\le\gamma/100\). The actual mean excitation is at most \(\nu+Ne\le2/3+\gamma\) (divide the occupation operator by \(N\) to apply the trace-distance bound). Each physical occupation in the comparison is at most \(1/q\); the actual site bound is at most \(1/q+e\le2/q\le4/N\).

Embed \(W_q\) on the readout coordinates. Its distance in vector norm from \(W_N\) obeys
\[
 \big\||W_q\rangle|0^m\rangle-|W_N\rangle\big\|^2
       =2(1-\sqrt{q/N})\le2m/N\le\epsilon_{\mathrm{req}}^2/50.
\]
Replacing its coefficient by the same coefficient of \(W_N\) gives a normalized comparison state in \(\mathcal S_N\), so the final pointwise bound is less than \(\epsilon_{\mathrm{req}}\). Now route every non-nearest two-local gate by swaps and their inverses. During a routing word the state is a coordinate permutation of a pre- or post-primitive state. The mean, uniform all-site bound, and **the space \(\mathcal S_N\) itself** are invariant under all such permutations; thus the guarantee holds at every true nearest-neighbor primitive. The logical output mask is restored at the final checkpoint.

There are polynomially many gates, including \(qL\) cycles, explicit conjugation words and swap routes. Arithmetic and rational unitarity are as in the two-local implementation. BQP membership here is ordinary approximation of the supplied fixed-arity gates; that separate approximation is not claimed to maintain this physical promise at synthesized substeps.

## Scope and sharpness of the dimension distinction

The occupation threshold from below is unchanged: the final odd-parity projector is at most \(N_{\rm exc}\), so mean below \(2/3\) cannot realize any yes instance with this readout convention. No claim at equality is made. A fixed **one-dimensional** comparison ray with arbitrarily small radius from all prefixes including vacuum cannot give the same bounded decision gap: triangle inequality already keeps the final state within twice that radius of the initial vacuum. With exact confinement to the explicit \(\mathcal S_N\), the ordered product of its projected \(2\times2\) gate matrices computes the trajectory in deterministic polynomial time; its basis has only \(N+1\) computational components. The contrast above is about an arbitrarily thin inverse-polynomial pointwise neighborhood, not exact confinement or a bound on cumulative error. It neither resolves nor assumes \(P\) versus \(BQP\).

[Exact regression](verify_factor_fixed_two_dimensional_bqp.py) checks the uniform phase sweep, the comparison-space norm and margin parameters, and the logical output sign.
