# Prefix-Clifford angle corrections for commuting-dilation readout

A sharper correction space for the [ordered commuting dilation](FactorOrderedPauliCommutingDilation.md) and its [input-stabilizer correction](FactorCommutingOutcomeCorrections.md). An auxiliary outcome flips a pattern of signs on the original Pauli-rotation angles. A correction can use not only an input stabilizer but also an output Clifford, provided the two signed prefixes remain Clifford-related at every step and the output Clifford preserves the final Pauli label. The activation constraints are linear. The potentially quadratic angle signs linearize exactly in the relevant outcome coset. The resulting correction space, sign, and character indices are all uniformly computable in polynomial time.

## Setting and result

Use **chronological** order in this note: \(U_i=R_i\cdots R_1\) with \(R_j=\exp(i\theta_jP_j)\). Each nonidentity Hermitian Pauli \(P_j\) has binary symplectic label \(p_j\), and \(\theta_j\) is an odd multiple of \(\pi/8\). General Clifford+T circuits can be put in this form by conjugating axes and absorbing a final Clifford into the output. Let \(P_{m+1}=O\) be the Pauli observable. Define \(F\) by \(F_{ji}=[p_j,p_i]_{\mathrm{sp}}\) for \(1\le j<i\le m\), and zero otherwise. It is the strict upper triangle in chronological coordinates, equivalent to the strict lower triangle of the prior notes by reversing the index order. Let \(R=\operatorname{row}(F)\), \(r=\dim R\), \(T\) be the input-stabilizer angle-flip space, and \(A=R+T\).

