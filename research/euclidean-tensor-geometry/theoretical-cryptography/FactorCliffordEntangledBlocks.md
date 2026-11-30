# Clifford receivers for independent entangled blocks and cubic-phase Pauli mixtures

The [Pauli-axis receiver](FactorAllCliffordProductPorts.md) and [its marginal version](FactorCliffordMixedPorts.md) handle pure single-qubit product resource inputs. The independence needed by the purity screen can instead occur across **bounded entangled input blocks**. There is a concrete certificate on each block that suffices, and it covers CCZ magic states and every cubic phase state on at most five qubits. The certificate does not hold for all cubic-phase states: there is an explicit six-qubit obstruction.

For a pure \(b\)-qubit block \(\psi\), define its squared Pauli function
\[
                 t_\psi(w)=|\langle\psi|P_w|\psi\rangle|^2,\qquad
                 w\in\mathbb F_2^{2b}.
\]
The certificate is that \(t_\psi\) is a convex combination of indicator functions of Lagrangian subspaces of this label space. These are **phase-free Pauli label** indicators, not the density matrices of stabilizer states. For independently prepared blocks from a fixed finite algebraic alphabet, with fixed maximum block size and such certificates, the deterministic additive algorithms of the two earlier notes hold:
   
* an arbitrary Clifford word to a normalized polynomial-bond specified MPS output, estimating its complex overlap;
* projecting onto a normalized polynomial-bond MPS on any selected output subset, estimating the probability while genuinely tracing the unmeasured outputs.

Arbitrarily many clean ancillas are allowed. The running times are polynomial in the descriptions, the specified bond bound, and \(1/\varepsilon\), with constants that depend on the fixed alphabet and block size. The model is still a static Clifford with externally specified resources and a unit-scale readout, not arbitrary adaptive gate injection or normalized exponentially rare projection.

## 1. Independent block labels and a resource splitting screen

For each input block independently draw a Lagrangian \(L_i\) according to its certificate and take their direct sum \(L\). The squared Pauli expectation of the true product of blocks equals \(\Pr[u\in L]\). Thus the derivation in [§1 of the Pauli-axis receiver](FactorAllCliffordProductPorts.md) is unchanged: for the symplectic output-cut projection \(P=F^{-1}D_S F\), the evolved block-product state's purity satisfies exactly
\[
                 \pi_S=\mathbb E_L 2^{-\operatorname{rank}K_L/2},
           \qquad K_L(v,w)=\omega(v,Pw)\quad(v,w\in L).
 \tag{1}
\]
The derivation only uses the characteristic mixture and complementary marginal spectra for the fixed stabilizer Lagrangian. No product assumption was used *within* any \(L_i\).

It is convenient to preprocess the finite block alphabet. By a Clifford within its bounded number of wires, maximize the number of tensor factors of each pure block, then regard these factors as the input blocks; absorb the corresponding Clifford into the given word. This is a finite exact computation on a fixed algebraic alphabet. The property of admitting a label mixture is Clifford invariant and passes to factors in this process. Indeed if the state factors across some cut, that cut's purity is 1. Its squared Pauli mixture expresses purity as an average of numbers at most 1, so every positive-weight \(L\) must itself split across the cut. Restrict each such \(L\) to either side to obtain the corresponding factor's mixture. One-qubit stabilizer factors are treated as clean ancillas. Every remaining factor is Clifford-indecomposable into two nonempty pure factors (the one-qubit nonstabilizer case is included).

For such a resource block, the union of the positive-weight Lagrangians spans its entire Pauli label space. If it did not, a nonidentity Pauli in its symplectic orthogonal complement would commute with the full Pauli expansion of the pure density matrix. It would stabilize the pure state up to sign, admitting a local Clifford that fixes a one-qubit tensor factor in a Pauli eigenstate, contrary to the preprocessing. Thus choose a basis of vectors from that union. Each chosen vector lies in the random local \(L_i\) with probability at least a fixed positive \(\delta\); ancillary labels are fixed \(Z\) and have probability 1.

