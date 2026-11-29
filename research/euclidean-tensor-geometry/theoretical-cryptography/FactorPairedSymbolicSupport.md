# Symbolic paired stabilizers for deterministic fault-character retrieval

An unknown polynomial-size scalar Fourier support is not the same as a supplied character list. This note gives a directly checkable deterministic retrieval certificate based on a **paired** simulation. It is not a compiler from general BQP into circuits satisfying the certificate.

Use an explicit circuit over \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\), a specified basis-state input, and one terminal \(Z\) expectation. There are \(h\) independently exposed Hadamard \(Z\)-fault bits \(w\). Write \(g(w)=\sum_d a_d(-1)^{w\cdot d}\). Fault masks are auxiliary to the proof; in particular \(g(0)\) is the original noiseless scalar.

**Result.** The fixed symbolic test below, for a specified set \(J\) of formal shift coordinates, either fails or returns an explicit affine set \(P_J\) of exactly the projected nonzero characters on \(J\), with their exact equal squared masses. With \(u=h-|J|\) and \(r=\dim P_J\) when nonempty, the noiseless readout or one under independent rational physical faults is then exactly evaluated in \(2^{r+u}\operatorname{poly}(N)\) bit time. A passing \(J\) with \(u\le k\), if one exists for the stated test, can be discovered in \(6^k\operatorname{poly}(N)\) time without a supplied witness. In particular, polynomial-size **scalar** support and a passing test after pinning \(O(\log N)\) shift coordinates suffice for deterministic P. The physical faults themselves are not pinned in the paired identity.

## 1. Shared uniform faults and a classical difference register

Let \(t\) be a binary shift and \(C(t)=\mathbb E_w g(w)g(w+t)\) with uniform \(w\). Simulate two copies receiving \(w\) and \(w+t\) at the same physical gates. Change paired basis coordinates from \((x,y)\) to \(a=x,d=x+y\). Initially \(d=0\) and \(a\) is the specified basis state. Keep \(d\) as a classical register and the conditional base state on \(a\) as a stabilizer state along each sampled trajectory.

Affine \(X\)/CNOT gates update \(a\) by the same affine Clifford and \(d\) by its linear part. A real diagonal degree-at-most-three phase \(F\) acts on the base by the quadratic phase
\[
                            G_d(a)=F(a)+F(a+d),
\]
and does not change \(d\). This formula also covers \(Z\) and CZ.

For a paired Hadamard on one wire, write the old bits as \(a,d\) and new as \(b,e\), temporarily suppressing other wires. Its kernel is \(2^{-1}(-1)^{a e+b d+d e}\). The uniform shared following \(Z\) fault dephases \(e\) exactly, since its phase is \((-1)^{w e}\). A relative shift bit \(t_j\) in the second copy contributes \((-1)^{t_j(b+e)}\). The resulting conditional operation measures the old base wire in the \(X\) basis; its outcome \(e\) is the new difference bit, and the base wire is reset to the \(X\) eigenstate with sign bit \(d_{\mathrm{old}}+t_j\). This identity uses a rank-one measurement, so it holds with arbitrary entanglement of the base wire with other wires. At the end \(Z_o\otimes Z_o\) has value \((-1)^{d_o}\).

One exact shortcut is useful and fixes the parsing independently of the shift parameters. Greedily treat two immediately adjacent \(H_i,H_i\) on the same wire as a paired block. Indeed the actual one-copy block is \(Z^{w_2}X^{w_1}\). In the paired description the new difference is \(d_i+t_1\), and the base undergoes \(Z^{t_2}X^\xi\) with an independent fair bit \(\xi\), modulo an irrelevant scalar on each classical branch. The shared \(w_2\) acts only as a phase depending on the classical difference, so no extra measurement or branch label is needed. This is a simulation identity, not a hiding of either fault slot.

## 2. A fixed symbolic check

