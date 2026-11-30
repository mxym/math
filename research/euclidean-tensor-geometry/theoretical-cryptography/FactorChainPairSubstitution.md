# Chain-pair substitution and unbounded four-type peeling obstructions

In a [local-axis chart](FactorThresholdStarRecord.md), a static Clifford record is described by a symmetric binary matrix \(H\) and syndrome matrix \(E\): its isotropic group is
\[
                    \{(a,Ha):E a=0\}.
\]
The record is exactly uniform iff it has no **bad support**, a nonzero \(a\) for which \(Ea=0\) and \((Ha)_i=0\) on every selected coordinate \(i\). A type is the pair consisting of a column of \(E\) and the corresponding diagonal entry of \(H\). A uniform chart must have entry \(1+d\) off diagonal between distinct vertices of a type with diagonal \(d\).

This note gives an exact substitution rule for such charts, with **no increase in retained qubits**, and a four-state contraction of the substitution. As a consequence the failure of the [three-type peeling rule](FactorThreeTypePeeling.md) at four types admits arbitrarily large examples even after same-type twins are merged. These examples are nevertheless tractable by contraction of a paired chain.

## 1. Exact uniformity under substitution of a matching of pairs

Start from a finite skeleton \((H,E)\). Pick disjoint pairs of vertices, with different types within each pair. For each picked \(u,v\), replace \(u\) by a nonempty cluster \(U\) of copies and \(v\) by a nonempty cluster \(V\) of copies. Keep the syndrome column and diagonal of the copied vertex on each copy. Within its clone cluster use off-diagonal entry \(1+d\), where \(d\) is the copied diagonal. All other entries between different skeleton nodes remain inherited, except the \(U,V\) rectangle of each picked pair. Fill that rectangle by an arbitrary zero-one matrix \(B\) with the reverse block its transpose. A chain rectangle means that its row neighborhoods are nested (or equivalently it contains neither two-by-two checkerboard).

**Substitution criterion.** The expanded chart is exactly uniform if and only if:
1. Each substituted rectangle is a chain.
2. Every skeleton variant obtained by setting each picked edge to any value that occurs in its substituted rectangle is exactly uniform.

When a rectangle is constant only its one edge value is tested; a mixed chain tests both. The criterion does not require the different syndrome types to be linearly independent. The rank of \(E\), hence the retained-qubit count, is unchanged because repeated columns do not alter its span.

Necessity of the chain condition follows by selecting the two rows and two columns of a checkerboard: the two selected clones of either cluster have zero total syndrome, each gets own-cluster parity one, and each gets across-cluster parity one. This is a bad support. Necessity of the skeleton conditions follows by lifting any skeleton bad support: pick one representative per selected skeleton vertex, choosing for each selected pair representatives whose edge has the desired value. The chosen pairs are disjoint, so the representation of one pair does not obstruct another. All phases and row equations on the lifted support agree with the bad skeleton support.

For sufficiency, consider a bad support of the expanded chart, and project it to cluster parities \(p_i\in\mathbb F_2\) (a singleton keeps its one bit). Its syndrome is the original \(Ep\). Within a chosen pair \(U,V\), contributions to any selected copy in \(U\) from outside \(V\) are the same: phase-table entries to other macro vertices are inherited, and within-cluster off-diagonal entries are constant. Thus the across-rectangle parity is a constant \(r\) on selected vertices in \(U\). Similarly it is a constant \(s\) on selected vertices in \(V\); use zero for a vacuous side when needed. Counting the same rectangle's selected edges mod two gives
\[
                             p_u r=p_v s .
\]
If \(p_u=p_v=1\), then \(r=s\); choose this as the skeleton edge value. It is permitted when the rectangle is mixed, and equals its fixed value in a constant rectangle. If only \(p_u=1\), then \(r=0\), as required when \(v\) is absent; the opposite case is symmetric. At a surviving macro vertex the own-cluster contribution is exactly its copied diagonal (there are an even number of *other* selected copies). Thus if \(p\ne0\), it is a bad support of one allowed skeleton variant, a contradiction.

