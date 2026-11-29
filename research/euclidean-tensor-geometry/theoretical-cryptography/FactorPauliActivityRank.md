# An exact activity-rank receiver for Clifford–Pauli circuits

This is a white-box deterministic parameterization of the Pauli expectation in the [four-coordinate compiler](FactorPolarizedQuaternionEcho.md) and the continuous mean in the [four-use static completeness result](FactorFourUseStaticBQP.md). It counts the linear rank of **which rotations anticommute with the current Pauli**, not the number of rotations, the width, or the total number of Pauli terms. When this parameter is small, exact aggregation avoids enumerating individual paths. No universal low-rank compiler is proved.

## 1. The affine support and the activity map

Take a Clifford circuit with $t$ Pauli rotations, stabilizer input, and one Pauli observable. Push its fixed Clifford gates into the axes and endpoint; any stabilizer preparation can be absorbed, so the input of the backward calculation is ultimately tested on $|0\cdots0\rangle$. Index the signed axes in **backward** order by Hermitian Paulis $P_j$ with binary symplectic labels $p_j$; let $r_0$ be the observable's conjugated initial label. Write one rotation as $\exp(i\theta_j P_j/2)$. On an anticommuting Pauli $R$ its backward action is
\[
            R\longmapsto \cos\theta_j R-i\sin\theta_j P_j R,
\]
and on a commuting $R$ it leaves $R$ unchanged. Assign $y_j=1$ to the sine branch and $y_j=0$ otherwise. A path's abstract activity vector is the affine map
\[
 h(y)=h_0+Dy,\qquad
 (h_0)_j=\omega(p_j,r_0),\qquad
 D_{ji}=\begin{cases}\omega(p_j,p_i)&i<j,\\0&i\ge j.\end{cases}
 \tag{1}
\]
Here $\omega$ is the usual binary symplectic commutator form. This follows from the current label $r_0+\sum_{i<j}y_i p_i$, even as a formal path before imposing validity. A path is valid at step $j$ exactly when $y_j=0$ or $h_j=1$.

The condition that the final Pauli have no $X$ component is affine in $y$, hence describes a binary affine space $S$. Only this space can contribute. An optional polynomial-time tightening is to project $S$ onto $(y_j,h_j)$, remove the forbidden point $(1,0)$, and impose the affine hull of the remaining pairs. If there are no remaining pairs, the answer is zero. Iterate until stable. This never removes a valid path and every nontrivial step lowers the dimension. Denote the dimension of the affine image $h(S)$ by $k$ after this step (or before, if omitted).

At fixed $h\in h(S)$, enforce the linear fiber $h(y)=h$ and $y_j=0$ where $h_j=0$. These are exactly the validity conditions for this fiber. In scalar coefficients there are no further path selection constraints. The last Pauli, including its phase, is
\[
                (-iP_t)^{y_t}\cdots(-iP_1)^{y_1}R_0 .
\]
Use the convention $i^\alpha X^a Z^b$: each multiplication contributes a phase bilinear over the bits, multiplied by two in the exponent mod four. Thus its phase on the fiber is $i^{q(y)}$, with $q$ a quadratic mod-four polynomial having **even cross coefficients**. Imposing additional affine constraints and reparameterizing the fiber preserves this form. To see this, a binary affine linear function lifted to integers mod four has degree at most two with even cross coefficients, and a cross term with an existing factor of two only needs substitution mod two.

## 2. Equal-magnitude Clifford+$T$ readout

At each non-Clifford $T$ position the Bloch angle is $\pi/4$ (or absorb the negative sign into $P_j$). Then every contribution in a fixed nonempty activity fiber has the same magnitude $2^{-|h|/2}$ and a phase given by the preceding quadratic. The observable expectation is the sum over at most $2^k$ activity masks of this factor times a quadratic Gauss sum on the corresponding affine fiber. This gives a deterministic exact bit algorithm in $2^k\operatorname{poly}(\text{circuit size})$, returning the real value in $\mathbb Q(\sqrt2)$. It does not depend on the number of terms in the Pauli expansion.

For completeness such a Gauss sum can be eliminated directly. In free binary coordinates $x$, split the phase as $q_0(x')+a x_1+2x_1\ell(x')$, with $\ell$ binary affine. Summing $x_1$ gives the multiplier $1+i^a(-1)^\ell$. For even $a$ it is twice the indicator $\ell=a/2\bmod2$, a new affine condition. For $a=1$ it is $(1+i)i^{-\ell}$, and for $a=3$ it is $(1-i)i^\ell$. The remaining exponent has the same form. Repeat, eliminating an affine constraint when it is nontrivial. All coefficients and the number of saved bit operations are polynomial; denominators and algebraic numerators have only polynomial bit length.

