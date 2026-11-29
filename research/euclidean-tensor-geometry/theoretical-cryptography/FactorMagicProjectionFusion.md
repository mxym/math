# Fusion of unbiased magic projection checks

A fixed-angle improvement of [projected-magic compilation](FactorProjectedMagicStabilizers.md). A single unbiased Pauli check has an exact characterization of when it creates an extra stabilizer: it must check the product of the two locally missing Bloch directions and act nowhere else. For any number of mutually commuting unbiased checks, such a pair can be collapsed by a signed Clifford transformation, with exact update of all other checks. The process can strictly reduce the number of characters needed for the same final Pauli readout, beyond the initial strict-rank quotient.

## Model and results

Let \(\mu=\bigotimes_{i=1}^m(\cos\theta_i|0\rangle+i\sin\theta_i|1\rangle)\), with odd \(\pi/8\)-multiple angles. Single-site Pauli expectations are zero on \(X\) and signs times \(1/\sqrt2\) on \(Y,Z\). Call a signed commuting Pauli check group \(H\) of rank \(k\) **unbiased** if \(\langle\mu|h|\mu\rangle=0\) for every nonidentity \(h\in H\). This means every joint syndrome has probability \(2^{-k}\). We work with the normalized joint positive eigenspace projection. Let
\[
 d(H)=\operatorname{rank}_{\mathbb F_2}\big(\text{the map from labels in }H\text{ to their Z masks}\big).
\]

* For a single check, the projected state has exactly the proposed stabilizer and no additional independent one, except when the check is \(\pm X_a X_b\) at two distinct sites and identity elsewhere. In that case these two sites become a two-qubit stabilizer state and contribute one additional independent stabilizer.
* In an arbitrary unbiased group, a check \(\pm X_a\) or \(\pm X_a X_b\) can be fused away. Given the signed check tableau, a polynomial-time step outputs the exact normalized projected state as a known Clifford image of a projection of the **remaining** magic product, with a smaller unbiased check group \(H'\), and some initialized stabilizer ancillas. At most two magic sites are removed in a step and \(d(H')\le d(H)\). It suffices to test a polynomial number of one- and two-site labels for membership; the full group need not be listed. New eligible pairs can appear after a step.
* For the final reduced group \(H_*\), a fixed Pauli readout is exactly evaluable in \(2^{d(H_*)}\operatorname{poly}(N)\) deterministic bit time, with at most \(2^{d(H_*)}\) explicitly generated Clifford overlaps. A family of actual Clifford+T words has \(d(H)\) linear in the number of gates, but \(d(H_*)=0\) after fusion, with unchanged constant decision gap. This is not a claim that arbitrary circuits have small fused rank or that arbitrary fusion order minimizes it.

## 1. Complete single-check classification

Unbiasedness of a single nontrivial check \(h\) means at least one of its sites is locally \(X\), since every product with labels only \(I,Y,Z\) has nonzero expectation. If \(Q\) is a new Hermitian Pauli stabilizer up to sign, then it commutes with \(h\), is not proportional to \(I,h\), and its normalized expectation is
\[
 \langle Q\rangle_{\rm proj}=\langle Q\rangle_\mu+\langle Qh\rangle_\mu.
\]
Both summands must be nonzero with the same sign to have modulus one. Each has magnitude \(2^{-w/2}\) with positive integral weight \(w\). Modulus one then forces both weights to equal two: odd weights contribute an irrational \(\sqrt2\) multiple which cannot sum to one (or cancel for same signs), and among positive even weights only \(1/2+1/2\) works.

Let \(x\) be the number of \(X\) sites of \(h\), and \(z\) its number of \(Y,Z\) sites. At each \(X\) site, \(Q,Qh\) must both be nonidentity, with \(Y,Z\) interchanged. At a \(Y,Z\) site, \(Q\) must be identity or coincide with that local direction, otherwise one product has an \(X\) there. Outside \(h\)'s support their labels agree. Thus \(4=2x+z+2t\), where \(t\) counts the support shared outside. Commutation of \(Q\) with \(h\) requires \(x\) even; since \(x>0\), it follows that \(x=2,z=t=0\).

