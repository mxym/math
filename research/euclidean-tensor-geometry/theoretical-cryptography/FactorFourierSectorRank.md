# Fourier-sector stabilizer filters and the cost of rank-padding Pauli circuits

A named angle occurs once in this note, with a separate angle for each non-Clifford rotation. In a Clifford–Pauli circuit this gives a Fourier density operator for each vector in \(\{-1,0,1\}^t\). The operators have efficiently accessible singular spectra. For Clifford+\(T\) target angles one can also evaluate an entire **support sector**, summing all its signs coherently without enumerating them. A separate sharp bound quantifies the loss if a compiler raises the binary branch rank while trying to preserve the independent-angle response. None of these claims gives a polynomial bound on the number of relevant supports for general BQP or proves \(P=BQP\).

## 1. The signed Fourier density is a doubled stabilizer vector

Let the input be pure stabilizer, fixed intervening gates Clifford, angle \(i\) act by \(U_i(\theta_i)=e^{-i\theta_i P_i/2}\) with signed Hermitian Pauli \(P_i\), and \(\rho(\theta)\) denote the circuit's final density. Write \(\rho(\theta)=\sum_\sigma B_\sigma e^{i\sigma\cdot\theta}\). Left-first vectorization sends \(|a\rangle\langle b|\) to \(|a\rangle|\overline b\rangle\); left/right multiplication by \(A,B\) becomes \(A\otimes B^{\mathsf T}\). Denote \(\Pi_\pm=(I\pm P_i)/2\). On the doubled space the three local Fourier maps are
\[
\begin{array}{c|c}
\sigma_i & \text{map on the vectorized density}\\ \hline
 0 & (I+P_i\otimes P_i^{\mathsf T})/2\\
 +1&\Pi_-\otimes\Pi_+^{\mathsf T}\\
 -1&\Pi_+\otimes\Pi_-^{\mathsf T}.
\end{array}
\]
They follow by taking the eigenvalue difference in \(U_iW U_i^\dagger\). An intervening Clifford is \(C\otimes\overline C\). Thus \(|B_\sigma\rangle\rangle\) is obtained from a normalized stabilizer vector by at most \(2t\) specified-outcome Pauli projectors and Cliffords, and is zero or an unnormalized pure stabilizer vector. If exactly \(e\) projected outcomes had conditional probability \(1/2\), its squared Hilbert–Schmidt norm is \(2^{-e}\). This count refers to the projected computation, not to probability of obtaining a computational output on the original circuit.

Let \(r\) be the base-two logarithm of the normalized doubled state's Schmidt rank across the left/right split. This too is found by a tableau and binary elimination: the subgroup of stabilizers supported on the left gives the reduced normalized projector, whose rank is \(2^{q-k}\) if \(q\) is the left qubit count and \(k\) the number of independent left-supported generators. Therefore the nonzero singular values of \(B_\sigma\) are all \(2^{-(e+r)/2}\), and in particular
\[
\|B_\sigma\|_1=2^{(r-e)/2}.
\]
For any fixed downstream channel and bounded Hermitian readout, the corresponding scalar coefficient is at most this norm bound times the observable norm, by adjoint contraction. This is an efficiently computed circuit-specific bound; no claim is made that every signed mode attains its trace bound with a Hermitian observable. For \(\sigma=0\) the density coefficient is positive of trace one and the formula in particular forces \(e=r\).

