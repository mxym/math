# Signed projector branch aggregation across phase atoms

After [phase atom discovery](FactorPhaseCheckDecomposition.md), a Pauli check group may still couple every atom. A full tensor-product split of the projector is unnecessary. The relevant cut width is exactly the ordinary **binary label-code connectivity** of the checks, even with all their phases. A tree contraction can exploit it while evaluating a large leaf's *internal* projector by the [variation-rank state algorithm](FactorVariationRankProjectedState.md), instead of scanning all leaf Pauli labels.

## Statement

Let \(\chi=\bigotimes_{\alpha\in I}\chi_\alpha\) be a supplied product of commuting third-level phase states on disjoint blocks. The blocks may be the recovered phase atoms, or any supplied exact factorization. Let \(H\) be a commuting signed Pauli group of rank \(d\), with \(-I\notin H\), and label space \(\mathcal L\) in the binary Pauli coordinates of the blocks. Define
\[
 \mathcal L_A=\{v\in\mathcal L:\operatorname{supp}(v)\subseteq A\},\qquad
 \lambda(A)=\dim\mathcal L-\dim\mathcal L_A-\dim\mathcal L_{I\setminus A}.
\]
Here \(A\subseteq I\) is a subset of whole blocks. Let \(w\) be the width of a supplied branch tree on \(I\) under \(\lambda\). Let \(d_\alpha=\dim\mathcal L_{\{\alpha\}}\) and \(k_\alpha\) be the variation rank for the projector of the **subgroup supported on block \(\alpha\)**, in its own commuting layer and input. There is an exact deterministic computation of the specified syndrome probability and any normalized conditional Pauli readout in time
\[
 \operatorname{poly}(N)\,2^{O(w)}
       \left(1+\sum_\alpha
                   \min\{2^{d_\alpha},\,2^{O(k_\alpha^2)}\}\right).
\]
The bound does not charge the global mixed rank or the dimension of a leaf's full Pauli alphabet. No uniform-branch-probability promise is needed. The factor phases are not dropped even if the projections of the globally commuting checks anticommute within a block.

The width is also the exact base-two log Schmidt rank of the normalized signed label tensor across each cut, with flat nonzero singular values. This is a statement about this tensor representation, not a lower bound for all algorithms or a universal small-width compilation of BQP.

## 1. The sign does not add cut rank

For \(v=(x_v,z_v)\) write \(R(v)=X^{x_v}Z^{z_v}\), without adjoining the conventional Hermitian \(Y\) phases. Use the unique **signed** group element
\[
 H(v)=i^{\kappa(v)} R(v),\qquad v\in\mathcal L .
\]
Its phase and the group membership are computed by signed tableau elimination. We have \(H(v)H(u)=H(v+u)\), while \(R(v)R(u)=(-1)^{z_v\cdot x_u}R(v+u)\). In particular local restrictions of \(H(v)\) cannot be treated as independent unsigned or Hermitian checks.

Fix a cut \(A,B\) and representatives \(c\) of the quotient \(\mathcal L/(\mathcal L_A+\mathcal L_B)\). For \(v\in\mathcal L_A,u\in\mathcal L_B\) the raw Pauli phase law gives
\[
 \kappa(c+v+u)=\kappa(c)+\kappa(v)+\kappa(u)
                     +2z_c\cdot(x_v+x_u)\pmod4 .
\]
There is no term \(z_v\cdot x_u\) because the supports are disjoint. Thus the coefficients \(i^{\kappa(\cdot)}\) on each rectangle \((c_A+\mathcal L_A)\times(c_B+\mathcal L_B)\) factor as a left phase times a right phase. Distinct cosets have disjoint row projections and disjoint column projections: equality of either projection would force their difference into the corresponding opposite-support subspace, modulo the same-side adjustment. Hence the matricization is an orthogonal sum of \(2^{\lambda(A)}\) rank-one blocks. All have the same magnitude and dimensions \(|\mathcal L_A|,|\mathcal L_B|\); after global normalization each singular value is \(2^{-\lambda(A)/2}\). The cut quotient is the familiar code state space, but this additionally verifies why the **signed** stabilizer tensor has no extra phase rank.

