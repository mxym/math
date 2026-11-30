# The complete symmetric-sector density block at a static Clifford readout

The [marginal Clifford receiver](FactorCliffordMixedPorts.md), including the [arbitrary bounded resource blocks](FactorArbitraryCliffordBlocks.md) extension, can read a whole output subspace at once, not merely one normalized MPS effect. Here is the concrete symmetric-sector case.

Given a fixed-alphabet independent bounded-block source, clean ancillas, a static Clifford, and a specified set \(M\) of \(s\) measured output positions, let \(\rho_M\) be the output marginal on those positions. For the normalized Dicke states \(|D_a\rangle\) of \(a\) ones, return the matrix
\[
                   A_{ab}=\langle D_a|\rho_M|D_b\rangle,
                          \qquad 0\le a,b\le s,
\]
to additive error \(\varepsilon\) in **trace norm**, in deterministic polynomial bit time. This is a subnormalized density block of size \(s+1\). It contains all coherences between different Dicke weights and never enumerates the unseen outputs. The true trace is the probability of the symmetric sector. The statement is not a relative approximation when that event is exponentially small.

## 1. A joint exclusion screen

Let \(P_M\) be the symmetric projector on all of \(M\). For any prefix \(S\subseteq M\) in a chosen measured-site order, every vector in the range of \(P_M\) is symmetric under permutations within \(S\), so
\[
                        P_M\le P_{\mathrm{sym}}(S)\otimes I_{M\setminus S}.
\]
Let \(\pi_S=\operatorname{tr}(\rho_S^2)\), the actual pure-output cut purity where all other wires are traced. Since \(P_{\mathrm{sym}}(S)\) has rank \(|S|+1\),
\[
       \operatorname{tr} A=\operatorname{tr}(P_M\rho_M)
       \le \operatorname{tr}(P_{\mathrm{sym}}(S)\rho_S)
       \le \sqrt{(|S|+1)\pi_S}.
\]
Thus any prefix purity certified at most \(\varepsilon^2/(|S|+1)\) permits the single answer zero. The matrix \(A\) is positive semidefinite, so the resulting trace-norm error is its trace, not \((s+1)\) multiplied by a separately estimated entry error. This screen quantifies the full coherent block even though all its diagonal and off-diagonal pieces are returned together.

## 2. The open counter and one right co-kernel

If no prefix screens, use the preceding marginal construction for those purity thresholds to obtain logarithmic-width nested cuts of the normalized stabilizer Choi state, preserving the output order on \(M\). For bounded input blocks they use whole input blocks, and independently placed clean wires are handled as in the rectangular analysis. The thresholds have logarithms bounded by \(O(\log(s+1)+\log(1/\varepsilon))\). These cuts depend on the source, the output prefix, and its threshold, not on \(a\) or \(b\). Thus one contraction can keep its Dicke index open.

At the terminal cut \(I\cup M:J\cup W\), where \(W\) is the genuinely unseen output and \(I,J\) partition the resource inputs, write the flat signed Choi Schmidt sum
\[
                     |J(V)\rangle=\chi^{-1/2}\sum_j |a_j\rangle|b_j\rangle.
\]
The state of the whole output is obtained by contraction with the conjugate resource input and multiplication by \(2^{m/2}\), where \(m\) counts resource input qubits (clean ones are already part of the isometry). On the left, use the unnormalized count tensor that advances \(c\) to \(c+z\) on output bit \(z\), starts at \(c=0\), and leaves the final count \(a\) *open*. Its bond is at most \(s+1\), and it gives all
\[
       u_{j,a}'=\left\langle\overline\psi_I,\sum_{|z|=a}|z\rangle\ \middle|\ a_j\right\rangle
\]
in the same exact phase-preserving left contraction. Here the ket \(\sum_{|z|=a}|z\rangle\) is the unnormalized Dicke vector. Write \(v_j=(\langle\overline\psi_J|\otimes I)|b_j\rangle\). The right cross co-kernel \(K_{j,k}=\langle v_k|v_j\rangle\) is exactly the one previously evaluated from a small affine Pauli coset on the right input, with the actual unseen outputs traced. It is independent of either Dicke weight and is computed only once.

In particular if \(\eta_a=(\langle D_a|\otimes I)|\Psi\rangle\) is the unmeasured ket from weight \(a\), then \(A_{ab}=\langle\eta_b|\eta_a\rangle\) (not the other conjugate). Hence the exact entry is
\[
    A_{ab}= \frac{2^m}{\chi\sqrt{\binom{s}{a}\binom{s}{b}}}
                 \sum_{j,k} u'_{j,a}\ \overline{u'_{k,b}}\ K_{j,k}.
\]
All unnormalized contractions precede the distinct square roots. Each entry can be stored as a fixed-field algebraic number divided by its specified positive integer square root. It is unnecessary to form a common number field containing the square roots for every weight. If a numerical matrix is required, approximate each complex entry with error at most \(\varepsilon/(s+1)^2\) and store conjugate pairs consistently. For an error matrix \(E\) of size \(L=s+1\), \(\|E\|_1\le\sqrt L\|E\|_F\le L^{3/2}\max_{a,b}|E_{ab}|\). This gives the stated trace-norm guarantee. All integers and field elements have polynomial bit length. With a promised inverse-polynomial lower bound on the symmetric-sector probability, choose the exclusion threshold below it; the same exact matrix also gives the normalized symmetric density block by dividing by its (nonzero) trace.

The same argument works for a supplied polynomial-sized orthonormal family of normalized MPS in one common output order and polynomial bond bound \(D\): the span of all their prefix Schmidt left supports at each prefix has rank at most \((\#\text{states})D\). The family's projector is bounded by that prefix support projector tensored with identity. Thus use the same screen and only a polynomial-sized open family index or direct sum of its left tensors. This adds no general high-rank output test and no compiler for arbitrary \(P\) versus \(BQP\).

Run \(\texttt{python3 verify_factor_dicke_density_block.py}\) in normal mode. It independently compares complete complex off-diagonal entries against a direct dense reduction, with complex resources and actual unseen wires. It uses an exact port factorization to check the left open counter and the reusable right Gram, and checks the joint trace bound at every measured prefix, including genuine zero-allowed cases. This finite verifier does not implement the already established scalable Choi-rank algorithm.
