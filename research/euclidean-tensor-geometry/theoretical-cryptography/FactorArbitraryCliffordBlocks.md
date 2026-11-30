# Static Clifford receivers for all bounded pure resource blocks

This extends the [entangled-block receiver](FactorCliffordEntangledBlocks.md) without any assumption that squared Pauli coefficients be a mixture of Lagrangian indicators. In particular it accepts the explicit six-qubit cubic resource in that note that cannot satisfy the mixture criterion.

Fix a finite algebraic alphabet of arbitrary pure resource blocks, of bounded maximum size \(b\). Given an independent product of these blocks, arbitrarily many clean ancillas, and a Clifford gate word, there are deterministic algorithms polynomial in the input size and \(1/\varepsilon\) for all of the following at their **original normalization**:

1. Estimating the cut purity on any specified subset of output qubits; whenever the algorithm does not certify that it is at most \(\varepsilon\), it can compute the purity **exactly**.
2. Estimating the complex amplitude against a supplied normalized open-boundary MPS, in its specified output order; also estimating the probability of such an MPS projection on a selected subset, with the other outputs traced out. The bound is polynomial also in the MPS description and bond dimension.
3. The [coherent residual and cross-overlap receiver](FactorCliffordCoherentPorts.md) for the same partial MPS projections, with the same polynomial coefficient bounds and no common prescribed order for two sources.

The new step is a cut-entropy screen through a **Bell-coordinate swap phase**, not a different representation of the earlier Lagrangian mixture. Its product laws are allowed to have missing points. All constants may depend on the fixed alphabet and its maximum block size.

## 1. Purity is a quadratic-sign expectation on independent Bell labels

For one pure block \(\psi\) use the Hermitian Pauli convention \(P_v,\ v=(x,z)\) and let \(\mathcal B_v=(I\otimes P_v)\Phi\), where \(\Phi\) is the normalized maximally entangled vector of two copies of the block. Define a probability law on the label space by
\[
                  \nu_\psi(v)=|\langle\mathcal B_v|\psi,\psi\rangle|^2.
\]
The two copies are identical, **not** complex conjugates. Bell characters are the commuting observables \(P_w\otimes\overline{P_w}\), with eigenvalue \((-1)^{\omega(v,w)}\) on \(\mathcal B_v\). Thus
\[
             \widehat\nu_\psi(w)
                =(-1)^{q(w)}|\langle\psi|P_w|\psi\rangle|^2,
        \qquad q(x,z)=x\cdot z .
 \tag{1}
\]
The local swap on a set \(S\) of qubits of both copies has eigenvalue \((-1)^{q_S(v)}\) in this basis, where \(q_S(x,z)=x_S\cdot z_S\). Let \(C\) be the full Clifford, \(F\) its binary symplectic action. Acting on both copies permutes the Bell labels by \(v\mapsto Fv+a_C\): \(C\otimes C\) sends the label matrix \(P_v\) to \(CP_vC^T\); \(CC^T\) is a Pauli up to phase, because \(C\) and \(\bar C\) have the same symplectic action. The phase-free shift \(a_C\) is efficiently computable from the tableau. The swap identity for reduced purity therefore gives
\[
       \pi_S=\mathbb E_{v\sim\prod_i\nu_{\psi_i}}(-1)^{Q_S(v)},
       \qquad Q_S(v)=q_S(Fv+a_C).
 \tag{2}
\]
This is a real nonnegative expression, although the summand is signed. Its alternating polar form is \(\omega(v,Pw)\) for \(P=F^{-1}D_S F\); \(D_S\) is the coordinate projection onto the output \(S\) Pauli labels. This is because the polar form of \(q_S\) is the symplectic form restricted to those coordinates. The affine shift affects only the constant and linear part of the phase.