The cut width is computable by binary rank and is an integer connectivity function. Indeed \(\lambda(A)=\dim\operatorname{pr}_A\mathcal L+\dim\operatorname{pr}_B\mathcal L-\dim\mathcal L\), a symmetric submodular function built from grouped column ranks. If a tree is not supplied, the \(2^{O(w)}\)-time connectivity-function approximation from Section 5 of [Korhonen–Oum, arXiv:2601.04756v2](https://arxiv.org/abs/2601.04756v2) finds one of width \(O(w)\) given a valid width bound (or certifies the bound is too small). Its rank oracle here is polynomial bit time. Hence a tree can also be found uniformly within the overall exponential dependence, using an increasing search if necessary.

## 2. Exact quotient messages and signed transition factors

To compute the denominator take \(O=I\). For a numerator, first test whether \(O\) anticommutes with any check; if so the selected normalized expectation is zero. Otherwise write it as a product \(O_A\) on each set of blocks, with its overall sign assigned once, so the coefficient sum with a single projector gives the numerator. If a cut \(A\) is a node of the rooted tree, store, for each representative \(c\) of its cut quotient, the exact message
\[
 M_A(c)=\Big\langle\chi_A\Big|
       O_A R_A(c)\!\sum_{v\in\mathcal L_A} H(v)
        \Big|\chi_A\Big\rangle .
\]
Here \(R_A(c)\) is the raw restriction of \(R(c)\) to \(A\), and each \(H(v)\) in the sum already has full support in \(A\). There are \(2^{\lambda(A)}\) messages.

They also determine the same expression for any index \(c'\in\mathcal L\). Use elimination to write \(c'=c+v+u\) with \(v\in\mathcal L_A,u\in\mathcal L_B\). Then the message at \(c'\) is
\[
 i^{-\kappa(v)-2z_{c_A}\cdot x_v} M_A(c).
 \tag{1}
\]
Indeed multiplying a signed group element \(H(v)\) into the sum of its subgroup permutes the summands, and the remaining scalar is exactly the conversion from \(R_A(c)H(v)\) to \(R_A(c+v)\). This tracks the phase even when local labels are not Hermitian. The decomposition and its scalar require only binary elimination and known Pauli phases.

At a binary internal node \(A=A_1\sqcup A_2\), use representatives \(u\) of \(\mathcal L_A/(\mathcal L_{A_1}+\mathcal L_{A_2})\). The product law and disjoint-support factorization give
\[
 M_A(c)=\sum_u i^{\kappa(u)+2z_{c_A}\cdot x_u}
                          M_{A_1}(c+u)M_{A_2}(c+u),
 \tag{2}
\]
where the two values at \(c+u\) are obtained by (1) on their own cuts. This adds only \(2^{O(w)}\) work per table: the quotient of bridge labels at this node injects into either child cut quotient. For example the kernel of restriction modulo \(\mathcal L_{A_1}+\mathcal L_{I\setminus A_1}\) on \(\mathcal L_A\) is exactly \(\mathcal L_{A_1}+\mathcal L_{A_2}\), since the part outside \(A_1\) must still be supported in \(A\). Thus at most \(2^{\min(\lambda(A_1),\lambda(A_2))}\) bridge labels occur.

At the root the quotient is trivial, so \(2^{-d}M_I(0)\) is exactly the corresponding unnormalized coefficient. Run it once for the probability and once for the Pauli numerator, divide only if probability is nonzero. All intermediate messages are exact finite Pauli sums in a fixed dyadic cyclotomic field. Numerators grow by at most a polynomial number of bits in the original dimensions and operator counts; there is no need for exponential-precision sampling of a rare event.

## 3. Leaf aggregation without traversing its alphabet

At a leaf \(\alpha\), the signed subgroup on \(\mathcal L_{\{\alpha\}}\) can be large even when the boundary quotient is small. For each boundary \(c\) the requested multiplier \(Q=O_\alpha R_\alpha(c)\) commutes with that subgroup: any global commutator with a locally supported group element is exactly the local commutator, and \(c\) is a global check label. \(Q\) is a scalar times a Pauli, with trackable scalar. Thus the leaf message is
\[
 2^{d_\alpha}\langle\chi_\alpha| Q\,\Pi_{H_\alpha}|\chi_\alpha\rangle.
\]
One may directly enumerate the \(2^{d_\alpha}\) subgroup terms (each one an exact Clifford overlap for the commuting layer). Alternatively compute the exact stabilizer expansion of the pulled-back local projected state by the variation-rank theorem. This once-per-leaf expansion yields the unnormalized expectation above for all boundary observables by exact cross overlaps, without enumerating either the subgroup elements or the leaf Pauli alphabet. If a local projector has zero norm, the global projector also gives zero since it contains that subgroup's checks. There are at most \(2^w\) boundary queries per leaf; this is the stated local complexity. This leaf evaluation is essential when an intrinsic phase atom spans many coordinates.

## 4. A fully coupled family with width one

Take \(m\ge2\) disjoint three-variable states with phase \((-1)^{abc}\). Let \(P_j\) denote the \(a\)-translation in block \(j\) and use only the checks \(P_jP_{j+1}\) for \(1\le j<m\), all at positive sign. Their binary labels are the even-parity code on \(m\) block symbols. For every nontrivial block cut \(\lambda(A)=1\), since the locally supported codes are even parity inside their respective sides. Yet there is no nontrivial cut with an independent tensor projector split, and the global check rank is \(m-1\). The variation maximum is twice the largest even subset size, of order \(m\). The phase blocks have no Pauli radical; there is no pure diagonal check, and every nonidentity group check has Hessian rank at least four, so the earlier single rank-two rare rule cannot start.

The syndrome enforces that the elementary \(P_j\) signs are all equal. A single block has \(P_j=+1\) probability \(3/4\) and \(-1\) probability \(1/4\). Thus the global probability and \(O=P_1\) conditional expectation are respectively
\[
 (3/4)^m+(1/4)^m,\qquad \frac{3^m-1}{3^m+1}.
\]
The latter has a true constant decision gap even though the projector joins the entire block collection and the specified syndrome is exponentially rare. The tree algorithm handles it with width one and trivial internal leaf checks. This is an explicit separation of parameters, not a hard circuit.

The cut state spaces are classical coding theory (e.g. Forney and Gluesing-Luerssen, [arXiv:1306.6264](https://arxiv.org/abs/1306.6264)). The earlier [winding tree aggregation](FactorWindingBranchAggregation.md) concerned a different signed affine tensor over individual path sites. Here the additions are no extra phase rank for signed **Pauli projector** cut states, the explicit phase-aware recurrence, and local projected-state leaf evaluation on recovered large phase blocks. There is no claim that arbitrary BQP can be compiled to small values of both widths.

Replay: run python3 verify_factor_signed_check_tree.py normally with the earlier exact phase helpers. It checks the signed rectangle cuts, both direct and recursive sums, globally commuting but locally anticommuting checks, and several fully linked width-one chains.
