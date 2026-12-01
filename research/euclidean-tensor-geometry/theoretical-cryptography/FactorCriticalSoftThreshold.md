# Constructive heavy-coefficient recovery at the critical trajectory norm

A **known true** Pauli \(\ell_1\) bound at every backward gate makes the large Pauli coefficients accessible from the written gate table alone. Two consecutive soft thresholds give a sparse approximation to the **entire** coefficient vector in Euclidean norm, with an additive squared-error budget. This is constructive; no Pauli coefficient, support, or quantum-state oracle is used.

For a specified pure stabilizer input this yields a stronger small-\(L\) decision regime using the involution identity, not an exponential conversion from normalized Hilbert–Schmidt to operator norm. For a bias promise \(|\beta|\ge\gamma\), \(0<\gamma\le1/3\), the sign is distinguishable in deterministic polynomial time if
\[
                  L<\gamma+\sqrt{1+\gamma^2}
\]
with a known inverse-polynomial lower bound on the strict margin. For the usual \(2/3\)-versus-\(1/3\) acceptance thresholds this is any fixed \(L<(1+\sqrt{10})/3\approx1.38743\). These statements are about bounded-local gates, including variable exact gate entries. The *specific* native alphabet consisting of Clifford gates and \(T,T^\dagger\) has a simpler exact observation for \(L<\sqrt2\), explained below. General pure-input polynomial-\(L\) readout is not solved.

The double soft-threshold recurrence and the \(L<4/3\) pure-input sufficient condition were derived in the project's independent background mathematical review; this note checks them and adds the stronger involution-based threshold. We do not claim priority for thresholded Pauli propagation.

## 1. Exact model and constructive algorithm

Let the \(n\)-qubit Pauli words be the real-coefficient Hermitian basis orthonormal for \(\langle A,B\rangle=2^{-n}\operatorname{Tr}(AB)\). Put \(O_0=Z_{\rm out}\) and \(O_j=G_j^\dagger O_{j-1}G_j\) at each of the \(T\ge1\) written primitives, in backward order. Write \(x_j\) for its coefficient vector. Then \(\|x_j\|_2=1\) and the promised \(\|x_j\|_1\le L\) holds throughout. The numerical \(L\ge1\) and desired \(0<\delta<1\) are supplied binary rationals. All gates act on at most a fixed number of qubits, are exactly unitary, and have explicit fixed-field entries with binary rational coordinates, e.g. \(\mathbb Q(i,\sqrt2)\). The coefficient arithmetic is real. In particular the written list need not be a finite gate alphabet. Neither this nor the subsequent decision algorithm certifies that the stated norm promise is true.

Starting with \(v_0=x_0\), do:
1. Expand \(y_j=\operatorname{Ad}_{G_j}(v_{j-1})\) by the explicitly computable constant-dimensional Pauli transfer; aggregate equal labels.
2. Take the Euclidean projection \(z_j\) of \(y_j\) onto the coefficient \(\ell_1\) ball of radius \(L\).
3. Put \(v_j=S_\lambda(z_j)\) with \(S_\lambda(b)=\operatorname{sign}(b)(|b|-\lambda)_+\) and \(\lambda=\delta^2/(2TL)\).

The Euclidean projection in step 2 is itself soft thresholding by a nonnegative common threshold: if projection is needed its value is the unique shift for which the remaining absolute values sum to \(L\). This follows from the Lagrange multiplier for the \(\ell_1\) constraint (or by minimizing the coordinatewise square plus a common absolute-value penalty). The signs stay the same and zero coordinates remain zero. Sorting the written coordinates gives the appropriate threshold as \((\sum_{i\le m}|y_i|-L)/m\) for an active prefix of size \(m\). It is never necessary to list the zero coordinates of the exponentially large Pauli space.

Since \(x_j\) lies in the ball, Euclidean projection cannot increase its squared distance from \(x_j\). Unitary conjugation exactly preserves the coefficient Euclidean norm. On one real coordinate, for all \(a,b\),
\[
              (S_\lambda(b)-a)^2-(b-a)^2\le2\lambda|a| .
\]
If \(|b|\le\lambda\), the left side is \(2ab-b^2\). Otherwise it is \(-2\lambda|b|+\lambda^2+2\lambda\operatorname{sign}(b)a\). Summing this scalar inequality with \(a=x_j\) gives
\[
                    \|v_j-x_j\|_2^2
                    \le \|v_{j-1}-x_{j-1}\|_2^2+2\lambda L .
\]
Thus every written \(v_j\) satisfies \(\|v_j-x_j\|_2\le\delta\) and therefore coordinatewise error at most \(\delta\). Its support has size at most \(L/\lambda=2TL^2/\delta^2\), because every surviving entry had magnitude exceeding \(\lambda\) in a vector of \(\ell_1\) at most \(L\). Its coefficient \(\ell_1\) remains at most \(L\).

