# Where the exact four-axis grouping stops being sufficient
**Scope.** Keep the actual four-axis readout of the original frozen schedules, with seven classical labels and all other wires discarded. Can those same grouped data be propagated one true bank earlier while certifying the real measured bias, without a separate assumption about the prefix state? Both answers are negative in a state-independent sense. The obstruction survives even when one grants the complete density matrix of every wire except a single discarded one. It does not claim a bias error for the specific all-plus trajectory.

## The exact sufficiency criterion
Let \(\mathcal A\) be the algebra of matrices on the four retained quantum axes, conditioned on the true seven diagonal labels, and tensored with the identity on the discarded axes. The grouped state keeps exactly the expectations of \(\mathcal A\): dephase the seven labels, keep their four-wire conditional blocks, and trace the spectators. For a Hermitian effect \(M\) on an earlier cut, its exact expectation is a function of these data for **all** physical density matrices iff \(M\in\mathcal A\). The permitted function need not be assumed linear: if \(M\notin\mathcal A\), its nonzero orthogonal projection to \(\mathcal A^\perp\) separates two sufficiently small opposite Hermitian perturbations of the maximally mixed state with the same grouped data. Conversely membership gives a direct expectation. In particular an exact channel on the groups across a bank \(D\) would require \(D^\dagger\mathcal A D\subseteq\mathcal A\).

Here it suffices to test the true single effect \(O_3\), the [four-axis last-three-bank readout](FactorOptimalFourAxisDetector.md). Consider just the next earlier even diagonal bank. From its actual gate table choose the lowest-numbered wire \(w\) **outside** the eleven relevant wires for which the other two members \(a,b\) of its true triple are both relevant. Let \(C=CZ_{a,b}\). Other gates of this bank act only on the retained rest and can be folded into a rest unitary \(D_{\rm rest}\). Up to conjugation on that rest, the earlier effect is
\[
 M=\begin{pmatrix}O_3&0\\0&CO_3C\end{pmatrix}
\]
in the Z basis of the forgotten wire \(w\). This is a physical control on \(C\), not a diagonal state assumption.

Even with the entire rest density known, the exact state-independent minimax error radius is
\[
       \frac12\|O_3-CO_3C\|.
\]
The midpoint operator \((O_3+CO_3C)/2\) on the rest attains this uniform radius because the two diagonal block residuals have opposite signs. For a matching lower bound use the two actual density matrices with the *same rest vector* and w fixed to 0 or 1, where the rest vector is an eigenvector of \(O_3-CO_3C\) at maximum absolute eigenvalue. If comparing before the rest unitary as well, conjugate both rest vectors by \(D_{\rm rest}^\dagger\). They have indistinguishable complete rest data, and bias separation exactly \(\|O_3-CO_3C\|\). This lower bound thus applies to arbitrary nonlinear estimators and, a fortiori, to the coarser four-axis grouping. The equality formula is for the full-rest information; the four-axis grouping could have even greater error.

## Gate-defined numerical certificate with no prefix states
The exact signed Pauli expansion of \(O_3\) is formed on its eleven active wires. Conjugating it by \(C\) is just an exact Clifford relabeling. Concretely in the \(X^x Z^z\) convention its label acquires \(Z_a\) when \(x_b=1\), \(Z_b\) when \(x_a=1\), and a minus when both are one. This comes from the Boolean derivative of \(x_a x_b\). Combine the signed Pauli coefficients of the difference \(\Delta=O_3-CO_3C\). Then
\[
 \frac{\|\Delta\|^2}{4}\ \ge\
 \frac{1}{4\,2^{11}}\operatorname{Tr}_{11}(\Delta^\dagger\Delta)
   =\frac14\sum_P|\Delta_P|^2 .
\]
The following witness sizes and fractions come just from those exact coefficients:

| Frozen schedule | Discarded \(w\) | Physical partners in preceding gate | Nonzero terms of \(\Delta\) | Uniform radius squared at least |
| --- | ---: | --- | ---: | ---: |
| 15/16 | 3 | 0, 5 | 864 | \(45/256\) |
| 18/10 | 4 | 14, 15 | 864 | \(39/256\) |

The radii are therefore at least \(0.4192\) and \(0.3903\), far above 0.05. The two possible biases compatible with even more generous data are separated by at least \(0.8385\) and \(0.7806\) (rounded downward). Neither statement requires evolving a frozen prefix or supplying the true bias. The obstruction occurs at one actual bank, before trying to push a grouped simulator across the middle. It concerns retaining the *same* grouped variables as the terminal detector, with no prefix-specific certificate. It does not exclude a regrouping that retains that control, a special relation of the fixed input to the lost correlations, or an unrelated low-memory simulator.

## Checks
The optional reproduction computes the exact adjoint of all three suffix banks via independent full eleven-wire integer Walsh transformations modulo 65521 on twelve arbitrary vectors per fixture, then takes the controlled-gate difference directly. It agrees with the separately combined signed Pauli witness on all 24 tests. Only the detector is touched; no large prefix simulation, output reference or timing-based inference is made. The construction stops here rather than treating this as a statement about \(P\) versus \(BQP\).
