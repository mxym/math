# Balanced Clifford product ports with clean ancillas and accessible postselection

The [balanced Clifford receiver](FactorBalancedCliffordPorts.md) assumes every input wire carries a pure product resource of fixed type with squared Bloch weights \(t_i\) satisfying
\[
 t_i(0)=1,\qquad t_i(u)>0,\qquad
 t_i(u)t_i(v)\le\eta t_i(u+v)\quad(u,v\ne0)
\]
for a fixed \(\eta<1\). Here the input may contain **arbitrarily many clean stabilizer ancillas** in addition to those resource wires, and the output is an arbitrary normalized product as before. The receiver remains deterministic polynomial time for inverse-polynomial additive accuracy at the unitary scale. This permits rectangular Clifford isometries. It also yields an explicit partial-postselection result: strip off uniformly random ancilla records, and the conditional amplitude is deterministically estimable when the residual probability of the actual nontrivial input projection is inverse polynomial. Uniform joint records under a fixed Clifford word require no residual input projection at all.

All circuits have explicit Clifford gate words and all nonstabilizer local input and output coefficients are from fixed finite algebraic alphabets. A clean input stabilized in another one-qubit basis is reduced to \(|0\rangle\) by a local Clifford. The number of resource inputs can be zero. This theorem neither covers exponentially improbable residual data postselection, nor supplies a gap-preserving reduction of arbitrary BQP to these ports.

## 1. Two purity screens on the expectation support

Let \(m\) be the number of balanced resource wires, \(a\) the number of ancillary zero wires, and \(N=m+a\). In binary Pauli space \(\mathbb F_2^{2N}\), let
\[
      R=\{\text{ancilla \(Z\) labels only}\},\qquad
      \Omega=R^\perp=\{\text{magic labels and ancilla \(Z\) labels, no ancilla \(X\)}\}.
\]
On \(\Omega\) squared Pauli expectations factor into the \(t_i\) on resource wires and 1 on each allowed ancillary label. Outside \(\Omega\) they are zero. Let \(F\) be the Clifford symplectic matrix. For a cut \(S\) on the output put \(P=F^{-1}D_S F\) and \(W_S=\operatorname{im}P,\ W_{\bar S}=\ker P\), as in the [earlier receiver](FactorBalancedCliffordPorts.md); \(P\) is a self-adjoint symplectic projection.

The purity on output \(S\) of the evolved product state is \(\pi_S=2^{-|S|}\sum_{u\in W_S\cap\Omega}t(u)\). Multiply with the equal complementary purity and use \(w=u+v\). Put \(\Omega_0=\{w\in\Omega:Pw\in\Omega\}\); the two summands remain in the expectation support exactly on \(\Omega_0\). Under the independent law \(\mu\) on \(\Omega\) with \(t_i/2\) at each resource qubit and a fair ancillary \(Z\)-label bit at each ancilla, we therefore have
\[
  \pi_S^2\le
     \mathbb E_{w\sim\mu}1_{\Omega_0}(w)\,
        \eta^{\,|\{i\ {\rm resource}:(Pw)_i\ne0,\ ((I-P)w)_i\ne0\}|}.
 \tag{1}
\]
The ancillary local weights in this identity are exactly 1 on allowed labels. All independent local blocks of \(\mu\) dominate a fixed \(\alpha>0\) multiple of their uniform law.

**Support screen.** Write \(r_0=\operatorname{codim}_{\Omega}\Omega_0\), the rank of the ancilla-\(X\) part of \(P\) restricted to \(\Omega\). For any rank-\(r_0\) linear condition on the product label space, choose \(r_0\) independent scalar pivot columns, in at least \(\lceil r_0/2\rceil\) distinct blocks. Choose one designated independent column in each such block. Refresh each listed block to uniform independently with probability \(\alpha\). Given the refreshed set and fixed other labels, the condition's probability is at most \(2^{-\#\text{refreshed}}\) by independence of the designated columns. Thus (1) gives \(\pi_S^2\le(1-\alpha/2)^{\lceil r_0/2\rceil}\). This detects entropy even in a circuit with only stabilizer input.

