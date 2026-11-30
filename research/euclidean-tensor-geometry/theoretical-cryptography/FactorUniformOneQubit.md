# Exact one-qubit residuals of uniform equatorial Clifford records

Let \(m\) qubits be prepared independently in known pure equatorial states
\[
              |\psi_j\rangle=(|0\rangle+\lambda_j|1\rangle)/\sqrt2,
              \qquad |\lambda_j|=1,
\]
with both \(X\) and \(Y\) expectations nonzero. The phases may come from any fixed finite algebraic alphabet, including standard \(|T\rangle\) states. Apply a specified Clifford and measure all but one output qubit in the computational basis. Arbitrarily many extra clean input wires may also be included, with all but one of the *total* output wires measured.

There is a deterministic polynomial-bit-time test of whether the whole joint record is exactly uniform. If it is, the three Bloch coordinates of the remaining qubit conditioned on **any specified full record** are exactly computable in polynomial bit time. This does not scale exponentially with the number of measured checks, their total \(X\)-rank, or the reciprocal of the raw record probability. In the pure-resource case with \(m-1\) checks, a uniform partial group has a rigid normal form: its genuinely non-diagonal checks make a path in independent repetition coordinates, attached to the last qubit through one endpoint. The bound is special to **one retained qubit and exact uniformity**; an individual accepted record of inverse-polynomial or known raw probability is not a substitute for either hypothesis.

## 1. Uniformity is disjointness from every axis assignment

First take no clean ancillas. The phaseless commuting measurement space \(G\) has dimension \(m-1\). For each assignment \(\xi\in\mathbb F_2^m\) let \(D_\xi=\{(x,z):z_i=\xi_i x_i\text{ for all }i\}\), the product of one \(X\) or \(Y\) axis per input. The nonzero local Pauli expectations occur on \(I,X,Y\), not \(Z\). Hence uniformity of the whole measurement record is equivalent to
\[
                          G\cap D_\xi=\{0\}
                               \quad\text{for every }\xi .
 \tag{1}
\]
Indeed a nonzero group element has a nonzero expectation iff all its local labels are among \(I,X,Y\), iff it occurs in at least one \(D_\xi\); the Fourier basis of the record is indexed bijectively by \(G\). The choice of measured eigenvalue signs does not affect this test.

Let \(U=\operatorname{im}X|_G\), with rank \(r\), and let \(K=\{z:(0,z)\in G\}\). Thus \(\dim K=m-1-r\) and \(K\subset U^\perp\). Fix a physical \(m\times r\) representation \(M\) of \(U\) with the standard basis among its physical coordinate rows. There is a canonical extension of \(G\) preserving this \(X\)-space, namely \(L=G+(0,U^\perp)\). It is Lagrangian with the expression
\[
 L=\{(Ma,z):M^Tz=Ba\},\qquad B=B^T.
\]
Choose \(w\in K^\perp\setminus U\). There is a linear functional \(\kappa\cdot a\) on the \(r\) coordinates such that
\[
 G=\{(Ma,z):M^Tz=Ba,\ w\cdot z=\kappa\cdot a\}.
 \tag{2}
\]
All data are obtained from the input stabilizer matrices by binary elimination. Replacing \(w\) by \(w+Ma_0\) replaces \(\kappa\) by \(\kappa+B a_0\) and does not change \(G\).

Under (1), every \(L\cap D_\xi\) has dimension at most one, since \(G\) is a hyperplane of \(L\). By the [axis-intersection formula](FactorTBasisCollision.md), this dimension is
\(\operatorname{nullity}(B+\sum_i \xi_i b_i b_i^T)\), where \(b_i^T\) are the coordinate rows of \(M\). Fix all extra coordinates beyond a row basis; vary the \(r\) basis bits. The symmetric matrix with these freely varying diagonal entries always has nullity at most one. Its off-diagonal graph must be a path when \(r>0\).

