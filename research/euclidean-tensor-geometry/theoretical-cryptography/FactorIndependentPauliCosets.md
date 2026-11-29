# Left-Clifford cosets of independent ordered Pauli rotations

An exact unitary-level rigidity result for the [commuting dilation](FactorOrderedPauliCommutingDilation.md) and its [terminal correction](FactorPrefixCliffordCorrections.md). If all rotation axes in a supplied Clifford+T normal form are independent binary Paulis, allowing merely a *final* Clifford between two sign variants gives no more correctable sign profiles than the full-prefix rule. A Choi-state invariant also yields a uniform polynomial-time coset test for two different independent lists. The strict chronological rank and its corrected output versions are invariant even across different T-count-optimal decompositions of such a unitary.

## Conventions and statements

Let \(U=R_1\cdots R_m\) be in **written algebraic order**, \(R_j=\exp(i\theta_jP_j)\), \(\theta_j\) an odd multiple of \(\pi/8\), and \(p_j\) the nonzero Hermitian Pauli label of \(P_j\) in \(\mathbb F_2^{2n}\). Assume \(p_1,\ldots,p_m\) are independent. A flip profile \(b\) changes \(\theta_j\) to \((-1)^{b_j}\theta_j\). Let \(G_{ji}=[p_j,p_i]_{\mathrm{sp}}\) for \(i<j\), and zero elsewhere. Call a position **left-commuting** when row \(j\) of \(G\) is zero: its rotation commutes with every factor written to its left, i.e. with every later-applied factor.

