# A single nearby Heisenberg Pauli: a cumulative guarantee and a pointwise obstruction

A normalized Hilbert–Schmidt error is not a uniform error on a specified pure input. Local gate information nevertheless gives a useful **cumulative** guarantee when every true backward observable is near one Pauli. Conversely arbitrarily small inverse-polynomial *pointwise* error, even to the same known Pauli and in a pure nearest-neighbor circuit, still permits a standard BQP decision.

## 1. Model and positive statement

For \(n\)-qubit operators put
\[
   \|A\|_{\rm av}=(2^{-n}\operatorname{Tr}A^\dagger A)^{1/2}.
\]
Start with a specified final signed Pauli \(O_0=P_0\). Number the listed gates in backward order, and put \(O_j=G_j^\dagger O_{j-1}G_j\). Each \(G_j\) is on at most \(k\) sites. Signed Paulis are \(\pm\) tensor products of \(I,X,Y,Z\).

**Cumulative upper bound.** If each \(O_j\) has a signed Pauli approximation \(P_j\) with \(\|O_j-P_j\|_{\rm av}\le d_j\), \(d_0=0\), and \(d_{j-1}+d_j\le1/3\), the \(P_j\) can be recovered without supplied supports, and
\[
          \|O_T-P_T\|_\infty\le 2^{1+k/2}\sum_{j=1}^T d_j.            \tag{1}
\]
For fixed \(k\) and explicit locally computable gates this is deterministic polynomial bit time. In particular it gives P for the standard one-qubit decision on a supplied computational-basis input when the right side is, for example, at most \(1/4\). The norm estimate itself is uniform over input states. A fixed finite native gate alphabet also gives a positive constant pointwise radius for which the recovered walk is *exact*, independently of \(T\).

Indeed, given \(P_{j-1}\), the local conjugation \(G_j^\dagger P_{j-1}G_j\) is within \(d_{j-1}+d_j\) of \(P_j\). Outside the gate support the latter must have the same Pauli labels, since otherwise it would be orthogonal in normalized Hilbert–Schmidt inner product to the local conjugation, and both have unit norm. Among signed Paulis on that support \(P_j\) is the unique nearest choice: distinct possibilities are separated by at least \(\sqrt2\), giving a fixed margin at radius \(1/3\). Enumerate \(2\cdot 4^k\) choices and compute their Hilbert–Schmidt inner products to constant precision. The resulting local difference tensored with the unchanged outside Pauli has operator norm at most \(2^{k/2}\) times its normalized Hilbert–Schmidt norm, by the unnormalized Frobenius bound on the active matrix. Unitary telescoping of these local differences proves (1), despite the absence of an analogous dimension-free bound for arbitrary global differences. Evaluate the last Pauli directly on a basis or efficiently specified product state.

For a fixed finite gate alphabet, the nonzero distances from its local Pauli conjugation matrices to a local signed Pauli have a positive minimum (or all relevant distances vanish). Choosing a small pointwise radius below half that minimum as well as below \(1/6\) forces each local conjugation to equal the recovered Pauli. Induction then gives \(O_j=P_j\) exactly on the given promises. The fixed-alphabet assertion refers to the physical primitives, not to a decomposition with ignored substeps.

## 2. Pointwise lower bound with one known Pauli

**Pointwise hardness.** For any prescribed positive \(\varepsilon\) with polynomially bounded reciprocal in the source size, ordinary PromiseBQP reduces to all-zero pure circuits with one final computational-basis bit, two-local nearest-neighbor primitives, and variable polynomial-bit entries in the fixed field \(\mathbb Q(i,\sqrt2)\), such that
\[
                       \|O_j-Z_{\rm out}\|_{\rm av}\le\varepsilon
                           \quad\text{at every true backward primitive}. \tag{2}
\]
Here \(Z_{\rm out}\) is the same fixed one-site Pauli at all checkpoints, including swaps used for routing. The final probability still has the usual \(1/3,2/3\) decision gap. There is no midcircuit measurement, input ensemble, or postselection. The construction does not promise that \(\varepsilon T\) is small, so it does not contradict (1).

Take a source circuit amplified to accept at most \(1/6\) or at least \(5/6\). With a fixed constant overhead, write it as \(s\) rotations \(e^{-it H}\), \(|t|\le4\), where the Hermitian generator \(H\) is \(X\) or \(Y\) on its target, or \(n_c X\) with a second work-bit occupation control \(n_c\); all have norm at most one. One-qubit \(X,Y\) Euler rotations suffice for \(H,T\) up to a phase; \(e^{-i\pi n_c X/2}\) is controlled \(-iX\), so correcting the control's one-qubit phase gives CNOT. Such a correction can also use Euler rotations. These are fixed elementary source transformations and can be written with fixed rational multiples of \(\pi\).