For completeness this last implication does not rely on mixing up average and maximum nullity. For a graph with all binary diagonal completions of nullity at most one, a disconnected graph would admit nullity at least two (choose diagonal row sums separately on two components). Pivot on a diagonal \(1\) at any vertex; all completions of the local-complement-and-delete graph likewise have nullity at most one. Inductively that smaller graph must be a path. The short structural argument in [the companion graph extremum](FactorTBasisCollision.md) then forces the original graph to be a path: any degree at least three must be universal, and universally adjacent vertices, cycles, and the remaining small orders are excluded there. Conversely every diagonal completion of the tridiagonal path has nullity at most one. This maximum-nullity characterization is also noted in [Safarji–O'Brien–Quinlan, §2](https://arxiv.org/html/2509.10332v1). The raw record's uniformity has been used pointwise in (1), not as a moment estimate from a few sampled axes.

It follows, by the same single-clique-toggle argument as in [the equality classification](FactorTBasisCollision.md), that every coordinate row is zero or one-hot, with only a possible extra all-ones row at \(r=4\): switching any single extra bit must preserve a path graph. We next remove that exception and identify precisely which hyperplane is allowed.

## 2. Exact hyperplane classification

When \(r=0\), there are only diagonal measurements and uniformity holds. Assume \(r>0\) and order \(B\)'s off-diagonal path. For a singular completion of any binary path, the nonzero kernel vector has both endpoints equal to one and has no two consecutive zeros, by the tridiagonal recurrence. Conversely every such vector occurs for some choice of the diagonal: where the vector is one, set that diagonal from the sum of its two neighbors; where zero, the neighbors are both one. The one-vertex convention gives the vector \(1\). Thus if a binary linear functional takes value one on all such vectors, it must select exactly one endpoint. For an interior coordinate, compare the all-ones vector with the vector having only that interior coordinate zero; the coefficients in the interior must vanish. At the two endpoints their sum must be one.

For each one-hot type \(e_i\), all \(w\)-entries on the corresponding physical sites must be equal. To see this, keep the completion's nonzero kernel vector \(a=\mathbf 1\), and flip two local bits of this type; the completion matrix stays unchanged, while \(w\cdot(\operatorname{diag}(\xi)Ma)\) would change if those two \(w\)-entries differed. But by (1) and (2) the expression
\[
                       w\cdot(\operatorname{diag}(\xi)Ma)+\kappa\cdot a
 \tag{3}
\]
must equal one whenever \(a\ne0\) lies in the completion's kernel. The all-ones kernel can always be arranged by the basis-coordinate diagonal bits. Subtract a vector in \(U\) from \(w\) to make it zero on every one-hot type (and update \(\kappa\)).

If the exceptional all-ones type occurs at \(r=4\), let \(J\) denote its nonempty set of physical sites. All entries of \(w\) on \(J\) must again be equal, now by taking a path kernel with one isolated interior zero, hence odd parity, and flipping two \(J\)-bits while keeping their sum even. Write their common value as \(\omega\). When the sum of the \(J\)-bits is zero, the off-diagonal graph is the original path and (3) becomes \(\kappa\cdot a\). Thus \(\kappa=e_1\) or \(e_4\). When that sum is one, the graph is the complement path, whose endpoints are the original interior vertices \(2,3\). Then (3) is \((\kappa+\omega\mathbf1)\cdot a\), so \(\kappa+\omega\mathbf1=e_2\) or \(e_3\). Neither is possible, even if \(|J|=1\), because adding the all-ones vector to an original endpoint vector gives weight three. This excludes the exceptional type.

We obtain the exact test for \(r>0\): the row types are exclusively zero and one-hot; \(B\) has path off-diagonal graph; after the described adjustment \(w\) is supported on zero-row sites; and \(\kappa\) selects one endpoint. In a row basis, equivalently take \(w\) zero on its \(r\) chosen physical coordinates; then being constant on all one-hot groups means it is zero on all of them. The support on zero-row coordinates is nonempty since \(w\notin U\). These conditions are sufficient: any nonzero intersection of \(L\) with an axis assignment has an endpoint-one path kernel vector, so (3) is one and the intersection cannot meet \(G\) nontrivially. All checks (including finding a path order) are polynomial-time algebra or graph operations. No enumeration over measurement records or axis assignments appears in the algorithm.

## 3. Exact conditional output by a path transfer

For any chosen raw record incorporate its signs into the measured Paulis. The diagonal subgroup imposes \(m-1-r\) independent signed linear equations on computational labels. Choose an affine solution \(x_0\); the allowed support is written uniquely as
\[
                         x=x_0+Ma+bw,\qquad b\in\{0,1\}.
\]
Its Born mass is exactly \(2^{-(m-1-r)}\). This follows from the original equatorial product having constant modulus. Within its normalized restriction the phase is
\(\Lambda(a,b)=\prod_j\lambda_j^{(x_0+Ma+bw)_j}\). Conditioning on \(b\), this is a product of one-coordinate factors in \(a\), because each row of \(M\) is zero or one-hot. In fact after the classification \(b\) is active only on the zero rows.

Choose the remaining \(r\) signed checks with \(X\)-labels \(M e_i\). In the affine coordinates each translates just \(a_i\); its \(Z\)-labels there are \(B e_i\) on \(a\) and \(\kappa_i\) on \(b\). Signs account for the affine translation \(x_0\). For each \(b\) they have a unique common positive-eigenvalue stabilizer \(\eta_b\) on the \(r\) bits. It is \(D_b|+^r\rangle\), where \(D_b\) is the product of \(CZ\)'s on path edges, a local \(S_i^{B_{ii}}\) on each vertex, and a signed \(Z_i\) determined by the requested eigenvalue and the parity \(\kappa_i b\). Conjugating \(X_i\) by these gates gives exactly the signed generator, which fixes the phase convention. Let \(D_b(a)\) be that diagonal phase. For either \(b\) evaluate
\[
                       F_b=2^{-r}\sum_{a} \overline{D_b(a)}\Lambda(a,b)
\]
exactly by a two-state transfer along the path. After multiplying in the unary term at a new bit, the only factor depending on its predecessor is the known \(CZ\) sign \((-1)^{a_i a_{i+1}}\). This uses \(O(m+r)\) univariate field operations once the form is computed. At \(r=0\) use the trivial empty sum convention.

The residual check success probability after the diagonal normalization is exactly \(2^{-r}\), by (1); this is generally still exponentially small. Projection before normalizing gives \(2^{-1/2}\sum_b F_b|\eta_b,b\rangle\). Undoing the controlled \(D_b\) and then decoding the \(|+\rangle\) wires gives the normalized logical one-qubit state
\[
                       2^{(r-1)/2}\bigl(F_0|0\rangle+F_1|1\rangle\bigr).
\]
The affine encoding and the controlled \(D_b\) are known Clifford circuits (the \(b\)-dependence of the signs is performed by \(CZ\)'s). Therefore the actual remaining output is this logical qubit in a known Clifford frame: compose the encoding with the initial specified Clifford and pull each output Pauli back to the logical qubit and the fixed syndrome wires. The Pauli cannot flip the fixed syndrome wires, since it preserves the selected output record. This gives all three physical Bloch coordinates exactly. The normalization powers of two have polynomial bit length, as do the exact cyclotomic or other fixed-field products and sums. There are no small-denominator estimates.

## 4. Clean flags via a Pauli coset

Now let \(a\) be the number of clean \(|0\rangle\) inputs and let \(G\) have dimension \(m+a-1\). Write \(G_0\) for the kernel of its clean-\(X\) map, of rank \(t\). A nonzero clean-only label in \(G_0\) would have expectation of modulus one and make the full record nonuniform; detect it first. Otherwise projecting \(G_0\) onto the resource labels is injective and its image \(G_R\) is isotropic, of dimension \(m+a-1-t\), either \(m\) or \(m-1\). The uniformity test is exactly the test for \(G_R\), because all outside labels flip clean bits and have expectation zero. In dimension \(m\) the full-basis test in the [companion note](FactorTBasisCollision.md) says \(G_R\) must be purely diagonal; in dimension \(m-1\) use the above classification. The cases \(m=0\) and zero-dimensional groups can also be evaluated directly by stabilizer algebra.

For the chosen physical output Pauli, pull back its signed Pauli label \(P\) through the given Clifford. It commutes with the measured group. In the sum over the signed record group for the conditional numerator, all terms \(Pg\) vanish unless their clean-\(X\) label is zero. Solve the corresponding linear syndrome. If no solution exists the expectation is zero. If \(g_0\) is one solution, all contributing terms are the coset \(Pg_0 G_0\). Their clean factors now have only \(I,Z\) and can be evaluated on the known clean state, keeping their signs. Hence, after cancellation of the known full uniform record probability \(2^{-(m+a-1)}\), this sum is exactly the normalized conditional Pauli moment on the resource group \(G_R\) for the signed Pauli induced by \(Pg_0\). That resource Pauli commutes with \(G_R\), and the resource record is indeed uniform. Its moment is the one-qubit transfer result above, or a signed value on the uniquely selected computational string in dimension \(m\).

This proves an exact bounded-width **high-mixing** normalization theorem, not a \(P=BQP\) compiler. General BQP gate-injection trajectories may have completely uniform raw flags while retaining many logical qubits; appending arbitrary work-output projections to leave one qubit does not make those extra flags uniform. No elimination of that obstruction is asserted.

**Relation to Golay arrays.** The standard full-support path pair is known. [Xue–Wang](https://arxiv.org/abs/2207.04374) classify the full \(q\)-ary Golay pairs on \(2\times\cdots\times2\); for independent active coordinates and the two logical output values, the constant sum of squared torus magnitudes is exactly that type of complementarity. Neither that path kernel nor its two-state evaluation is claimed as an advance here. The result above starts instead with an arbitrary commuting Clifford measurement group in the physical coordinates, where the diagonal syndrome can leave *sparse affine support*. It proves the needed repetition-row and endpoint structure, excludes the exceptional full-basis rank-four type for a uniform partial record, and restores the signs and actual conditional normalization including clean ancillary flags.

Run \(\texttt{python3 verify_factor_uniform_one_qubit.py}\) normally. It enumerates all \((m-1)\)-dimensional isotropic label spaces for \(m\le4\) in the fixed coordinate model, tests the missing rank-four case independently at larger \(m\), replays complete projected vectors versus the predicted transfer amplitudes at non-diagonal ranks up to seven, and verifies forty clean-coset readouts covering all three cases of §4. The circuit-class theorem and clean coset reduction are justified by the algebra above, not by the finite census.