If \(p=0\), every selected cluster has even cardinality. All contributions from inherited edges between different macro vertices vanish, and at any selected copy the diagonal plus own-cluster contribution is one. Any nonempty selected group therefore requires its paired group to be nonempty, and both must have all-odd incidence across their selected rectangle. This is impossible for a chain with both sizes even: the chain row with smallest neighborhood must have an odd, hence nonempty, neighborhood, and any column in it sees **all** selected rows, an even number. There is no bad support with \(p=0\), completing the criterion.

## 2. Four-state contraction

For a specified uniform record, the conditional vector is the signed quadratic coset sum in [the threshold-star note](FactorThresholdStarRecord.md), with its exact Born normalization. Give each expanded vertex its unary weight for bit zero or one, including its record sign and diagonal phase. For one replaced pair \(U,V\), contract its entire weighted sum separately for each of the four pairs of parities \((p_u,p_v)\), with both within-cluster phases and the chain rectangle phase included.

Order \(U\) by nested neighborhoods. In this order every \(V\) vertex has a suffix of \(U\) as its neighborhood. Insert the \(V\) vertex just before the first member of its suffix, or at the end for an empty suffix. Its interactions with earlier vertices of \(U\) are all zero. Conversely each \(U\) vertex sees all previously inserted \(V\) vertices. Two prefix parity bits, for the selected bits of \(U\) and those of \(V\), suffice for each quadratic phase: own-cluster interactions use the corresponding bit times the constant within-cluster edge; a selected \(U\) bit also uses the \(V\) prefix parity. Multiply by the unary factor and update the two parity bits. This is a four-state exact transfer in time polynomial in the cluster sizes, or linear in their sum given the insertion ordering.

Every external interaction of a clone cluster depends only on its parity. All inherited edges between different pairs, or between a pair and the unexpanded skeleton, contribute their original quadratic sign on the corresponding parities. Thus substitute each computed two-bit weight for its pair in the skeleton sum, leaving \(E p\) as the output syndrome. The whole conditional vector is polynomial-time computable for a fixed skeleton, or even a skeleton of logarithmic size if one enumerates all its parity vectors. This factorization uses specified or recognized clone pairs, and does not assert that arbitrary uniform charts have such a decomposition. It is exact in the fixed-number-field input convention of the earlier simulation notes.

## 3. Arbitrarily large four-type cores

Use the four-type twelve-site chart of the [peeling note](FactorThreeTypePeeling.md), with four independent syndrome columns, three sites per type, all diagonal entries one, and rows encoded by low-bit-first masks:
\[
 H=(377,290,364,3661,593,3815,3709,3232,1287,632,1512,2280).
\]
The type masks are \(7,56,448,3584\). The attached checker verifies directly both the original chart and the chart with entry \((0,9)\) and its transpose flipped have no bad support. (The original entry is zero.) Replace vertices \(0,9\) by two sets of \(r\ge2\) copies, with the strict staircase chain \(B_{ij}=\mathbf1[i\le j]\). By the criterion, every such chart is exactly uniform. There are \(2r+10\) sites and still precisely four types and four retained qubits.

No vertex is eligible for the earlier greedy step, which required constant adjacency separately to each other type. Every unchanged vertex retains any previous mixed neighborhood because a replaced vertex is represented by at least one copy of each inherited edge. Both replaced vertices have a mixed neighborhood into the **third** type (mask \(448\)), unaffected by their modified mutual block; all their copies retain this mix. Nor are there same-type twins: different copies within a new cluster are distinguished by the strict chain into the other cluster; each replaced vertex already differs from both of its old same-type peers outside the replaced pair; and unchanged old pairs keep any previous distinctions. The base comparisons are exact short checks.

Thus the four-type issue is not a bounded-size endgame for the greedy algorithm, even with same-type twin merging. In this family the obstruction is still classically easy by the paired-parity contraction above. No hardness of conditional evaluation, and no obstruction to other charts, decompositions, or an eventual general quantum simulation, is implied.

Run \(\texttt{python3 verify_factor_chain_pair_substitution.py}\) for the exact small replays of the criterion and of four-state Gaussian-integer signatures, the checkerboard negative example, and the uniform, nonpeelable, twin-free construction. The standard contraction viewpoint is as in [Van den Nest et al.](https://arxiv.org/abs/quant-ph/0608060); the all-variants parity reduction here is the condition ensuring that this particular substitution preserves the uniform receiver.