This has deterministic bit time polynomial in the written input size, \(L\), and \(1/\delta\). In the example fixed field, magnitudes and sign comparisons are exact by comparisons of real \(a+b\sqrt2\). Over a step, a common rational denominator for its coefficients is enlarged by at most the local transfer denominators, the denominators of \(L,\lambda\), and the written active-count divisor. All these bit lengths sum to a polynomial over \(T\) steps. No product of two growing coefficient lists is taken. The additions in a single transfer and the threshold computation have polynomially many terms and correspondingly polynomial numerator bit lengths. The complexity assertion is polynomial in the **reciprocal numerical accuracy**, not polynomial in the bit length of an arbitrarily small \(\delta\).

Any designated normalized Pauli trace is now known to \(\delta\), including coordinates absent from the written list. More generally a state \(\rho\) with efficiently computable Pauli expectations can be evaluated against this list with bias error at most \(\delta\sqrt{2^n\operatorname{Tr}(\rho^2)}\) by Cauchy–Schwarz. For \(k=O(\log N)\) clean qubits and other qubits maximally mixed, with the \(k\)-qubit density explicitly known, the radius is at most \(2^{k/2}\), so polynomial \(L\) suffices. A pure basis input can instead have radius \(2^{n/2}\); this argument does not give its polynomial-\(L\) readout.

## 2. The stabilizer test and the improved constant

Let \(x=x_T\) and \(v=v_T\). For a positive written threshold \(\tau>\delta\), retain the set \(S=\{P:|v_P|>\tau\}\) just for the readout test. Then every omitted true coordinate has magnitude at most \(\tau+\delta\), so its squared mass is at most \((\tau+\delta)L\). Also \(|S|\le L/(\tau-\delta)\); using Euclidean error \(\delta\), the \(\ell_1\) error on the head is at most \(\delta\sqrt{|S|}\). Accordingly, with independent inverse-polynomial choices of tolerances, we can make the omitted squared mass at most \(d>0\) and the head \(\ell_1\) error at most \(e>0\), as small as needed below. Explicitly \(\tau=d/(4L)\) and \(\delta\le\min(\tau/2,e\tau/(2L))\) suffice when \(0<d\le1/100\). The squared head mass is at least \(1-d\), and its absolute mass \(M\) is at least \(\sqrt{1-d}\). Measuring just the head already yields the earlier \(L<1+\gamma\) regime by taking \(d,e\) sufficiently small. The additional case analysis below avoids treating every possible tail by its absolute mass alone.

Let \(0<\gamma\le1/3\) and let a supplied rational \(0<g\le1/8\) certify
\[
                   L\le\gamma+\sqrt{1+\gamma^2}-g.
\]
Choose \(h=\min(g,\gamma)/8,\ e=h/4,\ d=\min(g/32,1/100)\) and use the head described above. Write \(\widehat M=\sum_{S}|v_P|\).

**Large head.** If \(\widehat M\ge L-\gamma+h\), then \(M\ge L-\gamma+h-e\). The calculated head bias with coefficients \(v_P\) differs from the true physical bias by at most \(L-M+e\le\gamma-h+2e<\gamma\). In this branch the measured sign is determined, since Pauli expectations in the specified stabilizer input are exactly computable.

**Small head.** Otherwise \(M\le m_1=L-\gamma+h+e\). If \(m_1<\sqrt{1-d}\) this branch is impossible. In any feasible such branch,
\[
 m_1\le\sqrt{1+\gamma^2}-3g/4,\qquad
               2(1-d)-m_1^2>1-\gamma^2.                           \tag{1}
\]
For the second inequality, \(\sqrt{1+\gamma^2}+m_1>1.9\) and \(2d\le g/16\). Let \(a=\max_{P\in S}|x_P|\). Since \(\sum_{S}x_P^2\le a M\), \(a\ge(1-d)/M>0.9\) (here \(M\le\sqrt{10/9}\)). Thus it is the unique dominant Pauli globally and can be identified, including its sign, from the written \(v\) with the prescribed \(\delta\). Let \(P\) denote that **signed** Pauli, so \(O_T\) has leading term \(aP\). Since \(a>M/2\) and \(a^2+(M-a)^2\ge1-d\), using the decreasing function \(m+\sqrt{2(1-d)-m^2}\) for \(m\ge\sqrt{1-d}\) gives, by (1),
\[
                 2a\ \ge\ m_1+\sqrt{2(1-d)-m_1^2}
                     \ >\ m_1+\sqrt{1-\gamma^2}.                \tag{2}
\]
In particular \(2a>L\) because \(\sqrt{1-\gamma^2}>\gamma\). The elementary coefficient bound \(\|O_T-P\|_\infty\le L+1-2a<1\) implies the physical bias has the Pauli's sign whenever the input expectation of \(P\) is \(+1\) or \(-1\).

