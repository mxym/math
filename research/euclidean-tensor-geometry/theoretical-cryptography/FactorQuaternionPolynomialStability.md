# Polynomial-stability radius-two readout for near-normed quaternion tensors

This removes the exponential loss of [FactorQuaternionExponentialStability](FactorQuaternionExponentialStability.md). A four-real-coordinate amplitude tensor with inverse-polynomial norm error on **all independent unit inputs** can be evaluated from its radius-two basis entries if the precision and norm error are small enough powers of the size. No global axis-separation promise is needed. The argument uses the earlier analytic ordering lemma **only on at most four variables**, then reanchors when taking slices. It does not supply a general BQP compiler to four real coordinates.

## Theorem

Let $F:(\mathbb R^2)^n\to\mathbb H$ be real multilinear, and suppose
\[
 \left|\,|F(v)|^2-1\,\right|\le\epsilon
 \qquad\text{for every }v_i\in S^1.
\]
For sufficiently small absolute $\epsilon$, the $1+n+\binom n2$ basis entries of Hamming weight at most two determine, by a deterministic polynomial-time construction, a normed quaternion word $W$ with
\[
                   \sup_v |F(v)-W(v)|\le C n^4\sqrt\epsilon .
\]
If the supplied entries have additive error at most $\delta$, for sufficiently small absolute $\delta$, replace the bound by $C n^4(\sqrt\epsilon+\delta)$. There is no lower bound on any nonzero commutator. The constructed word is a unit quaternion times the ordered product of unit-axis factors $a_i+b_i U_i$ for $v_i=(a_i,b_i)$. Bit complexity is polynomial in $n$ and input/requested precision. In particular any inverse-polynomial error of order smaller than $n^{-8}$ in the squared norm, and smaller than $n^{-4}$ in the entries, is adequate for constant-error readout. All implicit constants are absolute.

## 1. The bounded-dimensional input lemma

Put $\theta_i$ for the unit-pair angles, $g=|F|^2$, $Q=F/\sqrt g$, and $V_i=Q^{-1}\partial_iQ$, a pure imaginary quaternion. Write $E_{ij}=\partial_iV_j$. The following are established in §§1–3 of the linked near-norm theorem:
\[
 |V_i|=1+O(\epsilon),\quad
 \partial_i V_i=O(\epsilon),\quad
 E_{ji}-E_{ij}=[V_i,V_j].
\]
For a restriction varying a coordinate set of size at most four and fixing all other unit pairs **arbitrarily**, there exists a total order of the varying coordinates such that
\[
                  \sup|E_{ij}|\le d=K\sqrt\epsilon
                 \quad\text{for every earlier $i$, later $j$.}          \tag{1}
\]
Use one uniform absolute constant $K$ for the finitely many sizes through four. This is the **existence proof of the differential order** in the linked result, not its evaluator or its dimension-dependent global approximation. For convenience, its inputs are the pointwise opposite-error product $|E_{ij}|\,|E_{ji}|=O(\epsilon)$, Laurent numerator degrees bounded in each variable, constant-dimensional Mahler product bound choosing one uniformly small direction, and the quarter-turn argument allowing reversal of any directed-triangle edge at error $O(\sqrt\epsilon)$. The high-dimensional Mahler bound is not invoked here.

At any anchor, let $L=Q(0)$ and $U_i=V_i(0)/|V_i(0)|$, writing zero for the local anchor in its free variables. The raw radius-two entry $D_{ij}=\partial_i\partial_jF(0)$ satisfies
\[
   L^{-1}D_{ij}-U_iU_j=E_{ij}(0)+O(\epsilon).                       \tag{2}
\]
Indeed $Q^{-1}\partial_i\partial_jQ=E_{ij}+V_iV_j$; changing normalized derivatives to raw ones costs $O(\epsilon)$ because all these fixed low-order derivatives of $g-1$ are $O(\epsilon)$. Also $L$ and $U_i$ are obtainable by normalizing the empty entry and the imaginary part of $L^{-1}\partial_iF(0)$, respectively. These normalizers are bounded below uniformly.

## 2. Construct an order from the anchor

For imaginary unit quaternions set
\[
 r(U,V)=\min(|U-V|,|U+V|).
\]
This is a metric on unoriented lines and $\sqrt2\,r(U,V)\le|[U,V]|\le2r(U,V)$. Choose a tolerance $\lambda\ge d$ large enough to absorb fixed multiples of $\epsilon$, entry errors and arithmetic rounding; it can be $O(\sqrt\epsilon+\delta)$ rounded upward. Use approximate unit axes $\widehat U_i$ from the observed entries, with $|\widehat U_i-U_i|\le \lambda$ and in fact as small a fixed fraction of $\lambda$ as needed by enlarging its absolute constant. Connect $i,j$ if $r(\widehat U_i,\widehat U_j)\le 8\lambda$ and take connected components. True axis distances within any component are $O(n\lambda)$ by the triangle inequality, even if the component contains no common exact axis.

For each pair in **different** components, its true commutator norm is $>8\lambda$, using the small-fraction axis accuracy above. Equations (1)–(2) distinguish its order: compare $L^{-1}D_{ij}$ to $U_iU_j$ and $U_jU_i$, using the observed approximations. One residual is at most a fixed small multiple of $\lambda$, while the other is separated by the cross-component commutator. Direct this edge from the earlier to the later index. Equivalently use the sign of the difference of the two candidate distances. The threshold $8$ can be increased by an absolute factor with no other change. In particular the cross-component direction is the unique one consistent with **any** local order from (1) on a slice containing this pair and the anchor.