There is a polynomial-time algorithm that computes a subspace \(B\le R\) and one sign character on it, or certifies that the readout is identically zero on the auxiliary branch space. Exactly the shifts in \(B\) admit correction by an input stabilizer followed by a full-prefix Clifford frame whose final member fixes the output Pauli label. The construction gives
\[
  d'=r-\dim B \ \le\ r-\dim(R\cap T).
\]
The exact physical branch-conditioning probability is \(2^{-d'}\) and the conditional decision gap is unaltered. At most \(2^{d'}\) explicit Clifford overlaps recover the source expectation; finding and evaluating the full list takes \(2^{d'}\operatorname{poly}(N)\) deterministic bit time. This covers all profiles in the canonical branch space satisfying the stated correction model. It is not a lower bound against arbitrary output-specific correction or arbitrary recompilation.

## 1. Why the activation variables are linear

Write \(U_i^\tau\) for the prefix with angle signs flipped by \(\tau\). The exact relative frame for a further shift \(b\) is \(C_i=U_i^{\tau+b}(U_i^\tau)^\dagger\), starting at \(C_0=I\). If \(C_{i-1}\) is Clifford, then \(C_i\) is Clifford precisely when \(C_{i-1}\) preserves the label \(p_i\). Sufficiency holds because the two rotations then differ by either zero or twice the original angle. For necessity, if the transported label is \(q\ne p_i\), the new factor multiplying the old frame is the product of odd \(\pi/8\) rotations about distinct nonzero Pauli labels \(p_i,q\). Pick a Pauli commuting with the left rotation and anticommuting with the right rotation (the two independent linear commutator constraints can be solved). Its conjugate under the product has two nonzero distinct Pauli terms, so the product is not Clifford.

When the label is preserved, define \(s_i\) by \(C_{i-1}P_iC_{i-1}^\dagger=(-1)^{s_i}P_i\), and let \(e_i=b_i+s_i\) in \(\mathbb F_2\). With \(D_i^\tau=\exp(-2i(-1)^{\tau_i}\theta_i P_i)\), direct substitution gives \(C_i=C_{i-1}(D_i^\tau)^{e_i}\). Write \(p_j^\sharp(x)=[p_j,x]_{\mathrm{sp}}\). A quarter-turn Pauli Clifford induces the transvection \(I+p_jp_j^\sharp\). If \(S_{i-1}\) is the binary matrix of the frame, then
\[
 S_i=S_{i-1}(I+e_i p_ip_i^\sharp)
    =I+\sum_{j\le i}e_jp_jp_j^\sharp,
\]
using \(S_{i-1}p_i=p_i\). So the complete allowed activation space is
\[
 E=\left\{e:\sum_{j<i}e_j[p_j,p_i]_{\mathrm{sp}}p_j=0
                    \quad(1\le i\le m+1)\right\}.
\]
The final relation requires the output label to be fixed. These are homogeneous linear constraints. Conversely for \(e\in E\), take the product of the indicated \(D_j^\tau\), read its signs \(s_i^\tau(e)\) on \(P_i\) at each preceding prefix, and set \(b^\tau(e)_i=e_i+s_i^\tau(e)\). It indeed defines the exact relative frames, and every allowed \(b\) is obtained uniquely, since \(e_i\) is determined by \(b_i\) and earlier \(e\)'s. Write \(\epsilon^\tau(e)=s_{m+1}^\tau(e)\) for the final sign on \(O\). These signs individually take polynomial time by direct signed Pauli conjugation.

## 2. Sign polarization and invariance under prior flips

For \(e\in E\), every frame matrix is \(S_j=I+N_j\), where \(N_j=\sum_{k\le j} e_k p_kp_k^\sharp\) is self-adjoint for the symplectic form. Since \(S_j\) is symplectic and self-adjoint, \(S_j^{-1}=S_j\). In computing \(C_{i-1}^\dagger P_i C_{i-1}\), the inverse \(D_j^\tau\) conjugations act in order \(j=1,\ldots,i-1\). Just before step \(j\), the Pauli label is \(S_{j-1}^{-1}p_i\), which has pairing \([p_j,p_i]_{\mathrm{sp}}\) with \(p_j\) since \(S_{j-1}p_j=p_j\). Thus if \(g_{ji}=[p_j,p_i]_{\mathrm{sp}}\), the signed conjugate is the reverse-ordered product of factors
\[
 (i\eta_j(-1)^{\tau_j}P_j)^{e_j g_{ji}},\qquad j<i,
\]
multiplying \(P_i\), where \(\eta_j\in\{+1,-1\}\) is fixed by the odd angle. The product is a scalar sign because \(e\in E\). The same sign is obtained using forward conjugation, since the label is fixed.

At \(\tau=0\), compare products for \(e,f,e+f\). Each repeated factor contributes one minus sign because \((i\eta_jP_j)^2=-I\). All exchange signs cancel: the exponent from moving the two reverse-ordered words together is a sum over \(j<k<i\) of \(e_j f_k g_{ji}g_{ki}g_{jk}\), and for each \(k\) the sum over \(j<k\) is zero by the \(k\)-th relation on \(e\), paired with \(p_i\). Therefore, writing \(b=b^0\),
\[
 b(e+f)+b(e)+b(f)=\sum_j e_jf_j F_{j,*}\ \in R.
\]
The image of \(b(e)\) in the quotient \(\mathbb F_2^m/A\) is thus an exactly linear map even when \(b\) is not linear on all of \(E\).

Also, every \(s_i^\tau(e)\) differs from \(s_i^0(e)\) by \(\sum_{j<i}\tau_j e_jg_{ji}\), including for \(i=m+1\). If \(\tau=\sigma(c)\in T\), this is zero by pairing \(c\) with the \(i\)-th relation. If \(\tau=F_{k,*}\in R\), only indices \(k<j<i\) contribute. Pairing the \(i\)-th relation with \(p_k\) shows that the full sum over \(j<i\) is zero, and pairing the \(k\)-th relation with \(p_i\) shows that its sub-sum over \(j<k\) is already zero. Thus the sum over \(k<j<i\) is zero too. This proves
\[
 b^\tau(e)=b^0(e),\qquad \epsilon^\tau(e)=\epsilon^0(e)
              \quad(\tau\in A,\ e\in E).
\]

## 3. Why the actual correction lookup is linear

Let \(E_A=\{e\in E:b(e)\in A\}\), the kernel of the computable quotient linear map above. On this kernel, \(b\) and \(\epsilon=\epsilon^0\) are genuinely linear, not just linear modulo \(A\). For \(e,f\in E_A\), compose the prefix frames for shift \(b(e)\) at baseline \(0\) with those for shift \(b(f)\) at baseline \(b(e)\). The preceding invariance gives valid prefix frames for \(b(e)+b(f)\), with output sign \(\epsilon(e)+\epsilon(f)\). To identify its activation vector, note
\[
 N_i(e)N_i(f)=0.
\]
In its double expansion, the terms \(j<k\) vanish for each \(k\) by the relation on \(e\) at \(k\); the terms \(j>k\) vanish for each \(j\) by the relation on \(f\) at \(j\); the diagonal vanishes by the alternating pairing. Composing the symplectic matrices of the two frames therefore gives \(I+N_i(e+f)\) at every prefix. Taking the difference of successive \(N_i\)'s recovers \(e_i+f_i\) because each \(p_i\ne0\). The unique activation vector of the composed frame is \(e+f\), which proves both linearities.

Now compute, by binary elimination,
\[
 B=R\cap\big(T+b(E_A)\big).
\]
These are exactly the combined-correctable canonical outcome shifts: if a canonical profile is a sum of a stabilizer shift and a prefix-frame shift, the latter necessarily lies in \(A\). To compute \(E_A\), evaluate \(b\) on a basis of \(E\) and project those values modulo \(A\); to compute \(b(E_A)\) and \(\epsilon\) evaluate on a basis of \(E_A\). No enumeration of \(E\) is required. If \(b_*=t+b(e)\in B\), compute a linear lift to an input stabilizer \(c\) with \(\sigma(c)=t\) and \(e\in E_A\). Conjugating by \(c\) gives output sign \([c,O]_{\mathrm{sp}}\), and the subsequent prefix frame adds \(\epsilon(e)\). This holds for every baseline \(\tau\in R\): the intermediate baseline is \(\tau+t\in A\). If a different lift gives a different total sign, the two identities force the readout to vanish on every branch, a condition which can be checked by linear elimination on the lift kernel. Otherwise the sign is a well-defined character on \(B\).

In the commuting dilation, ancillary outcomes give each profile in \(R\) exactly once, uniformly. Condition only on the \(d'\) parity equations selecting \(B\), and sign-correct by its known character. The Fourier spectrum of the branch expectation is confined to the corresponding affine dual space of dimension \(d'\), by the translation identity just proved. As in the preceding note its individual terms are exactly Clifford overlaps, and their sum recovers the original expectation. The index affine space is directly computed, so the stated bit bound accounts for both retrieval and evaluation.

## Examples, prior work, and limits

For an example with nonzero gap where no single source rotation can simply be deleted, use three data qubits, input |000>, all angles \(\pi/8\), and the following chronological axes, written as triples \((x,z,k)\) for \(i^k X^xZ^z\) with binary masks denoted by integers:
\[
 (2,3,1), (1,1,1), (0,7,0), (6,1,0), (3,4,0),
 (5,6,1), (6,5,1);
 \qquad O=(4,0,0).
\]
The outcome rank is 3, \(R\cap T=\{0,50\}\), and \(B=\{0,28,46,50\}\), with profiles again written as integer bit masks in chronological order. Specifically \(E=\{0,116\}\), \(b(116)=116\), and its frame sign is one; one stabilizer shift compensates it. The exponent drops from 2 to 1, and the source expectation is \(1/(2\sqrt2)>1/3\). Each single-gate deletion changes that expectation, as the exact verifier confirms. In the other direction, alternating X and Z on one qubit forces every nonfinal activation bit to zero at the next axis, and an output anticommuting with the last axis forces the last bit to zero. The outcome rank is \(m-1\) and the input-stabilizer space at most one-dimensional; the resulting \(d'\) can be arbitrarily large, although the circuit itself has an elementary one-qubit simulation.

Clifford frame propagation itself is standard (Chamberland, Iyer and Poulin, [Quantum 2, 43](https://quantum-journal.org/papers/q-2018-01-04-43/)); parity-flow formalisms also track evolving Pauli labels (Klaver et al., [arXiv:2505.09468](https://arxiv.org/abs/2505.09468)). Here the quantitative claim is the linearization of **all** fixed-mask, prefix-Clifford corrections on \(R+T\), with no active quantum feedback or assumption of clean ancillas, and the resulting exact residual readout width. It does not say that a frame must stay Clifford at every prefix if a correction is possible by other means. In particular no low-width compiler for arbitrary BQP circuits is proved.

Replay: run python3 verify_factor_prefix_clifford_corrections.py (normal mode; uses exact Pauli and overlap helpers from the first note). It compares activation constraints to direct signed conjugation, tests covariance on translated baselines and the quotient-polar identity, and checks the resulting Fourier support against direct ideal Heisenberg readouts. It includes an explicit genuinely nonlinear \(b\) before restricting to \(E_A\), as well as the strict finite gap example above.