It remains to exclude the stabilizer expectation \(\langle P\rangle=0\) under the promised nonzero bias. Write \(O_T\) in the \(P=\operatorname{diag}(I,-I)\) decomposition as
\[
                  O_T=\begin{pmatrix}A&B\\ B^\dagger&D\end{pmatrix},
             \qquad b=\|B\|_\infty,\quad c=\sqrt{1-b^2}.
\]
The strict norm comparison to \(P\) gives \(A>0,D<0\). Since \(O_T^2=I\), \(A=\sqrt{I-BB^\dagger}\) and \(-D=\sqrt{I-B^\dagger B}\). Thus \(\{O_T,P\}\ge2c I\) (anticommutator), and \((O_T-cP)^2=(1+c^2)I-c\{O_T,P\}\le b^2 I\). For any input with \(\langle P\rangle=0\) this implies \(|\beta|\le b\). Under the decision promise \(b\ge\gamma\).

The coefficient lists **commuting** and **anticommuting** with \(P\) are disjoint. The anticommuting block has operator norm \(b\). In the commuting block, after subtracting its leading \(aP\), the operator norm is at least \(a-c\) because the least eigenvalue of \(A\) is \(c\). Every coefficient norm bounds the corresponding operator norm. Adding the budgets of these disjoint lists gives
\[
            L\ge a+(a-c)+b\ge2a+\gamma-\sqrt{1-\gamma^2}.
\]
This contradicts (2) since \(m_1=L-\gamma+h+e\). Hence in the small-head branch the dominant Pauli has nonzero input expectation and gives the correct sign. All tolerances and support sizes here have polynomial dependence on \(1/g,1/\gamma\). In particular a fixed bound strictly below the displayed threshold yields deterministic polynomial time for the standard gap.

## 3. Scope, native alphabets and remaining tail

For a written list of separate Clifford primitives and \(T,T^\dagger\) primitives, there is a simpler reason for exact simulation when \(L<\sqrt2\). Starting at one signed Pauli, a Clifford preserves that form. A \(T\)-axis rotation either commutes with the current Pauli or first splits it into two terms of magnitude \(1/\sqrt2\), violating the stipulated strict bound. Induction prevents the first split. Thus the near-minimum decision range here extends the variable-gate setting, not that elementary exact finite-alphabet range. Neither proof covers a circuit where only completed Clifford+\(T\) macro cuts meet the promise but the true native primitives do not.

Related [Pauli propagation](https://arxiv.org/abs/2505.21606) includes standard coefficient thresholding, and [Wang–Li's entropy bounds](https://arxiv.org/abs/2611.07545) analyze truncation and its error at the half-order boundary. The project's earlier [oversampling proof](FactorSparseHeisenbergTruncation.md) instead controls cumulative true sparsity-tail errors in a strong operator-norm regime below that boundary. The increment above is the constructive coefficient guarantee under the **critical** all-cut \(\ell_1\) promise and its explicit small-\(L\) physical decision rule. It neither computes the dense small-coefficient sum for arbitrary polynomial \(L\) nor grants an independent verification of the promised norms. This distinction is necessary: individually tiny [aligned coefficient tails](FactorCriticalPauliL1.md) can change an actual pure-input decision, and a [single low-norm endpoint](FactorSingleCutCriticalHardness.md) can be PromiseBQP-complete. The missing bridge is the collective small-coefficient contribution on a specified pure input when the full bound is polynomial rather than near minimum.

The companion checker verifies the scalar projection inequality on a rational grid, deterministic coefficient recovery on exactly orthogonal proxy transfers and local rational Pauli rotations, and the threshold and block inequalities. No small instance is used to infer a complexity separation.
