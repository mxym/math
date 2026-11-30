# Coherent residual states and cross overlaps after low-bond Clifford projections

The [static Clifford marginal estimator](FactorCliffordMixedPorts.md) traces all unmeasured output wires. The same analysis can keep the **coherent unmeasured state** in a short explicit form. Assume a Clifford word/isometry \(V\) with resource input a product of the fixed single-qubit or bounded entangled blocks supported by [the characteristic-mixture receiver](FactorCliffordEntangledBlocks.md), plus clean ancillas. Specify a normalized MPS \(|\phi_M\rangle\) of bond \(D\) on a selected subset \(M\). Put
\[
                 |\eta\rangle=(\langle\phi_M|\otimes I_{\bar M})V|\psi\rangle .
\]
For a norm tolerance \(0<\tau\le1\), in deterministic polynomial bit time in the input size, \(D\), and \(1/\tau\), the algorithm does one of the following:
   
* certifies \(\|\eta\|\le\tau\), so the zero state is a valid approximation;
* produces an **exact coherent sum** for \(\eta\), after adjoining at most logarithmically many zero output qubits, of polynomially many normalized Clifford-isometry images of products of resource blocks, with polynomial total absolute coefficient mass.

The state sum is not a mixture and keeps its phases. As an application, given *two different* such static Clifford sources and two independently specified low-bond MPS bras on the same selected outputs \(M\), the complex overlap of the two remaining states is deterministically additively estimable in polynomial time at the original unitary scale. The two sources may use different input widths, different product profiles, different Clifford words, and different target MPS site orders on \(M\). A shared order or joint low-rank cut of their combined graph is not required.

## 1. The screen and the quantitative left coefficients

The [previous marginal screen](FactorCliffordMixedPorts.md) gives \(\|\eta\|^2\le\sqrt{D\pi_S}\) for each prefix \(S\subseteq M\) of the MPS. Use cutoff \(\pi_S\le\tau^4/D\) to certify \(\|\eta\|\le\tau\). If no such screen applies, the earlier rank bounds and nested order give an **exact** logarithmic-rank terminal Choi cut \(L=I\cup M\), where \(I\) comprises some whole resource input blocks. Write \(J\) for the remaining resource blocks and \(W=\bar M\) for the unmeasured outputs. Let \(m=|I|+|J|\) count resource qubits, excluding initial clean ancillas, and let \(\chi\) be the terminal Choi Schmidt dimension. We obtain a signed orthonormal stabilizer basis at the left and exact coefficients
\[
  |J(V)\rangle=\chi^{-1/2}\sum_{j=1}^\chi |a_j\rangle_{I,M}|b_j\rangle_{J,W},
       \qquad u_j=\langle\bar\psi_I,\phi_M|a_j\rangle.
 \tag{1}
\]
The \(u_j\)'s are computed by the exact left contraction; the \(b_j\)'s by stabilizer projection with their relative phases as in that note. Flat Schmidt normalization is crucial.

Since \(V\) is an isometry, the normalized Choi state has maximally mixed input marginal. Summing the squared overlaps with the rank-one projector on \(\bar\psi_I,\phi_M\), which is dominated by \(|\bar\psi_I\rangle\langle\bar\psi_I|\otimes I_M\), gives
\[
                             \sum_j |u_j|^2\le \chi\,2^{-|I|}.
 \tag{2}
\]
On the right, every reduced stabilizer state of \(b_j\) on \(J\) has maximum eigenvalue at most \(\chi\,2^{-|J|}\) by the same maximally mixed input marginal. If \(q_j\) is its log Schmidt rank across \(J:W\), its nonzero eigenvalues are \(2^{-q_j}\). Thus
\[
                    d_j:=|J|-q_j\le\log_2\chi .
 \tag{3}
\]
This bound concerns the *remaining input* code, not the entanglement of the full unmeasured output.

## 2. Turning each right state into Clifford atoms