**Resource screen.** Let \(M\) be the resource-label rows of \(P|_\Omega\), with both bits in each resource column block and just the allowed \(Z\) bit in each ancillary column block. Greedily build an invertible submatrix with its distinct row/column blocks all disjoint: each row comes from a resource qubit, each column from any previously unused resource or ancillary input block other than that row block. Let \(r\) be the resulting size. Exactly the disjoint-block argument of the earlier balanced receiver applies: condition outside selected column blocks; the selected row blocks are zero with probability \(1/2\) independently, and on those the chosen nonzero scalar output bit forces both split labels to be nonzero. Refresh independent pivot column blocks, omitting the support indicator to get a valid bound. Therefore
\[
                           \pi_S^2\le(1-\alpha(1-\eta)/4)^r.
 \tag{2}
\]
The desired overlap with any product output is at most \(\pi_S^{1/4}\), so either screen can certify returning zero at the actual unitary tolerance. If neither does, both \(r_0,r=O(\log(1/\varepsilon))\).

## 2. Constructing an input cut despite the ancillas

The greedy pivot ending with \(r\) implies its unused off-block Schur entries vanish. As before, on unused row and column blocks absorb the intra-resource diagonal blocks into \(D\), supported on matching resource blocks, and use zero columns for the ancillary inputs. The off-block approximation has rank at most \(r\); all differences on used blocks add at most \(8r\). Thus \(k=\operatorname{rank}(M-D)\le9r\). Regard \(D\)'s square resource part as a block diagonal matrix.

Write \(C=P_{\rm res,res}\) on the full space. This square resource block is symplectically self-adjoint because \(P\) is. The ancillary-\(X\) rows from resource columns have rank at most \(r_0\), and the resource rows from ancillary-\(Z\) columns have rank at most \(k\) because \(D\) is zero there. Expanding the resource block of \(P^2=P\), the two mixed terms factor through precisely these two blocks, respectively. It follows that \(\operatorname{rank}(C^2-C)\le r_0+k\). Also \(\operatorname{rank}(C-D)\le k\), so
\[
             \operatorname{rank}(D^2-D)\le r_0+4k,\qquad
             \operatorname{rank}(D-D^*)\le2k.
\]
Bad blocks failing either equation number at most \(r_0+6k\). On good resource qubits, a self-adjoint idempotent two-by-two binary block is 0 or \(I\). Set the bad ones to zero and obtain a whole-resource-qubit projection \(D_I\) (still zero on ancillary columns) with
\[
                        k'=\operatorname{rank}(M-D_I)\le2r_0+13k.
 \tag{3}
\]