Keep shift bits \(t_j\), \(j\in J\), as formal variables and set the others to zero. Maintain one reference *pure* stabilizer state \(\phi\), a classical difference \(d(t,\xi)\), and a Pauli frame \(X^{x(t,\xi)}Z^{z(t,\xi)}\) applied to \(\phi\). Here \(\xi\) are the independent fair bits used up to the current step. Keep binary square-free polynomials of degree at most two for each coordinate of \(d,x,z\). All probabilities and signs are exact. Use fixed implementations of tableau pivoting and linear lifts below, so all choices use only the reference state, not the number of formal shift coordinates.

* Affine gates and the two-Hadamard shortcut update the frame and \(d\) linearly, along with the explicit reference Clifford.
* For an ordinary paired Hadamard on wire \(i\), reference \(X_i\) measurement is deterministic or exactly fair. In the fair case choose reference outcome \(0\), represent the other reference outcome by a Pauli correction from a reference stabilizer anticommuting with \(X_i\), and let \(\xi_{\rm new}\) be its independent fair outcome bit. In the deterministic case the reference outcome is its known constant. The actual outcome equals the reference outcome plus \(z_i\), since the current Pauli frame is the only state difference. After projecting the measured qubit, discard that qubit's old Pauli frame; the correction for a fair outcome on the unmeasured wires is the corresponding Pauli raised to \(\xi_{\rm new}\). The old difference \(d_i\) produces a phase-frame bit \(d_i+t_j\) on the newly reset base \(|+\rangle\), and the actual outcome becomes the new \(d_i\). These are linear operations on the symbolic polynomials.
* For a diagonal \(F\), let \(s+Bv\) be an affine parametrization of the reference state's computational support, with \(B\) full column rank. Compute
\[
                R(v,t,\xi)=G_{d(t,\xi)}(s+Bv+x(t,\xi)),
\]
and let \(R_0(v)=R(v,0,0)\). Test that \(R-R_0\) is affine in \(v\); this is an identity of Boolean polynomials, not tested only on a few branches. Its linear coefficient \(c(t,\xi)\) must have degree at most two. If either test fails, report a specific offending monomial. If both pass, update the reference by the diagonal Clifford phase \(G_{d(0,0)}(\,\cdot+x(0,0))\). Lift \(c\) by a fixed right inverse of \(B^{\mathsf T}\), and add the lifted vector to \(z\). The discarded constant coefficient in \(v\) only affects a branch's global phase.

This last step proves the invariant because it checks exactly the cubic gate's residual action on the actual translated reference support, not on the full Hilbert space. Reference measurement outcomes remain uniformly sampled or deterministic as stated even when the symbolic values vary: a Pauli frame can only interchange the two outcome labels. The number of introduced fair bits is at most \(h\). The precheck substitution has total degree at most six in \(v,t,\xi\), so every ANF computation and test has polynomial bit cost. Standard exact stabilizer tableau and affine support operations suffice, e.g. [Aaronson–Gottesman](https://arxiv.org/abs/quant-ph/0406196), [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). No variable matrix rank across sampled trajectories is assumed constant unless the common-frame test proves it.

## 3. Exact projected support and search

If the test finishes, its quadratic readout bit \(Q(t,\xi)=d_o(t,\xi)\) gives \(C(t)=\mathbb E_\xi(-1)^{Q(t,\xi)}\) for every \(t\) supported on \(J\). For \(p\in\mathbb F_2^J\), uniform averaging in the shift subspace shows that
\[
 \mathbb E_{t,\xi}(-1)^{Q(t,\xi)+p\cdot t}
  = \mathbb E_t(-1)^{p\cdot t} C(t)
  = \sum_{d:\,d|_J=p} a_d^2.                                      \tag{1}
\]
The right side is nonnegative. Let \(K\) be the radical of the polar form of \(Q\) in the joint variables \((t,\xi)\). The left side is nonzero precisely on the explicit affine system
\[
                 p\cdot v_t=Q(v)+Q(0)\qquad(v \text{ in a basis of }K).
\]
This is the usual quadratic character sum: averaging over one radical pair cancels if the linear part there is nonzero, and otherwise summing the nondegenerate quotient has absolute normalized size \(2^{-\operatorname{rank}(B_Q)/2}\). By (1) its sign is positive. This yields exactly the asserted set \(P_J\) and each mass, without finding any signs of individual \(a_d\) from their squares. The empty set certifies \(g\equiv0\). For a nonempty \(P_J\), enumerate all \(2^r\) projected patterns and their \(2^u\) full extensions. Compute each signed \(a_d\) by the [specified-character Gaussian formula](FactorMaskStabilizerSectors.md). Weighting by independent rational biases or by one now gives the readout with polynomial-bit exact arithmetic apart from the stated enumeration.