Regard the pure stabilizer state \(b_j\) as the unnormalized Choi matrix of a map from \(J\) to \(W\) (that is, its tensor entries themselves are the matrix entries). By the [bipartite stabilizer normal form](https://arxiv.org/abs/quant-ph/0406168), local Cliffords on these two sides turn \(b_j\) into \(q_j\) Bell pairs and local zero states. The signed local decoders and pairs are built by binary linear algebra; an overall phase, if needed, is recovered by an exact stabilizer overlap with the actual projected Choi vector. Transpose the input decoder because the input is a reference factor. The map therefore equals \(2^{-q_j/2}\) times a Clifford isometry on the rank-\(2^{q_j}\) input stabilizer code with projector \(\Pi_j\). This \(\Pi_j\) is the transpose of the reduced-support projector on the Choi input side, so its signs are the appropriate ones for acting on \(\psi_J\), not \(\bar\psi_J\).

If needed adjoin \(\Delta=\max(0,|J|-|W|)\) clean output qubits, satisfying \(\Delta\le d_j\le\log_2\chi\). Then extend the code isometry to an actual Clifford isometry \(V_j\) on all \(|J|\) input qubits: after decoding, send the \(q_j\) logical input wires to their designated logical output slots and the \(d_j\) code syndrome input qubits, on their fixed zero sectors, to distinct additional slots among the output zero wires. Apply the output decoder's inverse on the original output positions. This leaves the adjoined qubits zero on the designated code input, and gives a polynomial-size Clifford circuit on the enlarged output register. The equality on arbitrary input is thus
\[
         (\langle\bar\psi_J|\otimes I)|b_j\rangle
                  =2^{-q_j/2}V_j\Pi_j|\psi_J\rangle
\]
with the understood appended zeros. There is no postselection norm missing from this identity.

The code projector \(\Pi_j\) is the uniform sum of its \(2^{d_j}\) signed Pauli stabilizers. When each term acts on a product of blocks, the output is still a product of the same-size blocks. Add this finite set of Pauli images to the fixed alphabet if necessary: squared Pauli labels and the mixture certificate are unchanged. Each term \(V_j P|\psi_J\rangle\) has norm 1. Equations (1)–(3), together with the Choi scale \(2^{m/2}\) for the original isometry, give the explicit coherent sum
\[
              |\eta,0^\Delta\rangle
                  =\sum_{j=1}^{\chi} c_j V_j\Pi_j|\psi_J\rangle,\qquad
             c_j=\frac{2^{(m-q_j)/2}}{\sqrt{\chi}}\,u_j .
 \tag{4}
\]
There are at most \(\chi^2\) atoms after expanding all projectors. Their absolute coefficient mass is no more than \(\sum_j |c_j|\). By (2) and (3),
\[
             \sum_j |c_j|^2
                 \le 2^{m-|J|}\sum_j|u_j|^2
                 \le \chi,\qquad
             \sum_j |c_j|\le\chi .
\]
For the first bound use \(2^{-q_j}\le\chi\,2^{-|J|}\) for every \(j\). This is why the exponential-looking Choi coefficient scale does not require exponentially precise estimates of the final atom overlaps. The \(u_j\) and all coefficients in (4) are computed in exact algebraic arithmetic with polynomial bit lengths before any approximation.

## 3. Cross estimates and what remains outside the receiver

For two sources apply the screen to each with \(\tau=\varepsilon\) (or smaller). The unmeasured states have norm at most 1, so dropping a screened state incurs at most \(\varepsilon\) absolute error on the desired overlap. Otherwise they each have the short representation (4). Pad to a common number of extra zero output wires. An inner product of two individual atoms is of the form
\[
                 \langle\psi_1,0|C_1^\dagger C_2|\psi_2,0\rangle
\]
for explicit Clifford circuits \(C_1,C_2\) on the common register and resource products on both ports. The left product of bounded blocks is an MPS of fixed bond in an order grouping those blocks; the right resource product is exactly of the type of the [general receiver](FactorCliffordEntangledBlocks.md). Estimate each atom kernel to accuracy \(\varepsilon/(\chi_1\chi_2)\), since the two independently constructed absolute coefficient masses multiply to at most \(\chi_1\chi_2\). Combining polynomially many estimates gives the cross-overlap claim. The earlier marginal receiver's simple Pauli coset kernel is a more specialized shortcut when the two sources and bras coincide.

One consequence is a coherent signed expectation followed by a fixed selected record: if a quadratic Boolean phase on measured computational output labels is needed on one side of a selected MPS effect, insert its diagonal Clifford on that side and use the cross receiver. Another is an explicit resource description for an inverse-polynomial-probability conditional state, after approximating its non-small norm with the marginal receiver and rescaling (4) to the requested accuracy. The construction does not assert an efficiently maintained coefficient mass through polynomially many arbitrary adaptive projections. In particular it does not make exponentially small magic-state injection records inexpensive after their true **data** normalization. The exact finite checker reconstructs coherent residual vectors and verifies the coefficient norm bounds using explicit small Choi reduced supports independently of the proposed large-circuit decoder.

Run \(\texttt{python3 verify_factor_clifford_coherent_ports.py}\) in normal mode. It tests full coherent vector replays, not merely Born probabilities or absolute values. Neither the result nor the finite tests supply a general unit-scale BQP compiler.
