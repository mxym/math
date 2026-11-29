# The strict mean-excitation threshold for a nonvacuum parity readout

A small average number of excitations is not a hard cutoff on the Hilbert space. In a standard pure circuit with one final specified \(Z\)-parity, its \(-1\) result can still decide arbitrary BQP instances even if the **total** expected excitation is bounded by \(2/3+\gamma\) at every primitive gate. The threshold \(2/3\) from below is forced by the specified readout and confidence convention, not by an oracle assumption.

## Statement

Let \(N_{\rm exc}=\sum_i |1\rangle\langle1|_i\) on \(N\) physical qubits, including all scratch. The final acceptance event is **odd** occupation of a supplied subset, namely the \(-1\) outcome of its \(Z\)-parity.

- If \(\langle N_{\rm exc}\rangle\le\mu<2/3\) at the terminal checkpoint, no instance can have acceptance probability at least \(2/3\). Thus the usual promised \(1/3\)-versus-\(2/3\) decision on that restricted class is trivial. Nothing about the equality case \(\mu=2/3\) is asserted.
- For every fixed rational \(0<\gamma\le1/12\), the promised decision problem with \(\langle N_{\rm exc}\rangle\le2/3+\gamma\) at **every** primitive checkpoint is PromiseBQP-complete. The construction and bounds also work for supplied inverse-polynomial positive \(\gamma\). It starts in the actual all-zero state. There are no intermediate measurements, postselection, or rare-event repetitions in the readout. Gates have arity at most three, algebraic entries evaluable in polynomial time, and polynomial explicit descriptions. They need not be a finite input-independent alphabet.
- The hard trajectories can additionally have each site occupation at most \(6/N\), and can be arbitrarily inverse-polynomially close at every primitive to the **known fixed** vacuum-plus-one-excitation subspace. The norm outside this subspace, not just the mean, is small. This is different from requiring it to vanish.

The first assertion follows from the operator inequality that the projector onto odd subset occupation is at most \(N_{\rm exc}\). The remaining proof combines explicit delocalized preparation with a shared-vacuum commutator, while protecting even the scratch bits from any order-one population.

## 1. One readout block, all other qubits initially vacuum

Take a source pure circuit \(U\) with acceptance \(p\), coherently amplified so \(p\le\gamma/100\) or \(p\ge1-\gamma/100\) on its two promised sides. Put \(z=2p-1\). Let \(m\) include all source work, a flag, and reversible scratch for the operations below. Use two readout rails of \(q\) sites each, with \(q\ge\max(16,m)\) a square of polynomial size, so \(N=2q+m\le3q\). The logical rail states \(|0_L\rangle,|1_L\rangle\) occupy the uniform one-excitation \(|W_q\rangle\) in rail zero or one respectively, with the other rail vacuum.

Choose \(\alpha\in(0,\pi/2)\) a rational multiple of \(\pi\) with
\[
              \nu=\sin^2\alpha\in[\,2/3+\gamma/3,\ 2/3+\gamma/2\,].
\]
An explicit rational grid of denominator polynomial in \(1/\gamma\), and sufficiently accurate evaluation away from its endpoints, find such an angle. Use the [root-average preparation](FactorAlmostVacuumBQP.md) of the coupling \(\sqrt q(|0\rangle\langle W_q|+|W_q\rangle\langle0|)\), but for time \(\alpha/\sqrt q\). This time is shorter than the full-preparation time, so its same product formula and per-primitive errors apply. Prepare the readout block with error at most
\[
            \eta=\min(q^{-2},\gamma/(1000N)).
\]
For example use \(L_{\rm prep}=\lceil8q/\eta\rceil\) repetitions of that explicit root average. At all of its checkpoints the comparison state lies in vacuum plus the one uniform excitation and its mean readout occupation is at most \(\nu\); the ideal angle increases monotonically from zero to \(\alpha\). The ideal endpoint is \(\sqrt{1-\nu}\,|0^{2q}\rangle-i\sqrt\nu\,|0_L\rangle\), with all work and scratch zero.