For a Pauli \(O\), \(\operatorname{Tr}(O^\dagger B_\sigma)=\langle\langle O|B_\sigma\rangle\rangle\), where \(2^{-q/2}|O\rangle\rangle\) is a stabilizer state. The complex overlap, including its phase, is computable exactly in polynomial bit time; one can use the affine binary and mod-four Gaussian form of [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125), not just an overlap magnitude. A sum of explicitly listed Paulis is handled termwise. Polynomial evaluation of individual oriented coefficients for Clifford comparisons was already given in [FactorCliffordWinding](FactorCliffordWinding.md); this projector formulation records the additional operator and its flat singular spectrum, and holds for arbitrary fixed Clifford/one-use Pauli angles. [Fontana et al.](https://doi.org/10.1103/PhysRevA.108.032406) use real trigonometric Fourier propagation; the decomposition here distinguishes signed exponentials from the cosine/sine monomial basis.

## 2. Aggregate all orientations of a prescribed support at \(T\) angles

Take a target \(\theta_i=k_i\pi/4\) with integer \(k_i\). For a supplied set \(S\subseteq[t]\), consider the scalar aggregate
\[
G_O(S)=\sum_{\sigma:\ \operatorname{supp}\sigma=S}
              e^{i\sigma\cdot\theta}\operatorname{Tr}(O B_\sigma).
\]
Use the zero map from §1 outside \(S\). Inside \(S\), take the \(-1\) projector of \(P_i\otimes P_i^{\mathsf T}\), followed by \(e^{-i\theta_iP_i}\otimes I\). To verify this, the two eigenvalues on the support of that projector are \(p,-p\), so the doubled conjugation phase is \(e^{-i\theta_i p}\). The remaining unitary is Clifford at these target angles, with exact stipulated phase. This is exactly the simultaneous weighted sum of the \(+1\) and the \(-1\) maps at that gate, before any other maps are applied. Thus a single doubled stabilizer calculation obtains \(G_O(S)\), even when \(2^{|S|}\) signed modes occur. It is not necessary to expand into either sine/cosine paths or individual signed modes.

An equivalent, more general filter is useful when the desired grouping is described by affine equations in the left/right Pauli-eigenvalue records \((a,b)\in\mathbb F_2^{2t}\), rather than by one Fourier pattern. Record the two eigenbits of every gate coherently without applying the source angle. Pauli eigenbit extraction into a clean flag uses two Hadamards and a controlled Pauli, all Clifford; the second copy uses the transposed Pauli with its sign. This leaves components \((\Pi_{a_t}\cdots\Pi_{a_1}|\psi_0\rangle)\otimes\overline{(\Pi_{b_t}\cdots\Pi_{b_1}|\psi_0\rangle)}\) with the given intervening Cliffords. For an affine set \(A\) of records, optional phase \(i^{q(a,b)}\) with \(q\) having arbitrary mod-four linear terms and even quadratic terms is a diagonal Clifford. Contract the flags with the unnormalized bra \(\sum_{(a,b)\in A}\langle a,b|\); the normalized affine bra is stabilizer and the required factor is \(2^{\dim A/2}\). A final Pauli is the Bell bra above with its own factor. This evaluates the **unnormalized coherent sum**, not the probability of postselecting the flags. It includes exponentially many records at no enumeration cost. For a prescribed support, \(a_i\oplus b_i\) is fixed and the \(T\)-phase is itself a Clifford phase of the remaining record \(a_i\) or \(b_i\), agreeing with the local formula. General integer equal-sum requirements for tied-angle labels need not be affine; the unrestricted even-winding aggregate remains outside this argument.

## 3. A rank-sensitive ceiling for independent-angle padding

To compute the binary ranks below, move fixed Cliffords to the far end and absorb stabilizer preparation into the transported \(P_i\), so the input is \(|0^q\rangle\). Any final fixed Clifford can instead be absorbed into the observable. Let \(M\) have the binary \(X\)-part of \(P_i\) as column \(i\). For \(S=\operatorname{supp}\sigma\) let \(r_S=\operatorname{rank}_{\mathbb F_2} M_S\). For any final Hermitian observable with \(\|O\|\le1\),
\[
|\widehat{\langle O\rangle}(\sigma)|\ \le\ \|B_\sigma\|_1\ \le\ 2^{-r_S}.       \tag{1}
\]

Here is an elementary proof independent of finding the selected branch tableau. In the multilinear state expansion let the branch matrix \(A\) have column \(y\in\mathbb F_2^t\) equal to the ordered product of the selected \(-iP_i\)'s applied to \(|0\rangle\). Each column is a unit scalar times \(|My\rangle\). The state is \(A\bigotimes_i u(\theta_i)\), with \(u(\theta)=(\cos(\theta/2),\sin(\theta/2))\). The one-variable density \(u u^\mathsf T\) has constant Fourier coefficient \(I/2\), and at \(+1\) has \((Z-iX)/4\), a rank-one operator of trace norm \(1/2\); the other coefficient is its adjoint.

For zero-frequency variables expand \(I/2\) as an equal mixture of its two basis projectors. For any fixed outside choices the corresponding submatrix \(A_a\) has \(2^{|S|-r_S}\) columns per distinct computational row, all unit-modulus, and no other nonzero entries. Its squared operator norm is exactly \(2^{|S|-r_S}\), regardless of column phases or the outside combination. Thus
\[
\left\| A_a\left(\bigotimes_{i\in S}\widehat{u_i u_i^\mathsf T}(\sigma_i)\right)
A_a^\dagger\right\|_1
\le 2^{|S|-r_S} 2^{-|S|}.
\]
Average over the outside assignments. This proves (1), including mixed supports and partial ranks. No assertion that rank alone gives each circuit's exact coefficients is needed; their exact density singular spectra are determined in §1. [Sulimov–Lehmann, Theorem 2](https://arxiv.org/html/2611.01314v1#S2.SS3) already give the \(2^{-m}\) top-frequency ceiling for \(m\) product single uploads and arbitrary downstream channels. Equation (1) extends that form of ceiling to noncommuting interleaved Pauli rotations with a manipulable rank parameter, not a new priority claim for the product case.

## 4. Sharp uniform-cost example for a rank-raising compiler

On one qubit apply all \(t\) independent rotations around \(Y\) and read \(Z\) on \(|0\rangle\). Its bias is \(f(\theta)=\cos(\sum_i\theta_i)\), with coefficient \(1/2\) at the all-ones frequency, and its branch matrix rank is one. For any replacement in the same one-use independent-angle model raising the all-column rank to \(r'\ge1\), even with arbitrary extra stabilizer ancillas and any fixed downstream contraction, the best possible uniform additive error from \(f\) is at least
\[
                        1-2^{1-r'} .                              \tag{2}
\]
Indeed average the approximate bias over translations in the torus kernel of the all-ones character. Subtract its translate by a vector with sum \(\pi\) and divide by two. This is an operator-norm-one operation on the sup norm, fixes \(f\), and retains only the pair of frequencies \(\pm(1,\ldots,1)\) in this Fourier cube. Their sinusoid has amplitude at most \(2^{1-r'}\) by (1). The error at a cosine peak gives (2). The same projection shows for any source and any nonzero \(\sigma\) that the uniform error is at least \(2(|\widehat f(\sigma)|-2^{-r_S})_+\).

Equality in (2) is attainable for every \(1\le r'\le t\). Partition the \(t\) angles into \(r'\) nonempty groups, use a separate qubit with repeated \(Y\)-rotations for each group, then contract with the Hermitian unit-norm observable interchanging the two opposite tensor \(Y\)-eigenvectors on their span and zero off that span (choose its phase to make the response real cosine). The response is exactly \(2^{1-r'}\cos(\sum_i\theta_i)\). It is a valid binary readout contraction; the lower bound does not assume it is a Pauli.

This rules out a direct rank-padding argument that gives every sine history fresh orthogonal space while preserving the original all-angle response or preserving it up to a polynomial rescaling uniformly. For this source the scale must be at most \(2^{1-r'}\) if the scaled response is exact. It is relevant to applying high transition-rank receivers such as [Liu–Clark's OFD](https://arxiv.org/abs/2412.17209), not a barrier against changing angle coordinates, removing gates, compiling only the actual decision points, or using nonlinear encodings. In particular this example itself is easy to evaluate by retaining its dependent axes.

## 5. Near-extremal tied modes

One can first detie and then set all angles of each label equal. If a label \(\ell\) has \(m_\ell\) occurrences and target integer frequency \(k_\ell\), set \(d_\ell=m_\ell-|k_\ell|\). Treat \(|k_\ell|>m_\ell\) as identically zero. Let \(r\) be the full detied \(X\) rank. A tied coefficient is a sum of signed Fourier densities with \(\sum_{i\text{ at }\ell}\sigma_i=k_\ell\). Choose the sign \(s_\ell=\operatorname{sgn}(k_\ell)\), choosing either at zero. The corresponding occurrence deviations \(1-s_\ell\sigma_i\) are \(0,1,2\) and sum to \(d_\ell\). A deviation of one removes a column from the frequency support, costing at most one rank, and a deviation of two only reverses its sign. Hence (1) and a weighted count give
\[
 |\widehat f_{\rm tied}(k)|\le \min\left\{1,\ 
 2^{-r}\prod_\ell \binom{2m_\ell}{d_\ell}\right\}
\]
for a contraction readout. The local weighted generating polynomial is \((1+2z+z^2)^{m_\ell}\), with weight two for a missing column. At a true extremal frequency the detied pattern is unique, and the ceiling is \(2^{-r}\). For a Pauli readout a supplied tied coefficient can be evaluated exactly in \(t^{O(d+1)}\operatorname{poly}(N)\) bit time when \(d=\sum_\ell d_\ell\): enumerate the nonzero deviations, then apply §1. The unweighted candidate count is at most \(\binom{2t}{d}\) by the same generating-function majorization. This result concerns signed modes near the edge; it does not estimate the unrestricted central tied coefficient.

Run `python3 verify_factor_fourier_sector_rank.py` for exact finite checks of the projections, fourth-root Fourier grid, support aggregate, tensor singular-flatness and rank ceiling, including saturation examples.