Add \(b\) spectator bits and let \(P=|0^b\rangle\langle0^b|\) on them. Replace each desired rotation \(e^{-itH}\) by the ideal selective rotation \(e^{-it P\otimes H}\). Every such rotation, including a partial-time ideal one, is identity outside the spectator vacuum sector. Consequently an ideal backward observable differs from \(Z_{\rm out}\) only on that sector, with operator difference at most two. Its normalized Hilbert–Schmidt difference is at most \(2\cdot2^{-b/2}\). On the *actual input* all spectators are zero, so the ideal conditional circuit simply computes the source answer.

The point is to realize those ideal selective rotations without creating large normalized error during a multi-control compute word. For each source target \(a\) define the diagonal operator
\[
       K_a=n_a\sum_{\ell=1}^b n_\ell^{\rm(spec)},\qquad r=b+1 .
\]
The root average is exact:
\[
  \frac1r\sum_{\ell=0}^{r-1}
           e^{2\pi i\ell K_a/r}\,H\,e^{-2\pi i\ell K_a/r}
                                  = P\otimes H.                       \tag{3}
\]
For a spectator basis string of weight \(w\), the two target flip directions acquire opposite \(r\)-th-root exponents \(\pm\ell w\). Their average is zero for \(1\le w\le b\), and both are one for \(w=0\). A possible second work control in \(H\) commutes with \(K_a\). Each conjugation phase is a product of \(b\) two-qubit diagonal gates, all commuting with \(Z_{\rm out}\).

Implement the average rotation by \(L\) repetitions of the product over the \(r\) conjugate terms, exponentiating each for time \(t/(Lr)\). The two-factor commutator bound (then telescoped) gives error at most \(t^2/(2L^2)\le8/L^2\) per repetition, because the sum of the norms of the averaged terms is at most one. This bound follows from two integrations of the difference of the product and combined propagators, with all other factors unitary. It applies also to adjoint words in reverse order. The whole sequence has operator norm error at most \(8s/L\) at all completed-repetition backward boundaries from its corresponding ideal, possibly partial-time, suffix.

Conjugating an operator of norm one by two unitaries differing by \(\rho\) changes it by at most \(2\rho\), in operator norm and hence in normalized Hilbert–Schmidt norm. In a partial repetition the intermediate diagonal conjugations preserve the distance to \(Z_{\rm out}\) exactly. Each weak rotation can add at most twice its angle magnitude to that distance, by comparing its conjugation of \(Z_{\rm out}\) to \(Z_{\rm out}\) itself. Across a repetition these additions total at most \(2|t|/L\le8/L\). Thus before coefficient rounding the actual norm in (2) is bounded by
\[
                     2\cdot2^{-b/2}+(16s+8)/L
\]
at **every** backward physical primitive. This calculation is not a comparison of forward pure states, and no scratch with uninitialized spectator values is hidden in the implementation.

Choose \(e=\min(\varepsilon,1/100)\), \(b\) logarithmic with \(2\cdot2^{-b/2}\le e/8\), and \(L\ge1000(s+1)/e\). As in the [fixed-field local compilation](FactorTwoLocalExcitationThreshold.md), round each unit-circle factor to an exact rational point with total gate error at most \(e/16\), including weak controlled rotations. Diagonal gates stay diagonal and small rotations stay unitary; the full sequence and all suffixes are changed in operator norm by at most \(e/16\). The entries are explicit in \(\mathbb Q(i,\sqrt2)\), and even the variable diagonal angles enter only through efficiently evaluable root powers. Equation (2) follows with slack, and the true output probability differs from the ideal source by at most \(8s/L+e/16\), preserving the gap. List the polynomial-size gate word; no succinct control oracle is used.

Place the output site at one end of a line. Implement nonadjacent interactions by swaps on **other** sites, bringing a partner beside the output if that site is involved. There is never any swap of the distinguished output itself. Such swaps commute with the same \(Z_{\rm out}\), so the actual routed backward checkpoints obey (2). The compilation remains uniform polynomial time and uses only two-local nearest-neighbor primitives.

## Related scope

Normalized Hilbert–Schmidt truncation is standard in [Pauli propagation](https://link.aps.org/accepted/10.1103/PhysRevA.99.062337), and [typical noisy-circuit guarantees](https://arxiv.org/abs/2501.13101) use distributional or noise assumptions. The lower bound here uses a prescribed pure basis input, a known fixed Pauli, and the actual backward local word, not just a small averaged operator error on its last boundary. The upper bound uses locality to turn each correction into a strong norm bound; it is not inferred from normalized Hilbert–Schmidt closeness of the final operator in isolation. The exact root selection also differs from an explicit high-arity spectator-controlled gate, which would not address the primitive-checkpoint question.

The fixed Pauli in the lower bound need not be a good predictor of the true output on the marked input. This is a restricted-model precision distinction, not an oracle separation or a resolution of standard \(P\) versus \(BQP\).

[Exact regression](verify_factor_heisenberg_pauli_boundary.py) checks the root selection, local signed-Pauli transport and the numerical budget inequalities on finite grids.