* \(U_b U^\dagger\) is a Clifford up to a scalar phase if and only if \(b\) is supported on the left-commuting positions. A wordwise guarantee at intermediate prefixes is not assumed. For a fixed Pauli output \(O\), the relative Clifford also fixes the *label* of \(O\) if and only if every flipped axis commutes with \(O\); then it fixes its sign too.
* The left-Clifford equivalence of two independent rotation lists (whether or not they use the same axes or order) can be tested in deterministic polynomial bit time in those descriptions, and the correcting Clifford constructed. No exponentially large channel representation is required. The left-equivalence invariant is a multiset of paired right-Choi labels, followed by a finite sign check.
* These lists are T-count optimal by their Choi stabilizer nullity. Every other decomposition using the same minimal number of T gates also has independent axes after moving all Clifford gates left. For a fixed input stabilizer and output Pauli updated by the accompanying left Clifford, the previous ranks \(r=\operatorname{rank}G\), \(d=r-\dim(R\cap T)\), and \(d'\) from full-prefix correction are invariant across these minimal decompositions. Thus minimizing these costs need not coincide with minimizing T count.

Equivalence means of the entire \(n\)-qubit unitary, up to global phase, not agreement only on one input, an isometry with clean ancillas, or a specific expectation. This does not yield a general compiler for BQP.

## 1. Clifford coordinates on the Choi state

For a data operator \(M\) let \(|M\rangle\rangle=(M\otimes I)|\Phi_n\rangle\) be its normalized Choi vector when \(M\) is unitary, with \(|\Phi_n\rangle=2^{-n/2}\sum_x |x,x\rangle\). Extend \(p_1,\ldots,p_m\) to a binary basis \(p_1,\ldots,p_{2n}\) of the data Pauli space and choose Hermitian representatives. There is a Clifford \(E\) from \(2n\) coefficient qubits to the \(2n\)-qubit Choi register that sends a basis vector \(a\) to
\[
 |P_1^{a_1}\cdots P_{2n}^{a_{2n}}\rangle\rangle.
\]
To see this, binary elimination computes the invertible basis change from \(a\) to normal-order \(X,Z\) masks. The scalar Pauli phase is a product of single-coordinate powers of \(i\) and signs \((-1)^{\ell_{ij}a_i a_j}\), all Clifford diagonal phases. The map from normal-order masks \(x,z\) to \(|X^xZ^z\rangle\rangle\) is Hadamards on the second register followed by CNOTs from it to the first. Expanding the rotations gives
\[
 |U\rangle\rangle = E\!\left[\bigotimes_{j\le m}
   \big(\cos\theta_j |0\rangle + i\sin\theta_j |1\rangle\big)
                  \otimes |0^{2n-m}\rangle\right],
\]
and \(b\) acts by coefficient Pauli \(Z^b\) on the first \(m\) qubits.

Let \(L=\operatorname{span}(p_j:j\le m)\) and let \(\ell_j\) be the dual basis of \(L^*\). The Choi stabilizer label space is
\[
 S=\{(c,c):c\in L^{\perp_{\mathrm{sp}}}\},
\]
of dimension \(2n-m\): the zero coefficient qubits supply exactly this many stabilizers, and their physical images can be represented by \(P_c\otimes P_c^T\), which perform conjugation in the word basis. This right projection is injective on \(S\). Write \(Z_j^{\mathrm{log}},Y_j^{\mathrm{log}}\) for the physical images by \(E\) of the corresponding coefficient operators. Modulo multiplication by \(S\), the labels with largest nonstabilizer Pauli expectation magnitude are exactly the \(2m\) labels \(Y_j^{\mathrm{log}},Z_j^{\mathrm{log}}\): each has magnitude \(1/\sqrt2\), since the coefficient Bloch components in those two directions have that magnitude; products on two or more magic factors have magnitude at most \(1/2\). Their anticommutation graph modulo \(S\) is \(m\) disjoint edges. Thus a Clifford carrying one of these Choi states to another must match whole pairs.

Track the right-hand data label of each logical generator modulo \(L^{\perp_{\mathrm{sp}}}\), identified with its commutator functional in \(L^*\). The right label of \(Z_j^{\mathrm{log}}\) is \(\ell_j\): choose the symplectic-dual data label \(c_j\), so \(P_{c_j}\otimes P_{c_j}^T\) changes the word by sign \((-1)^{a_j}\). Left multiplication by \(P_j\) toggles \(a_j\) and gives sign \((-1)^{G_{j,*}a}\), namely \(X_j Z^{G_{j,*}}\) on coefficient bits. Hence the right label of \(X_j^{\mathrm{log}}\) is the functional
\[
 d_j=\sum_{i<j}[p_j,p_i]_{\mathrm{sp}}\ell_i ,
\]
and the right label of \(Y_j^{\mathrm{log}}\) is \(\ell_j+d_j\). A left-only Clifford fixes every actual right label, and therefore preserves the multiset of unordered pairs
\[
 \mathcal I(U)=\{\{\ell_j,\ell_j+d_j\}:1\le j\le m\}\subset (L^*)^2
\]
(where a repeated direction within a pair is recorded as such). In the list's own dual coordinates each of the two members has largest nonzero index \(j\); no members from different pairs coincide.

## 2. Exact sign-only correction

For \(U_b\) the unsigned pairs are the same with the same logical identifications. The disjoint right-label signatures show that a left Clifford carrying \(|U\rangle\rangle\) to \(|U_b\rangle\rangle\) cannot permute different pairs. It can swap the two directions within a pair only when \(d_j=0\).

For such a position, toggling its sign is accomplished by left multiplication by a quarter-turn Clifford on \(P_j\), since it commutes past all earlier written factors. In the coefficient basis this is the corresponding quarter turn about \(X_j\), interchanging the two supported directions, while leaving other pairs alone. Compose these available left corrections on the target to undo any logical pair swaps of the putative left Clifford. It now carries \(U\) to another sign variant while matching both members of every pair without swap.

In that situation all \(Z_j^{\mathrm{log}}\) labels are fixed exactly: any discrepancy could only be an element of \(S\), but the right label is fixed and the right projection on \(S\) is injective. Likewise every \(S\) label is fixed. The left projections of those labels span the full data Pauli space, since the \(Z_j^{\mathrm{log}}\) project to the dual labels \(c_j\) complementing \(L^{\perp_{\mathrm{sp}}}\). The left Clifford therefore has identity symplectic matrix, hence is a Pauli up to phase. The \(S\) eigenvalues and the \(Z_j^{\mathrm{log}}\) expectation values are unchanged in all sign variants, and nonzero. These force this Pauli to commute with the entire spanning left label space. It is scalar, and the flipped \(Y_j^{\mathrm{log}}\) signs show the resulting variant is \(b=0\). Undoing the chosen target corrections proves the support condition. The case \(m=0\) is immediate.

For those left-commuting positions the axes mutually commute, and the relative Clifford is exactly a product of their quarter turns up to phase. Its action on a label \(o\) differs from \(o\) by \(\sum_{j:\,b_j=1}[p_j,o]_{\mathrm{sp}}p_j\). Independence makes each summand vanish if the label is fixed; then every quarter turn commutes with \(O\) exactly. This matches the full-prefix model for independent axes, since sign flips on these positions propagate without a non-Clifford intermediate.

## 3. Comparing different lists without a channel matrix

First reduce any odd multiple to \(\pm\pi/8\) by extracting a Pauli phase rotation of angle an integer multiple of \(\pi/2\) to the left; it changes at most signs of axes. Absorb the remaining minus signs into the signed \(P_j\). All manipulations are exact modulo overall phase.

A left equivalence must identify both \(L\) (by the right stabilizer projection) and the right signature pairs \(\mathcal I(U)\). These are computed by binary linear algebra. If the two lists pass this comparison, match their pairs uniquely by those signatures. For each matched pair, the target's chosen first functional \(\ell'_j\) may differ from the source choice by \(d_j\). That change can be performed by extracting one explicit Clifford from the source. Indeed for the signed axis \(P_j\) let \(D_j=e^{i\pi P_j/4}\); using \(R_j=D_jR_j^{-1}\) gives
\[
 U = D_j\,
 \left(\prod_{i<j}D_j^\dagger R_i D_j\right)
 R_j^{-1}\prod_{i>j}R_i .
\]
The new list changes \(p_i\) for \(i<j\) by adding \([p_j,p_i]_{\mathrm{sp}}p_j\), and none of its other labels change. On the dual basis, this replaces exactly \(\ell_j\) by \(\ell_j+d_j\). All abstract pairs and \(d_i\)'s remain the same by left equivalence and the unchanged pair orientations on the other positions. Thus one pass of such extractions puts all oriented dual functionals into target correspondence, and the resulting axis labels agree as a paired list, since a dual basis determines its basis uniquely. Keep the extracted Clifford product.