Conversely for \(h=s X_a X_b\), \(s=\pm1\), let \(y_a,z_a,y_b,z_b\) be the signs of the four local \(Y,Z\) expectations. If \(s y_a y_b z_a z_b=+1\), use \(Q=Y_a Z_b\) with its eigenvalue sign \(y_a z_b\). If the same product is \(-1\), use \(Q=Y_aY_b\) with sign \(y_a y_b\). The direct two-term formula verifies the signed stabilizer in each case. Together with \(h\) this is a full two-qubit stabilizer group on the affected pair; all other original magic factors remain untouched. There can be no more signed stabilizers on those factors because none of their one-qubit nonidentity Pauli expectations has modulus one. The singleton \(s X_a\), though giving no additional independent stabilizer, likewise prepares an exact known stabilizer on its one site.

## 2. Fuse inside a large commuting check group

Test membership of signed singleton or pair \(X\) labels in \(H\) by binary elimination, fixing their actual signs using the tableau. Choose one such \(h\). Project \(h\) first (success \(1/2\)). In the two-site case use the signed stabilizer \(g\) constructed above in addition to \(h\); in the one-site case only \(h\) is needed. The resulting intermediate state is the magic product on untouched sites tensored with a known one- or two-qubit stabilizer on the excised sites.

Every original check outside \(\langle h\rangle\) still has zero expectation: its new expectation is the sum of its old expectation and that of its product with \(h\). Both were zero. In particular let \(H_0\) be the centralizer within \(H\) of the new spectator stabilizer (commutation with \(h\) is automatic). Its restriction to the live sites is a commuting signed check group \(H'\), evaluating spectator-only factors at their known eigenvalues. The kernel of this restriction on labels is exactly \(\langle h\rangle\): otherwise a check outside \(\langle h\rangle\) would now have scalar expectation \(\pm1\). No nonidentity check of \(H'\) has nonzero product expectation. Thus \(H'\) is unbiased and has rank \(k-1-r\), where \(r\) is zero or one according to whether any original check anticommutes with \(g\).

If \(r=0\), this proves the reduction and gives the decoder, which only appends the spectator. If \(r=1\), choose \(P\in H\) anticommuting with \(g\); now \(H\) is generated by \(H_0\) and \(P\). After \(H_0\) is projected, the spectator is still in the \(+1\) eigenspace of \(g\). The remaining normalized projection \((I+P)/\sqrt2\) on that eigenspace is implemented by the Clifford
\[
 C=\frac{I+P g}{\sqrt 2}.
\]
Indeed \(P g\) is anti-Hermitian and squares to \(-I\), so this is a Pauli quarter turn, and its action on a \(g=+1\) vector equals the stated projection. The two summands of \((I+P)|\xi\rangle\) for a \(g=+1\) vector lie in opposite \(g\) eigenspaces, giving the exact \(1/2\) success factor for the selected branch before normalization. The decoder appends the known spectator and applies this Clifford. Thus even a check coupling the new stabilizer to many untouched magic sites is accounted for without a larger remaining projector. The normalized transformation and signs are all explicit; it never replaces a projection by unconditional sampling.

When restricting \(H_0\) to the live sites, the Z masks on those positions are coordinate projections of a subspace of the old masks. Thus \(d(H')\le d(H)\). The rule can be iterated in polynomial time since every step eliminates at least one site; record the inverse observable transports or the successive Cliffords. No assertion about optimal fusion order is needed.

## 3. Read the remaining mixed rank exactly

For any residual group, first project the purely \(X\)-type subgroup \(H_X\), of rank \(u=k-d(H)\). In the tensor X eigenbasis with labels \(x\in\mathbb F_2^m\), the product magic amplitude is
\[
 2^{-m/2}\exp\!\left(i\sum_j \theta_j(-1)^{x_j}\right).
\]
The \(X\)-only signs restrict \(x\) to an explicit affine space \(x=x_0+A y\). Its logical coordinates are implemented by a binary Clifford isometry, using fresh stabilizer spectators for fixed coordinates. The resulting normalized logical state is a **commuting** layer of Pauli rotations about \(X^{A_{j,*}}\) with angle \((-1)^{(x_0)_j}\theta_j\), acting on \(|0^{m-u}\rangle\). The initial selection probability is exactly \(2^{-u}\) by constant amplitude magnitude. All original checks outside \(H_X\) still have expectation zero, since the new expectation is their normalized sum over coset products with \(H_X\). The residual checks restrict to an unbiased commuting logical group of rank \(d(H)\), by the same scalar-kernel argument, since they all commute with the fixed \(X\) register.

Conjugate the desired Pauli by the known decoders, stripping stabilized spectators or returning zero if its spectator expectation vanishes; the full state representation is exact. In the remaining logical projector, return zero if the observable anticommutes with some check. Otherwise sum its products with all \(2^{d(H)}\) checks, whose common probability normalization is exactly canceled. For each product Pauli, conjugation by the commuting rotations of odd \(\pi/8\) angle is one signed Clifford as in the [ordered dilation](FactorOrderedPauliCommutingDilation.md): the anticommuting subset contributes doubled-angle Clifford factors and the rest contribute nothing. Each overlap on the known stabilizer input is computed exactly in polynomial bit time. Both the list of check products and the summands are generated without search or numerical rare-event estimation.

For a Pauli path state from the previous note, write \(A_{\rm path}\) for its X-mask coordinate map. Its check labels have X mask \(e\in\ker A_{\rm path}\) and Z mask \(J e\), where \(J\) is the symmetric binary phase matrix of the normal-order quadratic Clifford. On this kernel \(J e=G e\), with \(G\) the strict lower anticommutation triangle in written order: adding \(z_j\cdot\sum_i e_i x_i=0\) to the \(j\)-th expression for \(J e\) changes the upper-triangular term into the remaining lower commutator terms. More explicitly \(J_{jj}=z_j\cdot x_j\) and \(J_{ij}=z_i\cdot x_j\) for \(i<j\). Thus initial \(d(H)=\operatorname{rank}(G|_{\ker A_{\rm path}})\), which is the previous quotient rank, not a new bound by itself. These path checks really are unbiased: a nonzero relation has a first written position \(j\) with \(e_j=1\), where \((G e)_j=0\), giving an \(X\)-only factor. This covers the full-label Choi path as well, whose relations also lie in the X-mask kernel.

## 4. Strict decrease on a gap-preserving family

On two data qubits \(a,b\) in \(|00\rangle\), take the written axes \(X_a, X_aZ_b, X_b, -X_b\), all at \(\pi/8\), with readout \(Y_aZ_b\). The expectation is \(+1\). Its coefficient-word checks are
\[
 h=-X_3 X_4,\qquad h'=X_1X_2 Z_3Z_4
\]
of mixed rank one. These identities follow either from the selector Gram matrix or direct word-phase subtraction between selectors differing in bits \(1,2\) or \(3,4\). Initially only the pair \(3,4\) is eligible. The state it creates has \(Z_3 Z_4=+1\), so restriction turns \(h'\) into \(X_1X_2\), now eligible. The second fusion leaves no active checks or magic sites. The same process in \(b\) disjoint blocks with the product observable gives \(d(H)=b\) and \(d(H_*)=0\), with exact expectation \(+1\). This family is also easily simplified by known gate cancellations; it witnesses the strict quantitative difference, not a hard input. Importantly, erasing a single rotation using only the initial surviving stabilizers of the earlier [dressing-and-erasure model](FactorStabilizerDressingReadout.md) does not suffice in this family.

Prior context includes the reduction of anticommuting Pauli postselection with stabilizer ancillas in the canonical form of Beverland et al., [arXiv:1904.01124](https://arxiv.org/abs/1904.01124), and parity phase representations in Amy–Mosca, [arXiv:1601.07363](https://arxiv.org/abs/1601.07363). The special case of fusing two magic states and phase polynomial manipulations are not claimed in isolation as new. The additional scope here is the sharp single-check stabilizer characterization, the unbiased iterative reduction coupled to a monotone mixed-rank and exact readout cost, and its fit with the ordered path profile. No small fused rank is known to be guaranteed by a compiler for arbitrary BQP circuits.

Finite replay: run python3 verify_factor_magic_projection_fusion.py in normal mode with the preceding two exact helper checkers. It enumerates rank-one stabilizer groups exactly and compares every small Pauli expectation before and after each fusion, including coherent check removal and a cascade in which the second eligible pair is created by the first.