Implement a logical Hadamard on the occupied branch using the matching exchanges and diagonal phases of the [rail construction](FactorAlmostVacuumBQP.md). It leaves the vacuum branch unchanged. Its global phase on the one-excitation branch is immaterial to our measurement and can be retained in the comparison. All readout operations from now on conserve its total excitation, and all matched-pair exchanges conserve the number in each matched pair.

## 2. The vacuum-preserving scratch convention

Use the [shared-vacuum weak commutator](FactorCoherentNearProductBQP.md). On flag \(F\) and work of \(U\), let \(a=|0_F,0_{\rm work}\rangle\), \(b=|1_F,0_{\rm work}\rangle\), and \(c=|1_F\rangle W|0_{\rm work}\rangle\), with \(W=iU^\dagger(2\Pi-I)U\). Put
\[
 A=|a\rangle\langle b|+|b\rangle\langle a|,\quad
 B=|a\rangle\langle c|+|c\rangle\langle a| .
\]
Then \([A,B]a=2iz\,a\), and for \(\theta\le1/100\) the unitary cycle
\(Q_\theta=e^{i\theta A}e^{i\theta B}e^{-i\theta A}e^{-i\theta B}\)
differs from \(e^{-\theta^2[A,B]}\) in operator norm by at most \(32\theta^3\). For clarity, the product expansion cancels linear terms, gives quadratic term \(-\theta^2[A,B]\), and its third-order tail is at most \((4\theta)^3e^{4\theta}/6\); the comparison exponential has residual at most \(2\theta^4e^{2\theta^2}\). These bounds sum to less than \(32\theta^3\).

The all-zero work test here must not set any scratch bit to one on the ideal branch. Reversibly compute the **OR** of work bits into \(J\), using freshly zero targets. A binary OR into one such target uses two CNOTs and a Toffoli since \(x\lor y=x\oplus y\oplus xy\). All listed gates along this computation and its inverse fix the all-zero string. The central weak rotation \(e^{\pm i\theta X_F}\) has a positive control on the selected readout site and negative control \(J=0\). Use this as a single three-local primitive with its exact algebraic matrix, not an implementation flipping \(J\). This realizes the controlled \(A\)-rotation and returns the scratch to zero. The controlled \(B\)-rotation is its conjugate by \(V\), which applies \(W\) controlled on \(F=1\). Every gate of \(V,V^\dagger\) is explicit, at most three-local for the usual one- and two-local source alphabet, and fixes all-zero work when \(F=0\). If the weak rotations are replaced by identity, primitive prefixes of the entire cycle fix the joint flag, work, scratch vacuum. Moreover with the selected readout site zero a **complete** cycle is identity on the work–flag space for initialized scratch, even if it is not vacuum: the reversible computations and conjugations cancel exactly.

Choose an integer \(M\ge\max(10^4,10^6N/\gamma)\), \(\theta=2\arctan(1/M)\), a rational \(c_0\in(3,4)\) with \(|c_0-\pi|\le\gamma/100\), and
\[
              L=\lfloor c_0 M^2/16\rfloor,\qquad
              \beta=2L\theta^2 .
\]
The sine and cosine of \(\theta\) are rational. From the elementary arctangent bounds, \(c_0/4-5/M^2\le L\theta^2\le c_0/4<1\), so \(|\beta-\pi/2|\le\gamma/50\). For any number at most \(L\) of cycles the vacuum trajectory is within \(32L\theta^3\le64/M\) in Euclidean norm of the corresponding ideal phase on \(a\).

## 3. Address the occupied position, once per coherent branch

For each site \(j\) in readout rail one, run the entire \(L\)-cycle train with its weak rotations controlled by that site. These \(q\) trains are sequential in the gate listing. In the exact ideal readout code, \(|0_L\rangle\) and vacuum have no occupied rail-one position. On the \(|1_L\rangle\) branch there is exactly one occupied position, so **exactly one train is active for each computational position** of that superposition. The other complete cycles act as identity, regardless of work leakage left by the active one.