For any anticommuting pair of the resulting axes, the equality of the functions \(d_j\) determines its relative order: \(d_j(p_i)=[p_j,p_i]_{\mathrm{sp}}\) when \(i\) is left of \(j\), and zero otherwise. Thus the matched permutations of source and target can differ only by swaps of commuting rotations (e.g. sort them by neighboring swaps of inverted pairs). Such swaps preserve the operator. The remaining differences are signs on identical axes in identical order. The criterion of Section 2 decides whether that final difference is a left Clifford and also constructs it. This is polynomial bit time: all labels are binary, all operations on individual signed Paulis are exact, and there are at most \(m\) quarter-turn extractions plus polynomially many swaps and label operations. Any initial explicitly given left Cliffords can be carried along. No choice among exponential candidate pair orientations is required, including when a pair has identical two signatures.

## 4. Invariance over T-count-optimal decompositions

Each Pauli \(\pi/8\) rotation can remove at most one independent Choi stabilizer: the subgroup commuting with its left Pauli axis persists and has codimension at most one in the old stabilizer subgroup. Clifford gates preserve stabilizer dimension. Starting from \(2n\) Bell stabilizers and ending with \(2n-m\) proves that \(m\) T gates are necessary, so the independent list is optimal. In *any* other \(m\)-gate representation, push all Clifford gates left. At each rotation the stabilizer dimension must decrease by exactly one. Therefore the new group is precisely the old commuting subgroup, and induction from the Bell stabilizers shows it is the diagonal copy of the symplectic orthogonal of the span of all axes so far. A dependent next axis would commute with all surviving stabilizers and could not decrease the dimension. Hence every T-minimal representation of this unitary is independent in this normal form.

View row\((G)\) intrinsically as the span of the abstract \(d_j\)'s in \(L^*\), and \(T\) as the space of restrictions to \(L\) of commutators with input stabilizer labels. Both are preserved by the left-equivalence classification, giving invariance of \(r\) and \(d\). To track \(d'\), Section 2 says the available final-Clifford corrections, before intersecting with canonical outcomes and adding \(T\), are spanned by the \(\ell_j\) of the left-commuting axes that commute with \(O\). The condition \(d_j=0\) is intrinsic. For such a pair, the sum of its two physical \(Y,Z\) labels is the physical left-only \(p_j\), because \(X_j^{\mathrm{log}}\) is left multiplication by \(P_j\). Any left equivalence sends their sum to the matching target sum modulo \(S\); both have right label zero, so the equality is exact. Thus it transports these \(p_j\)'s and their commutation with the transported observable \(O'=COC^\dagger\). The extra correction space and \(d'\) are invariant as well. The same conclusion is valid if some sign conflict independently certifies a zero output, although in that event no character evaluation is necessary.

For a family with large invariant ranks, use even \(m\ge4\), \(n=m+1\), and alternating tagged axes \(X_1Z_{j+1}, Z_1Z_{j+1}\) for odd/even written \(j\). The distinct tags make them independent, and \(r=m-1\). In input \(|0^n\rangle\), \(T\) is the one-dimensional profile of all odd slots; it lies in row\((G)\), whose only linear coordinate restriction is zero in the last slot. Only the first row is left-commuting. Thus \(d=m-2\) and \(d'\ge m-3\). A Pauli readout on the first qubit with magnitude at least \(1/\sqrt3\) exists because the fixed-input circuit restricts to a pure single-qubit circuit. The family remains easy on that input by directly dropping the spectator tags. It separates semantic simplification of a fixed readout from any attempt to improve these ranks by holding the full unitary and T count fixed.

For related prior work, see Gosset–Kliuchnikov–Mosca–Russo, [arXiv:1308.4134](https://arxiv.org/abs/1308.4134) on Clifford coset tests via channel representations, and Jiang–Wang, [arXiv:2103.09999](https://arxiv.org/abs/2103.09999) on unitary stabilizer nullity. Here the additional ingredients are the paired right labels visible at the largest nonstabilizer Choi expectation, a polynomial coset test for independent axes, and invariance of the commuting-dilation readout parameters. The distinct-axis hypothesis cannot simply be dropped: for \(U=R_XR_ZR_Z^{-1}R_X\), flipping both \(X\) factors gives a final Clifford relative output even though the fourth written slot is not left-commuting.

Finite replay: run python3 verify_factor_independent_pauli_cosets.py (normal mode, with the original dilation checker). It compares the classification to exact Pauli conjugation for hundreds of flip profiles and independent-list pairs, using \(\mathbb Z[\sqrt2]\) rather than approximate phases.