Let \(s_S=\dim(R\cap W_S)\) and \(s_{\bar S}=\dim(R\cap W_{\bar S})\). The codimension of \(W_S\cap\Omega\) in \(W_S\) is \(\dim P R=a-s_{\bar S}\): restricting the \(R\)-orthogonality equations to the nondegenerate subspace \(W_S\) uses its symplectic projection of \(R\). Thus
\[
 \dim(W_S\cap\Omega)=2|S|-s_S-r_0,\qquad
 r_0=a-s_S-s_{\bar S}.
\]
The second identity follows by adding the two restricted dimensions, since \(\Omega_0=(W_S\cap\Omega)\oplus(W_{\bar S}\cap\Omega)\). Project \(W_S\cap\Omega\) onto the resource labels; its dimension is
\(d_S'=2(|S|-s_S)-r_0\), since the discarded kernel has dimension \(s_S\). It equals the image of the resource-label map \(M\) restricted to \(\Omega_0\); the image over all of \(\Omega\) adds at most \(r_0\) dimensions. Together with (3) this gives
\[
                 -k' \le 2(|S|-s_S)-2|I|\le k'+r_0 .
 \tag{4}
\]

## 3. A scalable rectangular Choi contraction

Let \(V=U(I\otimes|0^a\rangle)\), an isometry from \(m\) resource qubits to \(N\) output qubits. Its **normalized** Choi state has \(m+N=2m+a\) qubits and stabilizer label space
\[
                      \{(v,F(v,z)):v\in\mathbb F_2^{2m},\ z\in R\}.
\]
Here \((v,z)\) identifies \(\Omega\), and \(z\) comprises ancillary \(Z\) bits; tensor transposition changes no labels modulo sign. In the cut \(I\cup S\) a supported Choi stabilizer corresponds to \(w\in W_S\cap\Omega\) whose resource coordinates outside \(I\) vanish. On this subspace \(Pw=w\), so the leakage of resource coordinates outside \(I\) is a quotient of \(M-D_I\). The supported dimension is at least \(2|S|-s_S-r_0-k'\). The Choi log Schmidt rank consequently satisfies
\[
 \sigma(I\cup S)\le |I|-|S|+s_S+r_0+k'
                     \le \tfrac32 k'+r_0
\]
by (4). Thus every output prefix for which the screens survive has some compatible small-width input choice.

As in the [earlier stabilizer Choi contraction](FactorBalancedCliffordPorts.md), minimize the submodular log-rank oracle at each fixed output prefix, using the inclusion-minimal minimizers, which are nested. Here the two ports have unequal lengths, but the relevant imbalance is corrected by \(s_S\). For any chosen input region \(J\), its supported stabilizer dimension is at most \(2|J|+s_S\) from resource projection, and at most \(2|S|-s_S-r_0\) from the output restriction. Therefore
\[
                  \bigl||J|-(|S|-s_S)\bigr|\le \sigma(J\cup S).
\]
As one output qubit is added, \(s_S\) increases by at most two (two coordinate functionals), so \(|S|-s_S\) changes by at most one. Hence only \(O(1+\log(1/\varepsilon))\) input qubits are inserted between successive nested prefixes, and every one-qubit intermediate cut still has logarithmic width. In the no-screen case, exact phase-preserving stabilizer overlap bases on the Choi prefixes give the contraction as in the earlier theorem; the overall amplitude multiplies the Choi overlap by \(2^{m/2}\) in exact arithmetic. This is again deterministic polynomial bit time. The stabilizer Choi state is explicitly prepared by \(m\) Bell pairs, \(a\) zeros and \(U\); no unknown decoder phases enter.

## 4. A uniform record is a free Clifford isometry, and a high-probability residual record is tractable

Fix one Clifford word followed by selecting a computational measurement record on \(g\) of its outputs. Include clean ancillary inputs as above. Pull back those \(g\) measured \(Z\) Paulis. The group \(G\) of their independent labels is commuting; signs are tracked for the particular record. Let \(G_0\) be the kernel of its ancillary \(X\)-flip map and \(d=\dim G_0\). Every nonidentity data Pauli has a nonzero expectation on the balanced input product. An input ancilla expectation vanishes exactly when its \(X\)-flip is nonzero. Hence the complete record law is exactly uniform **if and only if** \(G_0=0\), by the Fourier character expansion on the record bits. On such a record the compressed map \(K_\nu\) satisfies \(K_\nu^\dagger K_\nu=2^{-g}I\) as an operator on the resource register, since every nonidentity record character has a nonzero ancillary \(X\)-flip. Its normalized branch \(2^{g/2}K_\nu\) is a Clifford isometry.

More generally use an invertible binary relabeling of the measured output bits to choose a basis for \(G_0\) and an independent complementary basis. This relabeling is just a CNOT network on the measured outputs, and keeps the selected string a product basis vector. Project the kernel basis first; on the clean inputs this is a data-only commuting Pauli projector \(\Pi\), ignoring dependent identities or testing an inconsistent sign. The other \(g-d\) record constraints have independent ancillary flips, so their guaranteed factor is \(2^{-(g-d)/2}\) in amplitude. After removing those flags the normalized map is a Clifford isometry \(V_\nu\) on all data; the \(G_0\) output flags may still be paired with their selected product basis vector in the final overlap. The original normalized conditional scalar therefore has the form
\[
                  \frac{\langle\phi_\nu|V_\nu\Pi|\psi\rangle}
                       {\sqrt{\langle\psi|\Pi|\psi\rangle}} .
 \tag{5}
\]
The remaining flags are included in the product bra \(\phi_\nu\). A normalized stabilizer isometry can be found from its projected Choi tableau: decode the output-only stabilizer subgroup, read the induced logical Clifford from the input-output stabilizer generators, and fix its phase against the exact Choi preparation and projection. The scalar from projecting just the independent-flip flags was known and nonzero, so all these stabilizer operations are exact.

Let \(d'\) be the rank of the nontrivial data Pauli conditions defining a nonzero \(\Pi\). Put \(\mu<1\) a fixed upper bound for the modulus of any nonidentity local Bloch component in the balanced alphabet. In its stabilizer sum, choose \(d'\) independent binary coordinate functions on the \(d'\)-dimensional group; their locations use at least \(d'/2\) different resource qubits. Ignore all but one selected coordinate per such qubit. Under a uniformly chosen group element these designated bits are independent fair bits, and each nonzero designated bit implies the corresponding local Pauli is nonidentity. Taking absolute values of the stabilizer sum gives
\[
                 \langle\psi|\Pi|\psi\rangle
                    \le ((1+\mu)/2)^{\lceil d'/2\rceil}.
\]
Thus if the residual scalar probability in (5) is inverse polynomial, \(d'=O(\log n)\), where \(n\) denotes input length. Expand \(\Pi\) into its \(2^{d'}\) signed Pauli terms. The denominator is computed by their exact product expectations. Each numerator term is covered by the established isometry receiver, since a Pauli on the input only changes local signs of Bloch components. The conditioned overlap is then computable to additive precision in deterministic polynomial time under the stated inverse-polynomial residual bound. Equivalently its runtime can be parameterized as polynomial in the inverse of that residual probability with constants depending on the alphabet.

A distinction matters: a pure teleportation flag can cost exponentially small **raw** probability without being an obstruction here, because its entire uniform rank factor is removed. But arbitrary adaptive injection with genuinely biased, exponentially constraining data checks need not satisfy the **residual** promise. For a fixed adaptive record our theorem can be applied after deferring its particular Clifford-controlled word to flags, not by assuming the same Clifford is used for every possible record. No general deterministic BQP compiler or arbitrary postselection simulator is implied.

## 5. A normalized low-bond output bra, and sparse exceptional input wires

The unitary-scale receiver of §§1–3 also accepts a normalized open-boundary matrix product state on the outputs, given in its own specified site order with bond dimension at most \(D\). Across each prefix in that order the target has Schmidt rank at most \(D\). If the evolved input has reduced eigenvalues \(\lambda_1\ge\lambda_2\ge\cdots\), the square of their overlap is at most \(\sum_{i\le D}\lambda_i\), by Schmidt truncation. Cauchy--Schwarz bounds this by \(\sqrt{D\pi_S}\). Thus
\[
                   |\langle\phi_{\mathrm{MPS}}|U|\psi,0^a\rangle|
                          \le D^{1/4}(\pi_S^2)^{1/8}.
\]
Use the same screens with cutoff \(\varepsilon^8/D^2\) on squared purity. In the exact branch the logarithmic cut widths become \(O(\log D+\log(1/\varepsilon))\). The nested Choi ordering **preserves** the specified output order, so when a new output qubit is contracted, carry the target's MPS virtual index as well as the Choi index. This gives deterministic polynomial time in the MPS description size and \(1/\varepsilon\). Under fixed algebraic number-field coefficients of polynomial bit length all contractions are exact before final rounding. A concrete output is the normalized uniform Dicke state of weight \(q\): its weight counter, using zeros instead of ones if more economical, has \(D=\min(q,N-q)+1\). Retain the positive scalar \(1/\sqrt{\binom{N}{q}}\) separately, or use its quadratic algebraic extension for the final normalization; it has polynomial bit complexity. The unnormalized counter by itself is not the output state in the screening bound.

Up to \(k\) additional product input wires may also carry arbitrary individual pure algebraic states instead of the balanced profile, at multiplicative cost \(2^{O(k)}\). Choose a fixed balanced unit vector and its orthogonal unit vector, whose Bloch vectors are opposite and whose squared profiles coincide. Expand each exceptional wire in that basis. The sum of absolute coefficients of the \(2^k\) combined terms is at most \(2^{k/2}\). Evaluate every term using the unitary-scale receiver to tolerance \(\varepsilon/2^k\). The result remains polynomial when \(k=O(\log n)\) in input length. This linear combination alone does **not** transfer the exact record-uniformity criterion to such input exceptions, or guarantee any residual postselection probability.

Run \(\texttt{python3 verify_factor_balanced_clean_ancillas.py}\) in normal mode. It verifies the two cut screens and dimension formulas against dense Clifford simulation with actual clean inputs, independently checks rectangular Choi ranks and nested cut minima on small examples, and checks the exact record uniformity criterion.
