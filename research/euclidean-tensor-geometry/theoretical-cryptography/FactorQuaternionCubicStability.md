# Cubic-in-size stability for quaternion radius-two readout

The [polynomial stability theorem](FactorQuaternionPolynomialStability.md) can be sharpened from $O(n^4(\sqrt\epsilon+\delta))$ to
\[
                        O(n^3(\sqrt\epsilon+\delta)).
\]
The hypotheses and output are unchanged: real four-coordinate tensor, product-unit squared norm within $\epsilon$ everywhere on all independent circles, and $1+n+\binom n2$ basis queries of error at most $\delta$. The evaluator is the same graph order and word as before. The change is only in its analysis, with the fixed local analytic lemma used on at most **five** variables.

For constant-margin readout this requires sufficiently small multiples of $n^{-6}$ in squared norm and $n^{-3}$ in basis entries. It does not reach the $t/(2N)$ scale of the [general weak polarized compilation](FactorPolarizedQuaternionEcho.md), and does not prove $P=BQP$.

## 1. A common order at two successive anchors

Use the earlier theorem's notation: tolerance $\lambda=O(\sqrt\epsilon+\delta)$, pure imaginary unit axes $U_i$, components formed from near-parallel pairs, and a directed edge for every pair across components. In different components the axes separate the two local order residuals. A bounded-dimensional subtorus order consistent at a queried anchor therefore has the same cross-component direction there. The global evaluator takes any linear extension of this complete multipartite orientation.

In the induction of the earlier proof, the first site $j$ of the current order is set to its requested angle, and the remaining tensor is reanchored. Let $\mathcal P$ be the old component partition restricted to the remaining sites (keep the old components, even if one was connected through $j$), and let $\mathcal Q$ be the independently formed partition at the new anchor. Consider the **union** of the old and new cross-component edges.

A pair present in both graphs has the same direction: use the uniform local order on the subtorus varying that pair and $j$, which contains both anchors. The union therefore has a single orientation on each of its edges. Its nonadjacent pairs are exactly those in the same class of the common refinement $\mathcal P\wedge\mathcal Q$. Thus it is itself an orientation of a complete multipartite graph.

If it had any directed cycle, a shortest one would be chordless, and in a complete multipartite graph any chordless directed cycle has length three or four. But for such a candidate, take the local subtorus varying its vertices and $j$, through the two anchors. This has size at most five. The bounded-dimensional ordering lemma of [FactorQuaternionExponentialStability](FactorQuaternionExponentialStability.md), §§1–3, gives one total order there with earlier-direction errors $O(\sqrt\epsilon)$, with an absolute constant at these sizes. Choose the constant in $\lambda$ large enough for this lemma. Every edge of the candidate cycle has its large identifying commutator at at least one of the two anchors, so has the direction of that **same** local order. This is impossible. The union hence has a common topological order $\tau$ for the two component graphs.

## 2. Reorder after rounding, not one inversion at a time

For each old component choose one of its axes as a common unoriented line and replace every other axis in the component by the closer sign of the representative. The triangle inequality along the component bounds the change of any individual axis by $O(n\lambda)$. Replacing all axes in any word changes the word by $O(n^2\lambda)$, because all factors are unit and one can telescope this comparison. After replacement every two factors from the same component commute **exactly**, including opposite signs of the representative. The order of all cross-component pairs agrees between the earlier evaluator order and $\tau$. The two rounded words are thus identical: sort by adjacent swaps of inverted pairs, which are all within components. Undoing the replacement yields a total cost $O(n^2\lambda)$ for reordering the unrounded old-axis word into $\tau$.

Do the same for the new axes and new order. Its cost is again $O(n^2\lambda)$. The old and new words in the *same* $\tau$ differ by $O(n^2\lambda)$ using the earlier axis-movement bound (each changes by at most $O(n\lambda)$), and the leading-unit comparison costs $O(\epsilon)$. Consequently one reanchoring step costs $O(n^2\lambda)$ in total instead of $O(n^3\lambda)$. Summing across the decreasing dimensions gives the claimed cubic polynomial. The proof can use exact data at all hypothetical reanchors, with the same tolerance including the top observed error; no new coefficient is queried.

More locally, the comparison only needs the cost of rounding each axis to its component's representative once, not once per inversion. This argument uses no minimum nonzero axis angle or globally fixed partition.

Run `python3 verify_factor_quaternion_common_order.py` for exact common-extension and commutative-rounding checks on rational quaternion words.
