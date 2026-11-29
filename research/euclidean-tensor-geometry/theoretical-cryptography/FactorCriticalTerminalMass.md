# A critical-order simulation from a small terminal Pauli mass

Write \(\|A\|_{\mathcal P,p}\) for the ordinary \(\ell_p\) norm of the coefficients of \(A\) in the Pauli basis orthonormal in normalized Hilbert–Schmidt norm. At operator Rényi order \(1/2\), the entropy of a Hermitian unitary is \(2\log_2\|A\|_{\mathcal P,1}\).

For an all-basis-input circuit, let \(O_j\) be the **true** backward evolution of its one-site final Pauli \(Z\), at every listed gate. Consider the usual one-bit decision, when the final expectation on the specified computational input is at least \(1/3\) or at most \(-1/3\).

**Theorem.** Put
\[
                              L_*=\frac{7-2\sqrt2}{3}.
\]
For any fixed \(\nu>0\), this decision is in deterministic P under the following two promises:

* All true checkpoints have logarithmic operator Rényi entropy at any one fixed order \(0\le\alpha<1\) (including the critical order \(\alpha=1/2\)); it suffices to have the inverse-polynomial normalized Hilbert–Schmidt trajectory approximation described below.
* The terminal observable obeys \(\|O_T\|_{\mathcal P,1}\le L_*-\nu\).

The local gates are explicit fixed-locality exact algebraic matrices as in [the true-trajectory oversampling theorem](FactorSparseHeisenbergTruncation.md). The second promise concerns only the terminal observable; intermediate coefficient \(\ell_1\) norms need not be small constants. There is no requirement to know the dominant terminal Pauli in advance, or that exact or computed supports are stable in time. This resolves a fixed positive critical-entropy range, not the general case of logarithmic critical-order entropy or unrestricted P vs BQP.

The terminal constant \(L_*\) is sharp for information from an inverse-polynomially accurate normalized Hilbert–Schmidt estimate alone: explicit pairs of Hermitian unitary observables with terminal \(\ell_1\) mass approaching \(L_*\) from below and exponentially close in that norm have opposite promised expectations. This static statement is not hardness of their listed circuit descriptions.

## 1. Compute the large coefficients, not the strong norm

The oversampling proof controls the final Hilbert–Schmidt proxy error by
\[
             \|O_T-\widetilde O\|_{\mathcal P,2}^2
                              \le 30\sum_{j=1}^T d_j^2 ,
\]
where \(d_j\) is the best true \(R\)-term Hilbert–Schmidt tail and the algorithm can keep \(R(1+64T^2)\) terms. We use the Hilbert–Schmidt part of that theorem rather than its stronger stated error estimate. For \(0<\alpha<1\), sorted squared coefficients under the logarithmic entropy promise satisfy \(p_i^\alpha\le n_{\rm in}^{O(1)}/i\), where \(n_{\rm in}\) is the input description size. Summing the tail of this power law makes \(d_j^2\le n_{\rm in}^{O(1)}R^{1-1/\alpha}\). At \(\alpha=0\) the logarithmic promise directly bounds exact sparsity. Thus any desired inverse-polynomial proxy error can be attained with polynomial \(R\) at fixed \(\alpha<1\); for this theorem it is enough to get a sufficiently small constant depending on the slack \(\nu\). This does not give a strong-norm estimate at order \(1/2\).

Fix the true final Hermitian unitary \(O=O_T\) with \(\|O\|_{\mathcal P,1}\le L=L_*-\nu\). If \(L<1\), the terminal promise is empty, so suppose \(L\ge1\). For a candidate retained set \(S\), write \(A\) for the **true** Pauli sum over \(S\) and \(B=O-A\). Let \(r\) be an upper bound on the magnitudes of omitted coefficients. Write \(h=\|A\|_{\mathcal P,1}\). We will use a set including the dominant coefficient with \(r\) and \(r|S|\) both small. The second constraint is important: a single arbitrarily small fixed threshold on its own need not force \(r|S|\) small.

To find such a set, take \(J\) successive halving thresholds \(t_j\le t_1\), with \(J\) a large constant and \(t_1\) a small constant depending on \(\nu\). Compute a Hilbert–Schmidt proxy \(\widetilde O\) so accurately that all its coefficient errors are at most \(t_J/4\). Form \(S_j\) of the proxy labels with magnitude at least \(t_j\). Any member has true magnitude at least \(3t_j/4\), including all comparisons using only the explicit list. A single true coefficient \(x\) can contribute to \(\sum_j t_j|S_j|\) only at \(t_j\le4|x|/3\), with total threshold sum at most \(8|x|/3\). Therefore
\[
                        \sum_j t_j|S_j|\le 8L/3.
\]
Choose \(j\) minimizing \(t_j|S_j|\). Every omitted true coefficient has magnitude at most \(r=(5/4)t_j\). Take, for example, \(t_1\le\min(1/100,\nu/125)\) and \(J\ge400L/\nu\) to ensure \(r\le\nu/100\) and \(r|S|\le\nu/100\). The dominant term, of magnitude at least \(1/L\) since \(\sum |a_P|^2=1\), is in each set. Ties in magnitude at the cutoff cause no problem.

Estimate \(\langle x|A|x\rangle\) by the proxy's Pauli sum over this set \(S\); only its diagonal words contribute. Its estimation error is at most \(|S|\|\widetilde O-O\|_{\mathcal P,2}\). Make the original proxy accuracy still smaller so this is at most \(\tau\le\min(1/100,\nu/4)\) uniformly, using \(|S|\le4L/(3t_J)\). All of these choices depend only on fixed promises, not on the description of the final operator or an inaccessible support. The algorithm returns the sign of the resulting real number (arbitrary sign for a zero).

## 2. The thin heavy part cannot hide the wrong sign

