# Oversampled Pauli propagation from true cumulative sparsity tails

Keep more Pauli coefficients than the promised sparsity at each backward step. This gives a deterministic, worst-input error bound from the squared tails of the **true**, untruncated Heisenberg trajectory, without any prescribed support, noise model, or random-sign assumption. The distinction from a bound on the algorithm's own pre-truncation trajectory is important.

## 1. Statement

Let \(O_0\) be a specified final Pauli, and write \(O_j=G_j^\dagger O_{j-1}G_j\) in backward gate order, \(1\le j\le T\), with each gate on at most \(k\) qubits. Assume the matrices are explicit, exactly unitary, with polynomial-bit entries in \(\mathbb Q(i,\sqrt2)\), and write \(\|X\|_{\rm av}=(2^{-n}\operatorname{Tr}X^\dagger X)^{1/2}\). For a supplied positive integer \(R\), let
\[
 d_j=\min_{\text{at most }R\text{ Pauli labels}}\|O_j-Y\|_{\rm av},
      \qquad D^2=\sum_{j=1}^T d_j^2 ,
\]
where the minimization is over arbitrary coefficients on the selected labels.

**Theorem.** For \(T\ge1\) set \(K=R(1+64 T^2)\), allowing fewer terms if the entire Pauli space is smaller. Start from \(A_0=O_0\), propagate \(G_j^\dagger A_{j-1}G_j\) exactly, and keep its top \(K\) coefficient magnitudes (with deterministic ties) to obtain \(A_j\). Then
\[
             \|O_T-A_T\|_\infty
                     \le 2^k\sqrt{60KT}\,D.                           \tag{1}
\]
The bit time is polynomial in the input, \(R\), \(T\), and \(4^k\). Hence it gives deterministic additive strong readout on a specified basis or efficiently evaluable product input whenever the analytic budget meets the requested tolerance. The bound is uniform in the input state even though the direct evaluation of a Pauli sum may not be efficient on an arbitrary succinct entangled state. No hypothesis is needed about support choice, truncation entropy on the computed iterates, or eigenvalue separation.

The oversampling is polynomial; it is not an instruction to propagate the entire true observable. The theorem neither checks the promise nor resolves the unrestricted P vs BQP question.

## 2. A potential controlling the actual discarded vectors

Use the Pauli orthonormal coordinate representation, so the unlabelled vector norm below is \(\|\cdot\|_{\rm av}\). At a particular step write \(u\) for the true observable, \(x\) for the propagated approximation before truncation, \(S\) for the retained index set, \(r=x_{S^c}\) for the discarded vector, and \(a=x-r\) for the retained vector. Let \(y\) be an \(R\)-sparse approximant to \(u\) with \(\|u-y\|\le d\), and let \(B=\operatorname{supp}(y)\). Put \(f=\|x-u\|\).

If nothing is discarded the inequality below is immediate. Otherwise \(S\) has \(K\) labels. Since every coefficient outside \(S\) has magnitude at most every one inside, while \(|S\setminus B|\ge K-R\) and \(|B\setminus S|\le R\),
\[
 \|r_B\|\le\alpha\|x_{S\setminus B}\|
       \le\alpha\|x-y\|\le \alpha(f+d),
        \qquad \alpha=\sqrt{R/(K-R)}=\frac1{8T}.
\]
In addition \(\|y_{B\setminus S}\|\le(1+\alpha)(f+d)\), by comparison with \(x\) in those coordinates. Since \(r\) is orthogonal to the retained vector, the exact identity is
\[
       \|a-u\|^2+\|r\|^2=f^2+2\operatorname{Re}\langle u,r\rangle .
\]
Write \(u=y+(u-y)\); the sparse part of the inner product is bounded by \(\alpha(1+\alpha)(f+d)^2\), and the remaining part by \(d\|r\|\). Thus, using \(\alpha\le1\), \(2d\|r\|\le \|r\|^2/2+2d^2\), and \((f+d)^2\le2(f^2+d^2)\), we get
\[
          \|a-u\|^2+\tfrac12\|r\|^2
                    \le (1+8\alpha)f^2+10d^2.                         \tag{2}
\]
Unlike a bound only on distance after hard thresholding, this retains a positive term for the **movement** actually removed by the algorithm.

In a backward gate step \(f=\|A_{j-1}-O_{j-1}\|_{\rm av}\) by unitary invariance. Use the potential
\(\Phi_j=\|A_j-O_j\|_{\rm av}^2+\frac12\sum_{i\le j}\|r_i\|_{\rm av}^2\).
Equation (2) gives \(\Phi_j\le(1+1/T)\Phi_{j-1}+10d_j^2\). The initial potential is zero, and \((1+1/T)^T<3\), so
\[
                   \sum_j\|r_j\|_{\rm av}^2\le60D^2 .                \tag{3}
\]

