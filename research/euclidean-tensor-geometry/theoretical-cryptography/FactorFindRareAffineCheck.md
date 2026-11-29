# Finding rare affine Pauli checks by low-row-rank search

An exact, nonenumerative search step for the [single-shift phase rule](FactorSingleShiftPhaseClosure.md). A useful check need not occur among the listed generators of a large commuting group. In the sign-compatible rank-two case, a bounded-rank family of individual Hessian rows suffices to find a useful member in deterministic polynomial time, without enumerating the \(2^d\) group elements. This is a positive circuit-optimization step, not a promise that a general circuit has such a check.

## Setting and guarantee

Let \(\chi=V|0\rangle\), with \(V\) a commuting phase layer in the \(X\)-axis convention and angles \(t_i\pi/8\). Any flat affine phase-state input is first written on its intrinsic full-support coordinates as usual. A signed commuting rank-\(d\) Pauli group \(H\) specifies check signs, with \(h(b)\) its product for \(b\in\mathbb F_2^d\). Work only on shifts preserving the current support; checks exciting clean off-support factors may instead be handled by [the core reduction](FactorProjectedPhaseCore.md).

Write \(P_b=V^\dagger h(b)V\). In the phase basis it has one translation mask \(z_b\) and a phase \(\zeta_8^{F(b,y)}\) with \(F\) as in [the readout-pencil note](FactorBoundedRankReadoutPencil.md) for \(O=I\). Say \(b\) is **sign-compatible** if this phase is always \(+1\) or \(-1\). For these \(b\), let \(q_b(y)=F(b,y)/4\bmod2\); it is a Boolean quadratic, and its alternating polar is the same linear matrix pencil \(K(b)\). Call a check *rare affine* here when this polar has rank two and the positive part \(q_b=0\) has size one quarter of the full support (hence is affine).

The sign-compatible indices form a polynomially computable linear subspace \(E\). For a chosen subset \(J\) of coordinate rows, let \(t_i\) be the rank on \(E\) of the linear map \(b\mapsto(K(b))_{i,*}\). In time
\[
 \operatorname{poly}(N)\sum_{i\in J}2^{t_i}
\]
one can find a signed rare affine check with a nonzero row in \(J\), or certify that no such check exists for those rows. Taking all rows is complete for the stated check type. There is no bound on the overall dimension \(d\), or on the maximum **matrix** rank of \(K\), in terms of these row-profile ranks. The actual choice of a signed positive projector is respected; a witness is not obtained by arbitrarily changing a check sign.

For a found check the exact success probability is \(1/4\), and the projected state remains one flat affine third-level phase state on a smaller support. The result does not cover the other phase classes of the previous note or give an efficient unrestricted search for every possible rank-two member.

## 1. Compute the sign-compatible subgroup

For any \(b\), the mask \(z_b\) is linear in \(b\), and each active rotation bit is \(\ell_i(b)=a_i\cdot z_b\). Formula
\[
 K(b)=\sum_i(t_i\bmod2)\ell_i(b)a_i a_i^T
\]
is linear. For a fixed \(b\), the phase difference \(F(b,y)-F(b,0)\) is divisible by four for every \(y\) if and only if the diagonal of \(K(b)\) vanishes. Indeed modulo four the only nonconstant contribution is \(-2\sum_i t_i\ell_i(b)(a_i\cdot y)\), whose binary linear vector is that diagonal. When the diagonal vanishes, \(F(b,0)\) is even: its only possible odd part is \(\sum_i(t_i\bmod2)\ell_i(b)=z_b\cdot\operatorname{diag}K(b)\). Let \(E_0\) be the kernel of the diagonal test. On \(E_0\) every matrix \(P_b\) is a signed real permutation times a common factor in \(\{1,i\}\) up to sign.

Since \(P_{b+b'}=P_bP_{b'}\), this common phase modulo real signs is a linear character on \(E_0\). Equivalently \(F(b,0)/2\bmod2\) is linear on \(E_0\). Evaluate it only on a linear basis to compute its kernel \(E\). This gives the complete subgroup rather than testing its \(2^{\dim E_0}\) individual elements. The exact phase evaluations retain the Pauli coefficient from the given signs.

For \(b\in E\), write
\[
 P_b|y\rangle=(-1)^{q_b(y)}|y+z_b\rangle.
\]
The involution property gives \(q_b(y+z_b)=q_b(y)\), so in particular \(K(b)z_b=0\). Applying \((I+P_b)/2\) to the flat vector \(|0\rangle\) in this phase basis keeps precisely the positions \(q_b(y)=0\), with no relative phase or amplitude change there. Conjugating forward by \(V\) says the original projection keeps the same subset of the commuting phase state. This proves the probability and phase restriction once a rare affine check is found.

## 2. Affine families of all rank-two members with one fixed row

Take a row \(i\in J\) and enumerate just the at most \(2^{t_i}-1\) nonzero values \(U\) in its linear image. Choose \(j\) with \(U_j=1\). For the candidates with that row fixed, let \(V_b=(K(b))_{j,*}\), a linear form in the candidate labels; identify these row labels with column masks in the outer products below. The alternating matrix \(K(b)\) has rank two if and only if
\[
 K(b)=U\wedge V_b := U V_b^T+V_b U^T .
\]
Indeed the pivot \(K_{ij}=1\) makes these rows independent, and for rank two the remaining rows are forced by their two pivot entries; conversely the displayed matrix has rank at most two with the same nonzero alternating pivot. With \(U\) fixed this is a **linear** matrix condition on \(b\). Together with the fixed row and \(b\in E\), its solutions give an explicit affine chart \(A\), or it is empty.