Here \(x\) denotes the specified computational input. Let \(a\ge1/L\) be the magnitude of a dominant coefficient and \(P\) the corresponding *signed* Pauli, so \(A=aP+\) other retained terms. Set \(d=h-a\). Since \(L_*<7/5<\sqrt2\), the dominant label is unique, and \(2a-L>2/(7/5)-7/5=1/35\).

If \(P\) is diagonal in the computational basis, its term controls the signs of both the full and truncated expectations: the other coefficients together have magnitude sum at most \(L-a<a\). The known margin \(1/35\) also dominates the proxy readout error. Suppose then that \(P\) is off-diagonal, so \(|y\rangle=P|x\rangle\) is a different basis vector up to phase. If the algorithm's sign is wrong (including an adverse zero tie), the gap and the proxy error give
\[
              |\langle x|B|x\rangle|\ge1/3-\tau,\qquad
                        h\le L-1/3+\tau .                         \tag{1}
\]
Since \(O|x\rangle\) has unit vector norm and its \(x\)-coordinate has magnitude at least \(1/3\), its \(y\)-coordinate has magnitude at most \(q=2\sqrt2/3\).

There is a useful near-unitarity constraint on the **real** part of the retained \(y\)-coordinate. Let \(E=PA-aI\), whose Pauli coefficient mass is \(d\) and whose identity coefficient is zero. The real part of \(\langle x|E|x\rangle\) is the expectation of the Hermitian part \((E+E^\dagger)/2\). Multiplication by \(P\) just permutes the Pauli labels up to phases. Each coefficient in \(A^2-I=-(AB+BA+B^2)\), using \(O^2=I\), has magnitude at most \(3Lr\): for each product fix its output Pauli label and bound one factor from \(B\) by \(r\), then sum the other factor's coefficient mass. On the nonidentity labels of \(E+E^\dagger\) (at most \(|S|\) of them), the identity
\[
                   A^2=(aI+E)^\dagger(aI+E)
\]
then gives
\[
  \left\|(E+E^\dagger)/2\right\|_{\mathcal P,1}
                     \le\frac{d^2+3Lr|S|}{2a} ,
\]
as \(\|E^\dagger E\|_{\mathcal P,1}\le d^2\). It follows that the modulus of the retained \(y\)-coordinate is at least \(a-(d^2+3Lr|S|)/(2a)\). In particular commuting retained terms cannot reduce that real aligned amplitude by their entire absolute mass at first order.

A Pauli maps \(|x\rangle\) to one normalized basis vector up to phase, so the ordinary absolute-coordinate sum of \(B|x\rangle\) is at most \(\|B\|_{\mathcal P,1}\). The two distinct coordinates just identified and (1) yield
\[
                       L\ge h+1/3-\tau+a-q-\frac{d^2+3Lr|S|}{2a}.
                                                                    \tag{2}
\]
Use \(\|B\|_{\mathcal P,2}^2\le Lr\) to obtain \(a^2+d^2\ge1-Lr\). Also \(a>5/7\); (1) and \(L<7/5\), \(\tau\le1/100\) give \(0\le d<3/8\). These bounds imply
\[
 h+a-\frac{d^2}{2a}
 =2a+d-\frac{d^2}{2a}
 \ge 2+d-\left(\frac2{1+a}+\frac1{2a}\right)d^2-\frac{2Lr}{1+a}
 \ge 2-2Lr .
\]
The last inequality uses the parenthetic coefficient below 2 and \(d\le1/2\). Combining with (2),
\[
     L\ge L_*-\tau-2Lr-\frac{3Lr|S|}{2a}>L_*-\nu,
\]
a contradiction. This establishes deterministic sign recovery from the explicitly computed list.

## 3. The static terminal obstruction at the limiting constant

Let \(P_0=|0^m\rangle\langle0^m|\) on \(m\) spectators and set \(q=2\sqrt2/3\), \(c=1/3\). On a further readout qubit define
\[
                O_\pm=(I-P_0)\otimes X+P_0\otimes(qX\pm cZ).
\]
Both are Hermitian unitaries, with the spectrum of a single-site Pauli, because \(X\) and \(Z\) anticommute and \(q^2+c^2=1\). The all-zero basis input has expectations \(+c,-c\). Write \(P_0=2^{-m}\sum_{J\subseteq[m]}Z_J\), yielding exactly
\[
               \|O_\pm\|_{\mathcal P,1}=L_*-2(1-q)2^{-m},
      \qquad  \|O_+-O_-\|_{\mathcal P,2}=2c\,2^{-m/2}.
\]
Thus no uniform fixed inverse-polynomial Hilbert–Schmidt precision can determine the promised sign merely from an approximation to the Pauli array at the no-slack terminal bound. In particular the ambiguity can persist despite identifying all its large coefficients. These matrices do not purport to be hard to evaluate when given their circuit descriptions, and this does not rule out other approaches at \(L=L_*\) or at larger terminal entropy.

## Scope relative to related upper and lower bounds

[Wang and Li](https://arxiv.org/abs/2611.07545) study entropy and truncation guarantees, including static obstructions at the half order. The [strict half-order dynamic boundary](FactorOperatorRenyiBoundary.md) gives decision hardness above the order under arbitrarily small corresponding Rényi entropy, but it does not imply small coefficient \(\ell_1\) norm. Here the trajectory algorithm provides a Hilbert–Schmidt estimate, and a different, input-specific argument combines a scale with small \(r|S|\), the Hermitian-unitary identity, and the strong promised output gap. This is neither general strong operator-norm recovery nor the logarithmic critical-order theorem.

[Exact regressions](verify_factor_critical_terminal_mass.py) check finite multiscale support budgets, the real-part identity on rational examples, the slack arithmetic and the exact static ambiguity family.