Let \(b\) now bound all retained block sizes. Use the rectangular expectation-support notation from [the clean-ancilla receiver](FactorBalancedCleanAncillas.md): \(\Omega\) contains full resource labels and ancillary \(Z\) labels only, \(M\) is the resource-row map of \(P|_\Omega\), and \(r_0\) is the rank of the ancillary-\(X\) violation rows of \(P|_\Omega\). In \(M\) choose row covectors by symplectic pairing with the above bases, and corresponding input column bases. A preset vector sampled inside its local \(L_i\) can appear as a basis coordinate in (1); changing the basis there does not affect its rank. Greedily extend an invertible \(r\)-by-\(r\) scalar submatrix using a previously unused row block and a distinct previously unused column block at each pivot. As in the [axis screen](FactorAllCliffordProductPorts.md), matches across the selected row and column blocks are independent, and retaining the independent columns first and then an independent row subset gives the bound
\[
                  \pi_S\le(1-\delta^2/4)^r.
\]
All ancillary violation rows are always available in the fixed ancillary Pauli directions. From \(r_0\) independent columns choose at least \(\lceil r_0/(2b)\rceil\) in distinct blocks. Their independent matches give
\(\pi_S\le(1-\delta/4)^{\lceil r_0/(2b)\rceil}\).
Again \(3/4\) is a rational upper bound on \(2^{-1/2}\) used for these retention bounds.

When neither screen returns zero at the unitary tolerance, \(r_0,r\) are logarithmically bounded. The unused off-block Schur entries at greedy termination vanish, so \(M\) differs from a resource-block-diagonal \(D\) with zero ancillary columns by rank \(k\le(8b+1)r\). Translate back from the local basis frames to apply symplectic adjoints. On the resource space the resource block \(C\) of \(P\) is self-adjoint. Its idempotence defect has rank at most \(r_0+k\): the two mixed blocks passing through ancillary \(X\) and \(Z\) factor through the violation map of rank \(r_0\) and the rank-\(k\) resource rows from ancillary \(Z\) inputs respectively. Therefore \(D^2-D\) has rank at most \(r_0+4k\), and \(D-D^*\) at most \(2k\). Reset the at most \(r_0+6k\) defective blocks to zero; the resulting \(D'\) is block-diagonal self-adjoint and idempotent, still within rank \(k'\le(12b+1)k+2br_0\) of \(M\).