For each \(b\in A\), the forms \(U,V_b\) are independent and \(K(b)z_b=0\), so both forms vanish on \(z_b\). It follows also that \(U(z_u)=0\) for every difference direction \(u\) of \(A\). The remaining linear part of \(q_b\) is
\[
 L_b(y)=q_b(y)+q_b(0)+U(y)V_b(y),
\]
which is linear in \(y\) by equality of the polars. It may not be linear in \(b\), but its class modulo the one-dimensional space \(\langle U\rangle\) is **affine linear on \(A\)**. To prove this, use the group identity at individual basis labels:
\[
 q_{u+v}(y)=q_u(y+z_v)+q_v(y).
\]
Take linear terms in \(y\) after subtracting the canonical homogeneous quadratic with polar \(K\) and the constant. Their quadratic polarization in parameter directions \(u,v\) is exactly the functional \(K(u)z_v\). The canonical term \(U(y)V_b(y)\) is itself linear in \(b\) on \(A\), so it does not change this parameter polarization. For chart differences \(u,v\) we have \(K(u)=U\wedge V_u\) and \(U(z_v)=0\), hence \(K(u)z_v\in\langle U\rangle\). This proves the claimed affineness modulo \(U\). Its coefficients are recovered by evaluating \(L_b\) only at the chart base and basis directions, on the coordinate basis of \(y\).

## 3. Detect the rare sign without solving a large nonlinear system

For a rank-two quadratic to have the affine quarter-size positive part, the linear part \(L_b\) must lie in \(\langle U,V_b\rangle\); this is exactly vanishing linear variation on its polar radical. Test each of the two options \(\beta=0,1\) separately by imposing
\[
 L_b=\beta V_b\pmod{\langle U\rangle}.
\]
By the preceding section this is affine linear in the chart variables, giving another explicit affine solution chart. There, write \(L_b=\alpha(b)U+\beta V_b\). Read \(\alpha\) by evaluating \(L_b+\beta V_b\) at any fixed \(y_1\) with \(U(y_1)=1\). Completing squares,
\[
 q_b(y)=(U(y)+\beta)(V_b(y)+\alpha(b))
                + q_b(0)+\alpha(b)\beta .
\]
Thus the desired rare sign is the single Boolean condition \(q_b(0)+\alpha(b)\beta=1\).

For each fixed \(y\), \(q_b(y)\) on the sign-compatible space is an ordinary Boolean polynomial of degree at most three in the binary parameter coordinates. Indeed \(F(b,y)\) is a \(\mathbb Z_8\) lifted parity polynomial of degree at most three plus the usual quadratic Pauli terms. On \(E\) its values are all divisible by four, so every coefficient in its multilinear difference expansion is also a multiple of four; dividing gives degree at most three over \(\mathbb F_2\). Affine restriction does not increase this Boolean degree. The same degree bound applies to \(q_b(0)+\alpha(b)\beta\) on the final chart because \(\beta\) is fixed and \(\alpha\) is from evaluations at a fixed \(y_1\). A nonzero Boolean degree-three polynomial takes value one on some assignment of at most three nonzero coordinates relative to the chosen affine base: otherwise its coefficients, via Möbius inversion at those inputs, are all zero. Evaluate just these polynomially many inputs to find a witness or certify none. No simultaneous quadratic-equation solver or scan over the whole chart is needed.

A found condition keeps the two affine equations \(U(y)+\beta=1\), \(V_b(y)+\alpha(b)=1\). They are independent, so the positive part has size exactly a quarter. The residual state can again be written by restricting its parity polynomial to this affine support and by the previous geometric normalization for remaining commuting checks. This establishes exact scale, candidate discovery and reduction costs separately.

## Strict hidden-basis example and limitations

Use \(m\ge3\) disjoint copies of the full-support phase \((-1)^{abc+(1+b)de}\) from the single-shift example. In each copy the negative \(a\)-translation is a rare affine check of rank two; the initial phase tensor has zero radical and the generated group has no nonidentity purely diagonal check. Present the same rank-\(m\) group in a basis whose rows, in these elementary check coordinates, are
\[
 e_1+e_2,\quad e_1+e_3,\quad e_1+e_2+e_3,\quad
 e_1+e_j\ (4\le j\le m).
\]
Every listed generator has Hessian rank at least four, while the full maximum rank is \(2m\). Nevertheless each coordinate-row profile has rank at most one because it sees only its own original block. The search finds the hidden rank-two checks without enumerating their products. They can be applied one block at a time, leaving a stabilizer state after all the checks, with exact success \(4^{-m}\) and any compatible deterministic output gap. This is a tractable family demonstrating the algorithmic distinction, not a hardness input.

The theorem does not bound row-profile ranks for an arbitrary BQP compilation, ensure that a current check group has any useful member, or show that a greedy elimination sequence always succeeds. It concerns the precisely identified sign-compatible rank-two affine case. Its use of binary polar forms and quadratic phase calculus is in the setting of [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125) and [the weighted diagonal hierarchy](https://arxiv.org/abs/1608.06596), but the affine chart and degree-three witness search are explicit here.

Replay: run python3 verify_factor_find_rare_affine_check.py normally with the earlier pencil and phase helpers. It compares the subgroup characterization, all rank-two charts and the small-support witness tests against complete finite check-group enumeration, and tests hidden-basis block families.