During any of these trains the readout positions are conserved; thus they are orthogonal control sectors. At a complete cycle boundary the comparison applies the accumulated phase for the active cycles of each sector, leaving work vacuum throughout. Each sector's error is at most \(64/M\), so by orthogonality and normalized weights the total error is at most \(64/M\), with **no factor of \(q\)**. At a partial cycle, replacing its at most four weak rotations by identity keeps that comparison state in readout times work-vacuum. The additional error is at most \(4\theta\le8/M\). Consequently the actual state, including the preparation error, is within \(\eta+72/M\) of a state in the known vacuum-plus-one-excitation subspace at every such primitive checkpoint. Final logical rotations preserve that subspace for the comparison, and arbitrary inverse-polynomial strengthening of this error is achieved by increasing the polynomial \(M,L_{\rm prep}\).

More specifically the entire flag, work and scratch lies outside its joint vacuum with probability at most \((\eta+72/M)^2\), by projecting the Euclidean estimate. Their total expected excitation is therefore at most \(m(\eta+72/M)^2<\gamma/1000\). The readout occupation after its preparation is at most \(\nu+2q\eta\), since its normalized occupation operator is an effect; it is conserved throughout the trains and the logical output rotations. During preparation the same bound holds directly against the ideal path. Hence the true mean at every checkpoint is at most
\[
              \nu+2q\eta+\gamma/1000 <2/3+\gamma .
\]
For each matched readout pair its occupancy is initially at most \(\nu/q+2\eta\) and is conserved after preparation. During preparation use the same ideal bound and its error. Thus every readout site is at most \(2/q\le6/N\); every work or scratch site obeys the stronger squared-vacuum-error bound. For a subset of \(k\) sites this also gives trace distance at most \(\min(1,\sqrt{6k/N})\) to its all-zero state by union bound and pure-reference fidelity.

At the end the occupied logical arm has comparison phase state \((|0_L\rangle+e^{-i\beta z}|1_L\rangle)/\sqrt2\), up to its overall component phase. Logical \(S^\dagger\) then \(H\), followed by odd parity on rail one, measures the negative \(Y\) outcome of this arm; the vacuum arm contributes zero acceptance. The ideal probability is \(\nu(1+\sin(\beta z))/2\). On either source promise \(z\) differs from the appropriate sign by at most \(\gamma/50\); hence \(\beta z\) differs from the corresponding \(\pm\pi/2\) by at most \(\gamma/16\). Using the unit Lipschitz bound on sine, the ideal yes probability is at least \(\nu(1-\gamma/32)\), and the ideal no at most \(\nu\gamma/32\). Global trace error at terminal is at most \(\eta+64/M\le\gamma/100\). Our interval for \(\nu\) gives the required standard constant gap.

The number of cycles is \(qL\), and their circumference is polynomial in the amplified source circuit and scratch sizes. The algebraic preparation and logic primitives, reversible zero test, and source-controlled gates are all uniform. SWAP routing to consecutive sites, if desired, preserves the mean and the all-site occupancy bound because it is a physical permutation. The near-vacuum construction cannot start from exact zero and maintain a vanishing per-site bound with a fixed finite gate set that has a nonzero first-excitation cost, as noted in the two-local preparation theorem.

## Scope

For a **hard** total-occupation cutoff at a fixed integer \(r\), all states lie in a space of dimension \(\sum_{j\le r}\binom Nj\), and explicit local transitions in that space can be tracked in deterministic polynomial time under the exact cutoff promise. This theorem concerns the very different small pointwise *tail* and *mean*: the rare work branch may coherently affect the output through many cycles. It does not treat arbitrary final measurements (the lower bound uses the nonvacuum outcome), the equality case \(\mu=2/3\), or separation of unrestricted \(P\) and \(BQP\). The shared-vacuum group commutator and the root-average preparation are prior ingredients of the two linked constructions; the new boundary is their simultaneous realization with just **one** delocalized output excitation, no scratch population on the reference, and a sharp strict mean threshold for the given gap convention.

[Exact regression](verify_factor_mean_excitation_threshold.py) checks zero-preserving OR, sector addressing, and the rational resource and gap inequalities.