In a block of size above one, a good \(D'_i\) can still be a **proper nonzero symplectic projection**. If it is, its image and kernel are complementary symplectic subspaces, so some local Clifford identifies this split with a nontrivial qubit bipartition. The already-preprocessed block's purity across that split is strictly below 1. Its expression by its certificate is \(\mathbb E_{L_i}2^{-\operatorname{rank}K_{L_i}(D'_i)/2}\) as in (1). There is a common fixed rational upper bound \(\gamma<1\) over all such decompositions in the finite alphabet, by Clifford-indecomposability. Let \(h\) count these proper nonzero blocks. On the resource part, the pairing matrix for \(P\) differs in rank by at most \(k'\) from that for \(D'\); the latter is block diagonal. Independence of the \(L_i\)'s gives the third screen
\[
                         \pi_S\le 2^{k'/2}\gamma^h.
 \tag{2}
\]
Use \(2^{k'}\) instead if desired for wholly rational comparisons. This rank screen specifically rules out too many split resource blocks, not merely large cross-block ranks.

If (2) also fails to certify a small output, \(h=O(\log(D+1)+\log(1/\varepsilon))\) for bond bound \(D\). Reset these blocks to zero at additional rank cost at most \(2bh\). We have obtained a projection on **whole** input blocks within logarithmic rank of \(M\). The dimension argument on the rectangular Choi stabilizer from [the clean-ancilla note](FactorBalancedCleanAncillas.md) now applies verbatim, counting the number of physical resource qubits selected by that projection. It gives a logarithmic-rank Choi boundary for each relevant prescribed output prefix. Minimize the same submodular rank oracle on atomic input blocks and individual output qubits, obtaining nested boundary choices by uncrossing. Their input-qubit-count jumps remain logarithmic by the same \(|S|-s_S\) imbalance bound. Within any batch insert each bounded input block contiguously, which changes the intermediate cut ranks only by the logarithmic number of inserted qubits. This permits the exact contraction with the fixed entangled input tensors (each of constant size). In the marginal task the terminal complement contains whole blocks of residual inputs, so each Pauli expectation in its small cross kernel still factors, now by blocks. No factorization across unseen output qubits is assumed. The overlap screen cutoff is \(\varepsilon^4/D\) on \(\pi_S\); for the probability it is \(\varepsilon^2/D\), as proved in the earlier notes.

## 2. An exact certificate for cubic Boolean phase states

Take
\[
              |\psi_f\rangle=2^{-n/2}\sum_{x\in\mathbb F_2^n}(-1)^{f(x)}|x\rangle,
              \qquad \deg f\le3.
\]
Write \(T_f(u,d,v)\) for the alternating trilinear form of the cubic part, and \(B_d\) for the alternating matrix with \(u^T B_d v=T_f(d,u,v)\). Put \(g_d(x)=f(x+d)+f(x)\), a quadratic with polar matrix \(B_d\). Squaring its Walsh coefficient at \(e\) and changing the two variables to a position and their difference yields
\[
       t_{\psi_f}(d,e)
          =2^{-n}\sum_{v\in\ker B_d}(-1)^{g_d(v)+g_d(0)+e\cdot v}.
\]
Indeed summing the position forces the radical condition on that difference. Thus this function is \(2^{-\operatorname{rank}B_d}\) on an affine coset of \(\operatorname{im}B_d\), and zero elsewhere.

There is a Lagrangian label mixture **if and only if** there is a binary alternating matrix \(A\) with
\[
          v^T A d=f(d+v)+f(d)+f(v)+f(0)
                       \quad\text{whenever }B_dv=0 .
 \tag{3}
\]
Necessity: \(t_{\psi_f}(0,e)=0\) for every nonzero \(e\), so each positive-weight Lagrangian has trivial intersection with the pure-\(Z\) subspace. It is consequently the graph \(e=A d\) of a symmetric matrix. Its support must not hit a forbidden Pauli label; the preceding Fourier calculation imposes (3). Taking \(v=d\) gives \(d^T A d=0\) for all \(d\), requiring zero diagonal. Conversely if (3) holds, draw \(u\) uniformly and use the Lagrangian graph
\[
                                  e=(A+B_u)d.
\]
For each \(d\), the identity \(B_u d=B_d u\) makes the resulting \(e\) uniform on exactly the allowed affine coset. This proves sufficiency and explicitly realizes the mixture. The quadratic and lower terms of \(f\) incidentally just shift the solution \(A\) by their constant polar matrix (a Clifford phase); (3) does not give a polynomial-time search for a completion in arbitrary dimension.

For a **CCZ** block \(f(x)=x_1x_2x_3\) the choice \(A=0\) works: if \(d\ne0\) then \(B_d\) has rank two and radical \(\{0,d\}\), so (3) is immediate. These three-qubit blocks genuinely need not be product under Clifford. Every nonzero squared Pauli expectation other than the identity has value \(1/4\); real amplitudes also force \(t(d,e)=0\) when \(d\cdot e=1\). On any symplectic plane (one qubit after a Clifford), among the three nonzero labels at least one has \(d\cdot e=1\), since for an anticommuting pair \(v,w\) the quadratic value at \(v+w\) differs from the sum of the values at \(v,w\) by one. Its purity is at most \(3/4\), ruling out any full pure tensor split of the three-qubit block. The checker confirms that \(3/4\) is attained.

The companion finite checker constructs and verifies \(A\) for every homogeneous cubic Boolean polynomial up to five variables (1,044 cases including the zero-cubic cases in dimensions one and two). Quadratic and lower terms follow as above. At six variables consider
\[
              f=x_1x_2x_6+x_1x_3x_4+x_1x_4x_6+x_2x_5x_6+x_3x_4x_5.
\]
For the pairs of binary words \((d,v)\) encoded little-endian as integers
\[
        (8,2),\ (16,1),\ (19,9),\ (32,4),\ (33,21),\ (40,6),\ (41,23)
\]
all radical conditions \(B_dv=0\) hold. The seven alternating linear left-hand sides in (3) sum identically to zero, whereas their right-hand sides sum to one. This is a finite exact obstruction, proving that the mixture property for cubic phase states fails first at six qubits. It rules out this particular extension of a Pauli-purity comparison, not all simulation methods or all algebraic rewrites.

The [characteristic-distribution facts used in stabilizer testing](https://arxiv.org/abs/2410.21811) and [quadratic forms in the Clifford formalism](https://arxiv.org/abs/quant-ph/0304125) are established background. Here the novel use is a certificate for a deterministic cut receiver with genuinely entangled resource blocks and an exact cubic completion criterion for that certificate. No extrapolation from the finite cubic catalogue to a generic BQP compiler is made.

Run \(\texttt{python3 verify_factor_clifford_entangled_blocks.py}\) in normal mode for the exhaustive small cubic systems, independent Bell/Pauli characteristic sums, six-qubit inconsistency certificate, CCZ purity bound, and cut-purity identity for paired entangled blocks under Clifford circuits.