This is an orientation of a complete multipartite graph, with no intra-component edges. It is acyclic. Otherwise a shortest directed cycle has no chord: a chord would create a shorter directed cycle in one of its directions. A chordless cycle of length at least five is impossible here, since the two consecutive indices in positions two and three after index zero are both non-neighbors of index zero. They would have to belong to the same component as index zero and hence be non-neighbors of each other. A directed triangle or four-cycle is ruled out by (1) on exactly those indices with other coordinates held at the anchor. Obtain a topological order $\pi$. Any topological order is allowed.

The actual construction returns
\[
              W(v)=\widehat L\prod_{i\in\pi}(a_i+b_i\widehat U_i).
\]
It requires no entries at other anchors. The remainder of the proof analyzes why this order works.

## 3. One slice can be reanchored without accumulating angular errors

Analyze the word with the true $L,U_i$ but the order from §2. Let $j$ be its first coordinate and set $\theta_j=t$ to its requested value, taking $|t|\le\pi$. At the new anchor all other angles are still zero. Use $L'$, $U'_i$ for the true normalized data at the new anchor and consider the $(n-1)$-variable restricted tensor. The initial unit satisfies
\[
                 L'=L e^{tU_j}+O(\epsilon),
\]
either by its exact linear dependence before normalization or by $\partial_j V_j=O(\epsilon)$.

We claim every remaining axis moves at most $O(n\lambda)$. If $i$ was in a different component from $j$, the chosen order has $j$ before $i$. The two-variable version of (1) forces that same orientation on the entire $(i,j)$ slice through the old anchor, since the anchor commutator distinguishes it. Hence $\partial_j V_i=O(d)$ along the traversed line, and $U'_i-U_i=O(d)$. If $i$ was in the same component, either that derivative is small or $\partial_j V_i=[V_i,V_j]+O(d)$ on the line, by (1) and the difference identity. Along the line $V_j$ differs from its starting value by $O(\epsilon)$. In the second case solve the rotation equation by constant-axis quaternion conjugation, with $O(d)$ integrated error; multiplication by units is norm preserving. The initial $V_i$ is within $O(n\lambda)$ of the **line** of the axis of rotation, so it moves by at most $O(n\lambda)$ regardless of the rotation angle. Normalizing axes does not change the order of the bound.

At this new anchor build an order $\pi'$ for the remaining variables using §2, **with exact slice data and the same tolerance** $\lambda$. This is only for the inductive proof, not an operation performed by the evaluator. Compare this new order to $\pi$ restricted to the remaining variables. If a pair $i,k$ belongs to different components both before and after the slice, its direction did not change. On the three-variable slice $(i,k,j)$ through the old anchor, (1) chooses one order uniformly. Its direction on $(i,k)$ must coincide with the old anchor choice and with the new anchor choice by uniqueness at both. Thus any relative-order reversal between the two lists involves a pair sharing a component at **some** anchor. Its commutator in the new axes is $O(n\lambda)$: if it shares a component at the new anchor this is immediate; if at the old anchor, use the axis movement estimate just proved.

Two orders can be changed into one another by adjacent swaps of precisely inverted pairs. Reordering the product using the new axes therefore costs $O(n^3\lambda)$: a swap of $a_i+b_i U'_i$ and $a_k+b_k U'_k$ costs at most $|[U'_i,U'_k]|$ with all other factors unit. Replacing the new axes by the old ones costs $O(n^2\lambda)$ in the product by ordinary telescoping; replacing $L'$ by $L e^{tU_j}$ costs $O(\epsilon)$. In total, the normed word chosen for this restricted tensor differs from the corresponding parent word evaluated at $\theta_j=t$ by $O(n^3\lambda)$.

## 4. Induction, precision, and use in simulation

The theorem now follows by applying §3 recursively to smaller tensors. Every restriction inherits **the same** $\epsilon$ promise and hence the same absolute local derivative bound. At steps below the top choose exact anchor data, for the existence argument. The comparison errors sum as $\sum_{k\le n}O(k^3\lambda)=O(n^4\lambda)$, without reusing accumulated axis errors as new perturbation tolerances. At zero remaining variables the difference is only normalization $O(\epsilon)$. Using estimated axes and the leading unit in the actual top word adds $O(n\delta)$, already absorbed. This reanchoring and unit-multiplicative error control are what avoid the exponential factor in the original full-torus direction argument.

For finite-precision evaluation the normalized entries, component graph comparisons, order residuals, and product can all use rational intervals or rounded arithmetic. Choose the computed axes exactly unit or approximate them to a much smaller tolerance and analyze the corresponding virtual unit axes. With comparisons made at precision a small fraction of $\lambda$, any decision on a near-threshold graph edge still implies distance $O(\lambda)$ for joined pairs and the distinguishing gap for separated pairs. Cross-component residuals have an absolute-factor gap on the scale $\lambda$, so the directions are unambiguous. A dyadic upper bound on $\sqrt\epsilon+\delta$ may be supplied or computed from error bounds. The exact noiseless limit also follows from the separate [exact normed theorem](FactorQuaternionNormedTensor.md). All measured entries and all true normalization denominators stay bounded by absolute constants above and below where required. The work and precision are polynomial in $n$ and the bit lengths.

**Relation to the main question.** To deterministically simulate arbitrary BQP via this approach, a uniform compiler would still have to produce four real multilinear outputs with a true decision gap, polynomial-time access to the specified basis entries, and the required inverse-polynomial all-independent-angle norm bound. The earlier [polynomial-dimensional seeded sketch](FactorSeededPauliSketch.md) supplies the last two only in a polynomial output dimension, not four. The present argument removes an exponential precision requirement; it does not give the missing dimensional compression or prove $P=BQP$.

Run `python3 verify_factor_quaternion_polynomial_stability.py` for the finite multipartite order, reanchor, and quaternion swap checks.
