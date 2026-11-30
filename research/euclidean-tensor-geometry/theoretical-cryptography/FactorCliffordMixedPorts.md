# Deterministic marginals for static Clifford circuits with magic product input

For a Clifford word \(U\) on \(N\) qubits with a fixed finite algebraic alphabet of arbitrary pure one-qubit product inputs (including standard magic states and clean stabilizer ancillas), let \(M\) be **any subset** of output qubits. On \(M\) specify a normalized MPS \(|\phi_M\rangle\) of bond dimension at most \(D\), with a specified site order and the same number-field/normalization conventions as in [the product-port receiver](FactorAllCliffordProductPorts.md). The other outputs are unmeasured. There is a uniform **deterministic** polynomial-time additive estimator for
\[
             p=\|(\langle\phi_M|\otimes I_{\bar M})U|\psi_{\rm prod}\rangle\|^2
\]
in time polynomial in the input description size, \(D\), and \(1/\varepsilon\). In particular, any specified computational-basis marginal of a static Clifford+product-magic circuit has a deterministic additive estimator. If a short sum of given projector effects is desired, estimate the terms at a corresponding divided tolerance. This is not complete-output sampling, relative precision on exponentially rare records, or the simulation of arbitrary adaptive injection.

For computational-basis marginals, [Pashayan et al., §3.4.2](https://arxiv.org/abs/1712.02806) already establish a **randomized** poly-box for nonadaptive Clifford transformations of product inputs. They also distinguish this task from approximate sampling. The result here replaces randomness by a rank screen and exact contraction for pure inputs over a fixed alphabet, and allows the specified low-bond entangled projection. It is not a claim that the randomized poly-box is new.

## 1. Screen only the measured prefixes

Absorb all Pauli eigenstate inputs into an explicit Clifford isometry \(V=U(I\otimes|0^a\rangle)\) from \(m=N-a\) remaining resource wires. For any prefix \(S\subseteq M\) in the specified target site order, the reduced support of \(\phi_M\) on \(S\) has rank at most \(D\). Its projector tensored with identity dominates \(|\phi_M\rangle\langle\phi_M|\) as an operator on \(M\). Thus if \(\rho_S\) is the evolved input's marginal,
\[
                  p\le \sum_{i=1}^{D}\lambda_i(\rho_S)
                    \le\sqrt{D\,\pi_S},\qquad \pi_S=\operatorname{tr}\rho_S^2 .
\]
For \(D=1\) this is just domination by the event on the shorter product prefix. With the [exact Pauli-axis orientation formula](FactorAllCliffordProductPorts.md), test the resource-pivot and clean-support screens at these prefixes only. If either bounds a \(\pi_S\) by \(\varepsilon^2/D\), return zero. Otherwise, at every requested cutoff the two ranks from that receiver are \(O(\log(D+1)+\log(1/\varepsilon))\), and the rectangular Choi construction supplies some matching input region \(I\) such that \(I\cup S\) is a logarithmic-rank cut of the normalized Choi state \(|J(V)\rangle\).

Apply the same submodular nesting argument, but force every unmeasured output label to stay on the right at **all** stages. Intersection and union are still feasible for the corresponding fixed measured-prefix constraints. The rank imbalance estimate about \(|S|-s_S\) is unchanged, so there is a nested ordering with all cut widths logarithmic, ending at a terminal left region \(L=I\cup M\) (some input labels may still be on the right). Its right side is \(B=J\cup\bar M\), where \(J\) is the set of remaining input labels. Nothing asserts a small Choi contraction through arbitrary prefixes of the *unmeasured* outputs.

Compute an orthonormal stabilizer basis \(\{|a_j\rangle\}_{j=1}^{\chi}\) of the reduced support on \(L\) from a signed local-subgroup decoder, with \(\chi=2^{\sigma(L)}\) polynomially bounded by the screen. The phase-sensitive prefix transitions from the product-port receiver contract the matched product input bra \(\langle\bar\psi_I|\) and the MPS bra on \(M\), producing all \(\langle\bar\psi_I,\phi_M|a_j\rangle=u_j\) exactly. Carrying the MPS's auxiliary index does not modify the chosen output order. The next step traces rather than contracts the possibly large right complement.

## 2. A small cross kernel without contracting the unseen outputs

The Choi spectrum across a stabilizer cut is flat. Define the normalized Schmidt partners
\[
 |b_j\rangle_B=\sqrt{\chi}\,(\langle a_j|\otimes I)|J(V)\rangle,\qquad
 |J(V)\rangle=\chi^{-1/2}\sum_j |a_j\rangle_L|b_j\rangle_B .
\]
They are orthonormal stabilizer states. They can be represented as \(|b_j\rangle=\omega_j P_j|b_0\rangle\) for known scalar phases and Paulis \(P_j\) on \(B\). Indeed the \(L\)-decoder makes the support basis full computational states on its \(\sigma(L)\) unfixed logical qubits. The projection of the full Choi stabilizer onto \(L\), modulo its \(L\)-only subgroup, spans the full Pauli space of these logical qubits. To check the dimension, let \(d=\log_2\chi\). The stabilizer projection has dimension \(|L|+d\) by subtracting the \(B\)-only stabilizer dimension from the total; the \(L\)-only subgroup has dimension \(|L|-d\). Its quotient, already inside the logical Pauli space by commutation, therefore has the full dimension \(2d\). Choose stabilizers implementing prescribed logical \(X\) labels by binary elimination, with their known action on the computational basis. Their right factors carry \(b_0\) to \(b_j\) with the resulting phases. The stabilizer of \(b_0\) itself comes by an ordinary nonzero stabilizer projection on \(L\); its unknown common global phase is irrelevant.

Let \(G_b\) be the signed stabilizer group of \(b_0\). It may have exponentially many elements on \(B\), but its subgroup \(G_b(J)\) supported only on the remaining **input** labels has size at most \(\chi\). The reason is not an extra sparsity hypothesis. The normalized Choi reduced state on *all* the input labels is maximally mixed because \(V\) is an isometry. Hence on \(J\) it is
\[
                 I_J/2^{|J|}
                    =\chi^{-1}\sum_{j=1}^{\chi}
                                  \operatorname{tr}_{\bar M}|b_j\rangle\langle b_j|.
\]
Every term is positive, so the reduced state of \(b_0\) has operator norm at most \(\chi\,2^{-|J|}\). As a pure stabilizer state's reduced state its nonzero eigenvalues equal \(|G_b(J)|2^{-|J|}\), by the standard signed-projector expression. This proves the claimed bound.

For every \(j,k\), form \(K_{jk}=\operatorname{tr}_{\bar M}|b_j\rangle\langle b_k|\). Expand \(|b_0\rangle\langle b_0|=2^{-|B|}\sum_{g\in G_b}g\), inserting \(P_j,P_k^\dagger\) and the phases. Partial trace retains only terms with \(P_j g P_k^\dagger\) having zero Pauli label on \(\bar M\). The possible \(g\)'s form an empty set or an affine coset of \(G_b(J)\), identified by binary elimination with exact Pauli phases. Thus \(K_{jk}\) is a sum of at most \(\chi\) phased Paulis on \(J\) times \(2^{-|J|}\). The number of unseen output qubits does not enter the number of terms. For the product residual input \(\bar\psi_J\), each such signed Pauli's expectation factors into its single-qubit expectations, computed in the fixed algebraic field.

## 3. Normalization and scope

By the Choi normalization, the desired unnormalized projected output vector is obtained from the Choi state by contracting the input bra \(\langle\bar\psi|\) and the measured target \(\langle\phi_M|\), then multiplying by \(2^{m/2}\). The exact probability is
\[
       p=\frac{2^m}{\chi}\sum_{j,k}u_j\overline u_k
                         \langle\bar\psi_J|K_{jk}|\bar\psi_J\rangle .
\]
All matrices and scales in this expression are exact before final rounding. Although \(2^m\) itself is exponential as a number, its bit length is linear, and no additive approximation was made at the tiny normalized Choi scale. All sums have polynomially many entries, each sequential contraction step uses polynomial-width stabilizer/MPS data, and the algebraic bit lengths are polynomial in the input. If \(M\) is empty, \(p=1\) immediately.

A fixed inverse-polynomial-probability record in such a static circuit can therefore be conditioned by separately computing numerator and denominator to suitable additive precision. Likewise a fixed adaptive record can be considered by deferring its specifically chosen Clifford gates to flags, but this does not make the conditional probabilities of exponentially rare branches obtainable. In particular it cannot normalize the exponentially small residual magic-state injection success rate of the direct general-BQP construction. No deterministic full distribution sampler or unrelativized \(P=BQP\) claim is made.

Run \(\texttt{python3 verify_factor_clifford_mixed_ports.py}\) in normal mode. The checker forms dense rectangular Choi states, verifies the complement local-subgroup size bound for actual conditional stabilizer states in the cut support, compares the exact affine-coset trace formula against dense cross terms, and verifies measured-prefix purity screens for normalized Dicke projections on arbitrary subsets.