The rank criterion is invariant under swapping adjacent commuting transported rotations (without changing their labels), since the exchanged pair contributes zero to (1), and all other relative orders stay fixed. Low $k$ is not necessary for efficient simulation: take alternating $X,Z$ rotations on one qubit. Before optional tightening the strict triangular map has rank $t-1$ since each entry just below the diagonal is one, and restricting to the terminal $X$-zero hyperplane loses at most one rank. Direct two-by-two matrix multiplication is nevertheless efficient. This example concerns the pre-tightening parameter; it does not assert a lower bound on every optimized decomposition of the same circuit.

## 3. Independent shared angles of multiplicity at most four

Now each $\theta_j$ is one of the independent uniform angle labels; signs are still included in $P_j$, and the labels may be interleaved arbitrarily. Fix $h$ as above. At each label let $a$ be the number of active occurrences and $b$ the number of sine choices there. Its mean weight, separate from the Pauli path phase, is
\[
        \mathbb E_\theta \cos^{a-b}\theta\,\sin^b\theta .
\]
It vanishes unless both exponents are even. Thus discard any fixed mask with an odd $a$, and for the other masks impose even parity of sine bits at each label by linear equations. If $a=0$ the factor is one; if $a=2$ either surviving choice has factor $1/2$. Therefore for maximum label multiplicity at most three, this works with exactly the same $2^k\operatorname{poly}$ complexity, with dyadic arithmetic.

If $a=4$, write the four sine bits $y_1,y_2,y_3,y_4$ within the label. Already their parity is even. The mean weight is $3/8$ when these four bits are all equal, and $1/8$ otherwise. Put $u=y_1+y_2$ and $v=y_1+y_3$ in binary arithmetic. The Boolean quadratic $Q=u+v+uv$ is zero exactly in the all-equal case, so the weight is
\[
                       \frac14+\frac18(-1)^Q.                \tag{2}
\]
On a fixed surviving affine fiber, express all these $Q$ in its free coordinates, and let $\rho_h$ be the rank of their degree-at-most-two Boolean functions modulo constants. A constant term just changes the sign of the $1/8$ coefficient. Maintain a table of coefficients indexed by the form span: multiply each of the factors (2) by a no-shift and a shift by its quadratic row. At most $2^{\rho_h}$ entries appear. This is an exact expansion, including cancellations when different products produce the same form. Multiply each expansion term by the ordinary Pauli phase and evaluate the Gauss sum of $q+2Q_{\mathrm{term}}$. The even cross-coefficient condition still holds.

In total, also for static maximum-multiplicity-four circuits the mean of the one-bit acceptance can be evaluated exactly in
\[
           \operatorname{poly}(\text{circuit size})\,
                 \left(2^k+\sum_{\text{nonempty }h}2^{\rho_h}\right)
          \ \le\ 2^{k+\max_h\rho_h}\operatorname{poly}(\text{circuit size}).
\]
The ranks for the individual nonempty fibers can be computed when the fibers are generated. The four-use part uses the actual continuous integer moments and does not replace them with the four-point Clifford grid.

## Scope and replay

The Pauli path expansion and its cosine/sine branches are standard; see [Simulating quantum circuit expectation values by Clifford perturbation theory](https://arxiv.org/abs/2306.04797) and [Classical simulations of noisy variational quantum circuits](https://www.nature.com/articles/s41534-024-00955-1). Binary linear/quadratic stabilizer phase conventions are discussed by [Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0304125). The parameter here is the **affine rank of the ordered activity map on terminal support**, followed by the four-use moment forms on its fibers, rather than truncating the number of paths or the Pauli weights.

If a deterministic uniform polynomial compiler from arbitrary BQP into the unaveraged low-$k$ case, or into the static four-use case with $k+\max_h\rho_h=O(\log n)$ and a maintained decision gap, were found, this would give deterministic polynomial readout. It is a sufficient criterion, not an assumed property of the hard instances. Neither the Fourier completeness theorem nor the compact quaternion compilation implies these rank bounds. Ordinary P versus BQP is not settled.

Run `python3 verify_factor_pauli_activity_rank.py` for exact phase, fixed-angle and shared-angle cross-checks.