Before applying (2), factor each fixed block as far as possible into pure factors under bounded local Clifford changes of basis; absorb those changes into the word. This finite search only depends on the fixed alphabet, using exact purity \(1\) to test a factor split. Any one-qubit stabilizer factors become clean \(|0\rangle\)'s. Every remaining resource factor is Clifford-indecomposable and has no nonidentity Pauli for which the modulus of its expectation is \(1\): any such Pauli eigenstate condition makes a one-qubit pure factor after a suitable Clifford. Thus (1) has modulus uniformly bounded by a fixed rational \(0<\gamma<1\) for every nontrivial character on a resource block. In particular its label law affinely spans that block's whole label space, even if it does not dominate any nonzero multiple of the uniform probability law. Each clean wire has a fair \(Z\)-label bit in (2), with \(X\)-label fixed to zero, so it obeys the same Fourier bound on its one-bit support. Write \(\Omega\) for this direct sum of full resource-label spaces and clean \(Z\)-label spaces, as in the [rectangular Choi analysis](FactorBalancedCleanAncillas.md).

## 2. A disjoint-block rank screen without full-support distributions

Let \(X,Y\) be disjoint groups of independent label blocks, each of dimension at most \(d_0=2b\), all with nontrivial Fourier coefficient moduli at most \(\gamma\). After fixing the other blocks, any quadratic phase on these variables is of the form \(f(X)+g(Y)+Y^{T} A X\) over the binary field, for arbitrary local phases \(f,g\) and a binary matrix \(A\). Let \(\theta=(1+\gamma^2)/2<1\) and \(\kappa=1-(1-\gamma)(1-\theta)/d_0<1\). Then, uniformly in the fixed outside values,
\[
       \left|\mathbb E_{X,Y}(-1)^{f(X)+g(Y)+Y^T A X}\right|^2
                   \le \kappa^{\,\lceil\mathrm{rank}(A)/d_0\rceil}.
 \tag{3}
\]
Apply Cauchy–Schwarz in \(Y\) to remove \(g\) and expand the modulus square in two independent \(X,X'\). The result is bounded by
\(\mathbb E_{X,X'}\gamma^{\#\{j:(A(X-X'))_j\ne0\}}\), where \(j\) counts row blocks. This quantity equals \(\mathbb E_J\Pr[A_J(X-X')=0]\) when \(J\) includes each row block with probability \(1-\gamma\) independently.

For a fixed \(J\), afresh choose a greedy list of column blocks that increase the image span of \(A_J\). There are at least \(\lceil\operatorname{rank}(A_J)/d_0\rceil\) of them; fix the other blocks. Expose the chosen blocks in reverse order. The affine constraint modulo the span of all earlier blocks now gives at least one nontrivial linear condition on the current block, whose probability under that block's difference law is at most \(\theta\), since its nontrivial Fourier moduli are at most \(\gamma^2\). Repeating gives an upper bound \(\theta^{\operatorname{rank}(A_J)/d_0}\) for the linear event, uniformly in the unused blocks. Similarly a greedy list of row blocks of \(A\) contains at least \(\lceil\operatorname{rank}(A)/d_0\rceil\) rank-increasing blocks. Regardless of other selections, the independent vectors contributed by the included members of this list lower-bound \(\operatorname{rank}(A_J)\). Averaging proves (3), using \(\theta^{1/d_0}\le1-(1-\theta)/d_0\). No independence of coordinates *within* a block or uniform refresh hypothesis is used. Averaging over the conditioned outside values preserves the bound on the absolute expectation.

At each output cut let \(M\) be the resource-coordinate rows of \(P|_{\Omega}\), and let \(r_0\) be the rank of its omitted clean-\(X\) part (i.e., of the clean-\(X\) rows of \(P|_\Omega\)). Greedily select an invertible \(r\)-by-\(r\) minor of \(M\) with all row and column blocks mutually disjoint. Select paired row/column pivots from the remaining off-block Schur entries until they vanish, as in the earlier receiver. The full polar matrix between the selected column and row block groups has rank at least \(r\), because the resource-row pairing covectors for the polar are just a change of basis inside each row block. Consequently
\(\pi_S^2\le\kappa^{\lceil r/d_0\rceil}\).

The clean-\(X\) map has the same rank as the polar rows associated with clean-\(Z\) input labels. Its restriction to columns from resource blocks is a cross matrix between disjoint whole block groups; denote that rank by \(r_c\) and apply (3) to bound \(\pi_S^2\). Its other column restriction is the alternating polar of the clean-clean quadratic, of rank \(r_a\). Conditional on arbitrary resource labels the clean bits are independent uniform, so the usual binary Gauss sum bound is \(\pi_S\le 2^{-r_a/2}\), unchanged by the conditional linear terms. Thus \(r_0\le r_c+r_a\) and all three ranks are logarithmic if these screens do not already certify that purity is below a supplied threshold.

## 3. Exact small-rank remainders and true within-block entanglement

In the case when the rank screens survive, there is a block-diagonal resource map \(D\), zero on the clean input columns, with \(k=\operatorname{rank}(M-D)\le(8b+1)r\). Indeed after removing the at most \(2r\) used blocks from both rows and columns, the rank-\(r\) Schur correction leaves only same-block resource entries. Restoring those used rows and columns costs at most \(8br\) in rank. The resource square submatrix of \(P\) is symplectically self-adjoint, and its idempotence defect has rank at most \(r_0+k\): its two omitted mixed products pass respectively through the clean-\(X\) rows of \(P|_\Omega\) and the resource rows from clean-\(Z\) columns. The latter rank is at most \(k\) since \(D\) has zero columns there. Replacing this submatrix by \(D\) alters the defect by rank at most \(3k\) and the self-adjointness residual by at most \(2k\). Hence at most \(r_0+6k\) diagonal blocks of \(D\) are not self-adjoint idempotents. Set those blocks to zero. The resulting \(D'\) is a block-diagonal symplectic projection, still zero on all clean columns, and satisfies
\[
         k'=\operatorname{rank}(M-D')\le(12b+1)k+2b r_0 .
\]
This is the same linear-algebra rounding as in the [earlier block receiver](FactorCliffordEntangledBlocks.md); no resource-state properties were used in the rounding.

For each block \(i\), choose a bounded local Clifford taking its projection \(D'_i\) to a physical cut, using complementary symplectic bases for its image and kernel. Use the actual affine Bell swap phase of that local cut, pulled back onto the fixed input block, as the summand of a product reference phase \(Q_{D'}\). For the \(0\) block this can be constant, and for clean bits take constant zero. The polar difference of \(Q_S-Q_{D'}\) on \(\Omega\) has rank \(l\le k'+r_0\), using the resource and clean polar rows. A binary quadratic sign of polar rank \(l\) has an exact Walsh expansion with \(2^l\) coefficients, each of magnitude \(2^{-l/2}\). This follows by squaring its Walsh transform and summing the base point, forcing the derivative direction into the polar radical. The affine support and signs are computable by binary Gaussian elimination; for instance sum the quadratic over a symplectic radical complement and linear constraints in the radical. Expanding just this remainder in (2) expresses purity as an exact sum of products of *local* twisted expectations, with absolute coefficient mass \(2^{l/2}\). This already proves the exact-or-small purity algorithm: when the first ranks did not screen, \(l=O(\log(1/\varepsilon))\), all local tables are constant-size, and all arithmetic on the fixed algebraic alphabet is exact.

For the MPS receiver we also need to screen many proper nonzero resource projections, rather than merely evaluate the purity. The required fact is that **every linear twist** of a proper local Bell swap phase is bounded in absolute value by the untwisted purity. To show it conjugate into the local cut frame. Multiplication of the Bell phase by a character is insertion of \(P_w\otimes\bar P_w\). A local Clifford carries such a character to another one up to sign; an affine label shift similarly only changes the sign. If \(\xi\) is the state after that local Clifford and \(\zeta=P_w\xi\), the expectation is, up to sign,
\[
                    \operatorname{tr}\big[(\operatorname{tr}_{B}
                         |\zeta\rangle\langle\xi|)^2\big].
\]
Indeed apply the swap on \(A\) and contract the two \(B\) copies separately; \(\bar P_w=\pm P_w\). Its modulus is at most the squared Hilbert–Schmidt norm of \(\operatorname{tr}_B|\zeta\rangle\langle\xi|\), equal to \(\operatorname{tr}(\rho_B^\xi\rho_B^\zeta)\) by reshaping the two vectors across \(A:B\). This is at most \(\operatorname{tr}[(\rho_B^\xi)^2]\) by Cauchy–Schwarz since \(P_w\) is a tensor product across the cut and preserves the reduced spectrum. Thus if \(h\) local blocks have a proper nonzero \(D'_i\), Clifford-indecomposability and the finite alphabet give a common rational upper bound \(0<\lambda<1\) for those local purities, and
\[
                                \pi_S\le 2^{l/2}\lambda^h .
 \tag{4}
\]
The other local twisted factors have modulus at most \(1\). This is where the product across source blocks is essential; there is no hypothesis on Pauli coefficients inside a block.

## 4. From surviving screens to the deterministic port receivers

For the amplitude (respectively probability) test each specified output prefix with the above screens at purity threshold \(\varepsilon^4/D\) (respectively \(\varepsilon^2/D\)), where \(D\) is the normalized target MPS's bond dimension. Indeed the squared norm of its partial projection, including a full overlap, is bounded by \(\sqrt{D\pi_S}\) for each such prefix, by its Schmidt support and Cauchy–Schwarz. When no screen applies, (4) bounds \(h\) logarithmically as well. Set the \(h\) proper blocks to zero, at additional rank cost at most \(2bh\). We now have a projection selecting **whole** input blocks at low rank distance from \(M\), with \(r_0\) logarithmically small.

The [rectangular Choi bound](FactorBalancedCleanAncillas.md) now gives for every prefix an input subset of whole blocks at logarithmic Choi cut rank. The specified output ordering is preserved by minimizing the submodular Choi rank on atomic input blocks and taking its nested least minimizers. The imbalance term \(|S|-\dim(R\cap\operatorname{im}P)\) of that argument, with \(R\) the clean \(Z\)-label space, still controls the number of *physical input qubits* added between consecutive minima. Insert each whole block contiguously, carrying at most its bounded tensor size along with the MPS bond. This gives exact small width on the surviving prefixes. For a partial MPS effect, [the terminal Pauli co-kernel](FactorCliffordMixedPorts.md) or [the coherent residual factorization](FactorCliffordCoherentPorts.md) uses remaining input Pauli expectations and their algebraic phases. These factor over the remaining whole source blocks whether or not they satisfy any Lagrangian mixture property. A signed Pauli image of a bounded resource block merely enlarges the fixed alphabet by finitely many names. The earlier phase, mass, exact-number, and bit-length arguments therefore apply. In particular the cross estimate with different source words and different MPS site orders remains polynomial, without requiring a shared low-width graph.

Static marginal probabilities additionally allow a fixed finite alphabet of **mixed** bounded resource blocks, by taking one fixed pure bounded purification of each block and leaving its extra outputs unmeasured (identity on those added wires). This does not require an efficiently discoverable general-purpose mixed-state purification from unknown data. All statements describe one given static source with polynomial-size algebraic input description and unit-scale readout, not exponentially rare normalized data projections or a universal \(P=BQP\) compiler. The [one-copy data-port bound](FactorStaticCliffordDataBarrier.md) still applies to a composable unknown-input replacement, even when entangled ancillas are allowed here as *known* independent resources.

For the standard Bell characteristic identities see [Grewal–Iyer–Kretschmer–Liang](https://arxiv.org/abs/2304.13915) and the explicit same-copy convention in [Adaptive Quantum Homeopathy](https://arxiv.org/abs/2510.08129); the Clifford quadratic formalism is treated in [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). The receiver uses the new rank-screen and uniform-in-twist purity comparison together with the prior Choi receiver, rather than a new Bell sampling identity. Related [Clifford-augmented MPS methods](https://arxiv.org/abs/2412.17209) track the MPS component through a doped circuit and discuss generally exponential evaluations at other precisions. Here the input is already a product of bounded blocks, cut ordering is inferred from the Clifford, and only additive precision at unit scale is claimed.

Run \(\texttt{python3 verify_factor_arbitrary_clifford_blocks.py}\) normally. The checker uses Gaussian-integer state vectors for direct cut purities and Clifford action, exact Bell probabilities, and exact rational rank-screen instances with sparse affinely spanning laws (every local law omits a point). It includes the six-qubit state outside the previous certificate, another copy paired with extra blocks, and both real and complex resource cases.