To discover a passing coordinate set within pin budget \(k\), start with all shift variables formal. If the test fails, select one offending monomial in a coefficient of \(R-R_0\). A restriction setting further shift bits to zero must kill this monomial, or the same failure persists. Indeed all reference choices and fair-bit identities up to this first failing gate depend only on the reference trajectory, which is unchanged by the restriction. All earlier symbolic formulas restrict simply by substitution; setting variables to zero can remove terms but cannot identify distinct surviving monomials. If the offending monomial contains no still-formal shift bit, the current branch cannot pass by further pins. Otherwise branch on pinning a shift bit of that monomial; at most six choices are enough. Recompute and stop after \(k\) pins. The \(6^k\operatorname{poly}(N)\) search bound follows. If full scalar support is polynomial, so is every projected support, hence any passing subset within the logarithmic budget suffices. This is only a complete search for the fixed symbolic test, not a search over all possible decompositions of a conditional mixture.

## 4. Separation from a full-Hilbert forward frame test

For an explicit quantitative comparison with [transparent fault frames](FactorTransparentFaultFrames.md) and [optimal markings](FactorTransparentMarkingSearch.md), make \(b\) disjoint displayed modules. Each uses wires \(x,y,u\) initialized to zero and applies
\[
             H_x,\ H_x,\ \mathrm{CNOT}_{x\to y},\ H_u,\
                        \mathrm{CCZ}(u,x,y),\ H_u .
\]
Finish by computing the parity of the \(u\)'s with CNOTs into a terminal zero bit. At a fixed physical mask, the two consecutive \(H_x\)'s set a basis bit \(x\) equal to the first of their faults; \(y=x\) thereafter. The phase therefore depends on \(u x\). The scalar readout is a single character, the parity of those first faults and of the faults after each preparation \(H_u\). The paired check with all shifts formal succeeds: the two-H shortcut keeps \(x,y\) on computational paths \(\xi\) in the base and on equal differences in the paired state, so the cubic's residual action on the one coherent probe coordinate is linear with affine coefficient.

For the forward full-Hilbert test, any module pays at least one of the total defect \(h-\dim S\). With any Hadamard unmarked this is immediate. If all are marked, at the last \(H_u\) the first \(H_x\) fault has propagated to the translation \(X_xX_y\) and a quadratic part \(u(x+y)\) from the cubic phase; the required \(X_u\) condition forces a nontrivial restriction. The other local faults do not produce that quadratic part, and disjoint modules before the final affine parity cannot compensate each other's restrictions. Thus the minimum forward-test defect is at least \(b\) on these exact displayed circuits. This is not a lower bound on equivalent rewrites.

The paired check is not merely symbolic stabilizer evolution of the original one-copy circuit. For example \(H_u, H_x,H_x,H_y,H_y,\mathrm{CCZ}(u,x,y),H_u\) with all-zero input has response \((-1)^{\omega+r_x r_y}\), where \(\omega\) is the probe preparation fault and \(r_x,r_y\) are the first faults of the two pairs. The paired quadratic test passes, but the sign contains a true nonlinear physical-mask monomial. This module may be appended as another parity term to the displayed separation: it keeps the new retrievable support at four characters while the old optimal defect still grows at least as \(b\).

The method does not show that a general bounded-error circuit can be rewritten to pass with small projected support and few shift pins. As a check on scope, the [unrestricted exact squared-mass problem](FactorFaultMassCounting.md) already contains Boolean counting. A successful compiler must preserve the original decision margin **and** achieve the promised spectral structure; only the retrieval cost is settled on the class proved here.

Run `python3 verify_factor_paired_symbolic_support.py` in ordinary mode for independent exact circuit comparisons on small instances.
