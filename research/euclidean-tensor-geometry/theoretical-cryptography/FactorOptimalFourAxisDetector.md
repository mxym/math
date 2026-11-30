# Four quantum axes are exact and optimal for the true three-bank readout
**Result.** The last three banks of both frozen H/CCZ schedules admit an exact detector with four quantum axes, seven classical labels and all remaining axes ignored. The previous five-low-wire mixed representation can thus be narrowed without undoing a genuine third-bank reflector. Four is optimal for representing this **one signed observable** in a Clifford basis with the other axes diagonal. This optimizes a detector block size, not the state size or general simulation complexity.

## A gate-table criterion and its exact detector

Use the alternating Fourier frame, with even banks diagonal and odd banks products of reflected CCZ triples. The two test schedules have even total depth, so the true final physical observable in this frame is \(Z_t\). Let \(u,v\) be its partners in the last reflected triple and let \(\{u,a,b\},\{v,c,e\}\) be the distinct triples containing these partners in the preceding diagonal bank. Pulling back through the last two banks gives
\[
 O_2=Z_t(I+A+B-AB)/2,\qquad
 A=X_u CZ_{a,b},\quad B=X_v CZ_{c,e}.
\]
This is the single detector, not a request to make all three flags jointly measured after another bank. Its Z-active set is \(F=\{t,a,b,c,e\}\). Put the other relevant bits in the X eigenbasis; then \(O_2\) is diagonal with signed phase
\[
      (-1)^{x_t+(x_u\oplus x_a x_b)(x_v\oplus x_c x_e)}.
\]

At the next (reflected) preceding bank, each actual triple \(G\) has \(s=|G\cap F|\) Z-active bits. In the mixed chart its local reflection becomes a reflection on those \(s\) bits controlled by the appropriate classical X-labels at all other positions of the triple.

* If \(s=0\), this gate is already diagonal and cannot change the detector.
* If \(s=1\), the local reflection on its sole Z bit is \(X\), hence a classical conditional permutation. Its effect on the diagonal function is absorbed by flipping that one label when its two X controls are \(1\). That whole low wire can become **classical** because the triples in the same bank are disjoint.
* If \(s\ge2\), keep its low wires quantum with that s-wire controlled rank-one reflection.

This supplies the explicit upper bound \(\sum_{G:|G\cap F|\ge2}|G\cap F|\) on quantum axes for this readout, verifiable before any trajectory. Both actual last-three words have nonzero intersection sizes \(1,2,2\). Their seven high labels are the remaining relevant bits, including the promoted Z bit. For each high label the detector is consequently a \(16\times16\) low block obtained by the two independent conditional two-wire reflections and the classical phase above. No X readouts on the irrelevant spectator wires are needed. Relative to a dense five-low-axis, six-high-label table on the same cone, the \(2^7\) low blocks contain half as many matrix entries; the actual implementation stores the phase labels and two small reflection rules instead of these matrices.

## Clifford optimality on the two true observables

For an observable \(O\), let \(W\) be the binary linear span of the labels of the **nonzero** coefficients of its unique Pauli expansion. The symplectic form pairs \(X^a Z^b\) with \(X^{a'} Z^{b'}\) by \(a\cdot b'+b\cdot a'\). If a Clifford can put \(O\) into \(k\) unrestricted quantum axes with the remaining axes diagonal, the form on \(W\) has rank at most \(2k\): the diagonal coordinates are totally isotropic and symplectically orthogonal to the quantum ones. The rank is Clifford invariant. This gives a lower bound even when the Clifford is entangling and not confined to the physical eleven-wire cone.

The verifier starts from the exact 25-term expansion of \(O_2\) and applies the actual preceding reflected triples with integer Pauli coefficients. A nonzero conserved local Pauli label in a CCZ derivative gives four half-weight changes in its orthogonal two-dimensional binary code; their exact signs follow from the Fourier transform of a two-point defect. For a reflected triple exchange the X and Z roles. Identical output labels are combined **before** computing the support span. Results:

| Frozen schedule | Signed support size | Span dimension | Symplectic rank | Radical dimension |
| --- | ---: | ---: | ---: | ---: |
| 15/16 | 880 | 15 | 8 | 7 |
| 18/10 | 664 | 15 | 8 | 7 |

Thus every exact Clifford-diagonal-other-axes representation needs at least four quantum axes, and the local construction attains it. This does not lower bound arbitrary non-Clifford decoding or one-input approximate simulation. It is not a statement about a joint eigenbasis for the three flags or a bigger multibank operator algebra.

## End-to-end real readout and cost

The implementation evolves only the true prefix preceding this three-bank detector, takes six local Hadamards to realize the active X labels, applies the two conditional two-wire reflections, and takes the expectation of the encoded diagonal output. No true final answer is used in this route or its arithmetic bound. With unit roundoff \(u=2^{-53}\), write \(\gamma_m=mu/(1-mu)\). The local 4- and 8-fiber signed-sum reflections have Euclidean relative roundoff below \(\gamma_{32}\); a local Hadamard (including the exact deferred normalization) uses at most \(\gamma_8\). Layout permutations and sign changes are exact. Combining these gates by unitarity and bounding the final signed grouped norm sums gives \(\gamma(2+\gamma)+\gamma_{4\cdot 2^n+32}(1+\gamma)^2\), where \(\gamma=\gamma_{32(r+2)+8\cdot7+8}\) and \(r\) is the actual number of reflected prefix gates. The real bias and guaranteed absolute error are \(0.1124703355931\) with error below \(1.48\cdot10^{-11}\), and \(0.1515161173597\) with error below \(1.17\cdot10^{-10}\), respectively.

Nine interleaved one-core complete comparisons (in ms) gave full alternating / existing two-inverse / new four-axis medians of \(22.72/22.27/22.35\) and \(68.61/67.29/68.48\). Two separate runs yielded \(21.87/22.92/20.75\), \(69.14/65.48/67.69\), and \(21.25/21.07/20.33\), \(72.83/68.90/72.16\). They include actual matching creation, prefix, preparation of the new measured chart, signed readout and its arithmetic bound; the proof of optimality is a separately reproducible gate-only check, not required to use the detector. There is no established material full-clock improvement on both instances: the new contraction leaves the \(2^n\)-entry prefix intact and often loses to the two-inverse method on 18/10. The proven improvement is the optimal *quantum width of the measurement block*.

Twenty-four independently formed complete modular suffix controls at arbitrary signed eleven-wire inputs verify the chart, including the promoted label and the original signed observable, not just its Pauli rank. The default has no full-prefix comparator dependence: `--benchmark` adds the two same-machine reference routes, with certified results checked against each other.
