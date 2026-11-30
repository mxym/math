# No physical pin extraction from the frozen all-plus orbits
This narrows the [programmable pair-linear compilation](FactorAdjacentPairLinearUniversality.md). It is an exact, gate-defined obstruction to preparing the *physical one-wire product pins* used by that compilation, if one also fixes each of the two original three-matching gate tables and starts at \(|+\rangle^{\otimes n}\). The result applies to any depth and to any word of the true Z/X local gates from the corresponding table, not just the two timed circuits.

## Fixed dual products and free slots

Write \(a=|1\rangle\) and \(b=|-\rangle\). These two lines are independent. The negative projector of a local even-bank gate is the product \(a^{\otimes3}\) on its triple; for an X-basis gate it is \(b^{\otimes3}\). Their positive eigenspaces are the kernels of these projectors.

The product states \(v_x\) labelled by bitstrings \(x\) are a scaled dual product basis: use \(|+\rangle\) at a zero and \(\sqrt2\,|0\rangle\) at a one. The first factor is orthogonal to \(b\); the second is orthogonal to \(a\). Thus a dual product is fixed by **both types of gate on every true triple** exactly when every triple contains both bit labels. More generally the entire common fixed space \(F\) is the span of exactly those products: in the dual basis each Z-gate kernel removes labels all zero on its triple, each X-gate kernel removes labels all one, and these are restrictions on unique coefficients. Treating both axes on every triple gives a common invariant for every possible word in this table.

For wire \(w\), let \(G_w\) be the span of spectator dual products whose label is allowed with *both* settings of \(w\). Then
\[
 \mathcal H_w\otimes G_w\subseteq F.
\]
It is the largest fixed subspace with this full tensor-factor form on \(w\). Indeed, expanding a candidate spectator vector in its unique dual product basis and tensoring with both dual factors at \(w\) forces support only on labels allowed in both settings.

## Conserved local mass, not an approximate simulation

A product of the actual unitaries acts pointwise as the identity on \(\mathcal H_w\otimes G_w\). Unitarity implies that its orthogonal complement is invariant too. At all times the component in this subspace is therefore
\[
 |+\rangle_w\otimes \Pi_{G_w}|+\rangle_{\bar w}.
\]
Upon tracing the spectators, the cross terms with its orthogonal complement vanish, so every actual reduced state obeys the positive-semidefinite inequality
\[
 \rho_w\succeq p_w |+\rangle\langle+|,\qquad
 p_w=\|\Pi_{G_w}|+\rangle_{\bar w}\|^2.
\]
For \(p_w>0\), a pure output wire must be exactly \(|+\rangle\); in particular this orbit cannot prepare any exact \(|0\rangle\), \(|1\rangle\) or \(|-\rangle\) physical pin on that wire. Quantitatively the two Z probabilities are each at least \(p_w/2\), and the trace distance from \(|-\rangle\) is at least \(p_w\) by the \(X\)-basis measurement. No final answer, even a partial phase trajectory, is needed to compute the invariant for the frozen instances.

### Exact interval from an integer Gram matrix

For the free labels used to define \(G_w\), the rescaled spectator vectors have unit overlap with \(|+\rangle_{\bar w}\). Their Gram entries are \(K_{xy}=2^{|x\cap y|}\), because a matching pair of ones contributes \(2\) and the three other local overlaps contribute \(1\). These products are linearly independent. In particular \(p_w=\mathbf 1^TK^{-1}\mathbf1\). The full spectator Gram is a tensor power of
\[
 \begin{pmatrix}1&1\\1&2\end{pmatrix},
\]
whose smallest eigenvalue \((3-\sqrt5)/2\) exceeds \(3/8\); a principal submatrix \(K\) has the lower spectral bound \((3/8)^{n-1}\). For any dyadic candidate \(a\), write \(r=\mathbf1-Ka\) and \(s=2\mathbf1^Ta-a^TKa\). Exact completion of the square yields
\[
 s\le p_w=s+r^TK^{-1}r\le s+(8/3)^{n-1}\|r\|^2.
\]
The verifier obtains a floating proposal, quantizes it, and certifies both endpoints with Python integers and rational arithmetic. Neither a numerical inverse nor the proposed residual is trusted without this check.

| Frozen table | Common fixed dimension | Range of spectator witness counts | Uniform \(p_w\) lower bound | Largest computed upper endpoint, rounded up |
| --- | ---: | ---: | ---: | ---: |
| 15 wires, 16-bank comparison | 428 | 52–102 | \(0.085261\) | \(0.114839\) |
| 18 wires, 10-bank comparison | 1544 | 190–304 | \(0.063466\) | \(0.078842\) |

All per-wire mass intervals have width below \(10^{-10}\). In particular even \(\lVert\rho_w-|-\rangle\langle-|\rVert_1/2\le0.05\) is impossible on any physical wire by these exact inequalities. This rules out the known direct product-pin preparation route on these tables; it does not rule out encoding pins nonlocally, changing the initial state, changing the actual table, or a different universality construction. Nor does it establish an output-bias error for a classical simulation or a complexity separation.

## Why this is a joint restriction

The conclusion above is not an invariant of the all-plus input **alone**. On nine wires indexed by \(\mathbb F_3^2\), take the four triple matchings from the parallel lines of the four directions. Distinct directional matchings are pair-linear. The sequence of direction indices \(0,1,2,3,1,0,3,2\) uses every direction in each parity, and even its cyclic wrap preserves adjacent pair-linearity. Exhaustive verification of the 512 dual labels shows that none is allowed: the common fixed subspace of this form is zero. This removes the present obstruction in an explicit all-plus programmable setting; it does not show that a pin is actually reachable there, or that the all-plus programmable family is universal.

## Independent checks

The optional test rebuilds fixed labels from integer signed computational fibers on a separate nine-wire three-direction control and obtains exactly the same 42 labels over all 512; it independently forms the spectator Gram from explicit integer product vectors and solves one projection by exact elimination, giving \(2/9\). Twenty-four small integer-evolved orbit controls check the claimed two-by-two positive-semidefinite inequality at every site. The default checks both true gate tables and the four-direction counterexample to this invariant being universal under reprogramming. None of these checks performs a frozen-case full simulation.