## 3. The strong norm and bit complexity

A local conjugation of a single Pauli expands into at most \(4^k\) Paulis: outside the active set the Pauli is unchanged. Thus every actual discarded vector \(r_j\) has at most \(4^kK\) terms, and by the triangle inequality for unit-norm Pauli matrices and Cauchy–Schwarz
\[
        \|r_j\|_\infty\le\|r_j\|_{\mathrm{Pauli},1}
                         \le 2^k\sqrt K\,\|r_j\|_{\rm av}.
\]
The final error is the sum of the discarded vectors transported by subsequent unitary conjugations. Their operator norms are preserved; sum them, apply Cauchy–Schwarz in time, and use (3), giving (1). This lift to operator norm applies to the **computed sparse discards**, not the full true-state tails directly.

To implement a step, conjugate the active matrices and expand using Pauli traces in dimension at most \(2^k\), aggregate identical strings with a deterministic sort, then sort coefficient magnitudes. Hermitian coefficients are real in \(\mathbb Q(\sqrt2)\); comparisons in this fixed field are exact with polynomial bit length, including ties. Over all steps a common denominator can be taken as the product of the local coefficient-map denominators. Each step is a linear map with coefficients of bounded bit size followed by deletion, not a product of two accumulated lists. Thus the log of the maximum numerator grows by at most the sum of the local coefficient bit sizes, the logarithms of the linear-map row sizes, and a fixed-field factor per step. Their bit lengths remain polynomial. Evaluate the retained Pauli sum exactly on a basis input, or approximate local Pauli expectations of a product input to adequate accuracy. The \(K\)-term list has coefficient \(\ell_1\) norm at most \(\sqrt K\), since the unnormalized top-\(K\) reductions do not increase its normalized Hilbert–Schmidt norm from one.

## 4. Entropy contrast and prior work

As one corollary, for fixed Rényi order \(0<\alpha_0<1/2\), logarithmic operator stabilizer Rényi entropy of the **true** checkpoints suffices for polynomial-size propagation to inverse-polynomial uniform accuracy. Indeed, put \(p_i=|a_i|^2\) for the sorted Pauli coefficient squares of a norm-one \(O_j\). If \(M_{\alpha_0}\) is their Rényi entropy in bits, then \(p_i^{\alpha_0}\le2^{(1-\alpha_0)M_{\alpha_0}}/i\); summing the resulting decreasing power for \(i>R\) bounds \(d_j^2\) by
\[
     \frac{\alpha_0}{1-\alpha_0}\,
         2^{(1-\alpha_0)M_{\alpha_0}/\alpha_0}
                          R^{-(1-\alpha_0)/\alpha_0}.
\]
After the \(\sqrt R\) factor in (1), the \(R\) dependence still decays, so polynomial \(R\) suffices when \(T\), \(4^k\), and \(2^{M_{\alpha_0}}\) are polynomial.

By contrast, in the [near-single-Pauli pointwise lower bound](FactorHeisenbergPauliBoundary.md) the squared coefficient mass off the known Pauli is at most \(\varepsilon^2\), so its Shannon entropy is at most \(h_2(\varepsilon^2)+2n\varepsilon^2\) when \(\varepsilon^2\le1/2\). Rényi entropy at every order at least one is no greater. The lower construction allows \(\varepsilon\) small enough to make this bound vanish inverse polynomially with the width at every primitive (the spectator width is only logarithmic in \(1/\varepsilon\)); yet its specified pure-input decision is PromiseBQP-hard. This does not resolve the intermediate orders or the general class question.

Top-\(K\) propagation itself is standard; see [Shao, Cheng and Liu](https://arxiv.org/abs/2510.22311). [Wang and Li](https://arxiv.org/abs/2611.07545), Section IV, bound accumulated strong-norm error by the discarded absolute coefficients and by entropy on the actual approximate **pre-truncation** trajectory. The key additional estimate here is (2)–(3) using only squared tails on the **true** trajectory, with explicit oversampling and a strong-norm readout guarantee from locality. The single-step oversampling geometry is related to the general [hard-thresholding bounds of Shen and Li](https://arxiv.org/abs/1605.01656); the proof above uses a potential that also charges the movement at each step. The sufficient Rényi index \(<1/2\) is not itself a new static threshold.

[Exact regression](verify_factor_sparse_heisenberg_truncation.py) checks the oversampling inequality, a moment potential across exact orthogonal proxy dynamics, and small explicit Pauli words with true tails and actual discarded supports.
