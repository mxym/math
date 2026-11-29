# Diagonal Clifford padding can protect a chosen fault spectrum while resetting the paired phase

The [closed-Pauli reset obstruction](FactorTransferResetTradeoff.md) assumes that the fixed-mask logical action of the pad is a **Pauli**. An explicit non-Pauli pad avoids that obstruction on the same two-CCZ parity witness: it can preserve the ideal value, achieve small average shared-mask reset error, and have an exactly listed small scalar spectrum. The protection is oriented toward a specified few terminal probe directions. It does not yet handle a general succession of quantum gates.

## 1. Physical construction

Work on \(n\) data wires. Let \(P\le\mathbb F_2^n\) be a supplied subspace of protected probe directions, of dimension \(p\), and \(U\le P^\perp\) a supplied subspace of dimension \(q\). Let
\[
 \mathcal M=\{B\in\mathbb F_2^{n\times n}: B=B^{\mathsf T},\
        B_{ii}=0,\ B P\subseteq U\}.
\]
This is an explicit linear space. For \(B\in\mathcal M\) let \(Q_B(a)=\sum_{i<j}B_{ij}a_i a_j\).

A closed physical pad samples the corresponding phase without a hidden nonlinear gate. Compute a basis \(B^{(j)}\) of \(\mathcal M\) by binary elimination. For each basis element, prepare an ancillary classical bit with two exposed consecutive \(H\)'s on zero, so its value is the first of the two mask bits; the second contributes only a scalar phase. For every nonzero upper entry of \(B^{(j)}\), apply \(\mathrm{CCZ}(\mathrm{flag}_j,i,k)\) to the flag and those two data wires. Thus for each fixed physical mask the data see precisely the diagonal Clifford phase \(D_{Q_B}\) with \(B=\sum_j \mathrm{flag}_j B^{(j)}\). With uniform independent masks \(B\) is uniform over \(\mathcal M\). At the zero mask the logical action is identity. There are polynomially many ideal primitives and explicitly exposed Hadamard fault positions. Generally this fixed-mask action is not a Pauli.

## 2. What resets at zero relative shift

Suppose the phase prefix is \(H^{\otimes n}|0\rangle\) followed by an arbitrary explicit diagonal cubic \(F\), with the preparation faults exposed. At **zero relative shift** in the shared-mask pair, the difference \(d\) is uniform. The conditional base is the quadratic phase state
\[
             \phi_d(a)=2^{-n/2}(-1)^{F(a)+F(a+d)}.
\]
Let \(W_d\) be the image of its alternating polar matrix \(B_d^F\); its \(X\)-basis support \(E_d\) is an affine \(W_d\)-coset with uniform coordinate magnitudes. Always \(W_d\subseteq d^\perp\), since the phase difference is \(d\)-periodic.

In the pair the diagonal pad acts, up to phase, as a **\(Z\)-translation** \(Z^{Bd}\) on the base. Put \(L_d=\{B d:B\in\mathcal M\}\). The translated states indexed by \(L_d\) are orthogonal because \(\phi_d\) has full, uniform absolute amplitude in the computational basis. The conditional mixed state is their uniform mixture, with support projector \(E\). In the \(X\) basis this projector has diagonal zero off \(E_d+L_d\), and constant value
\[
                        2^{\dim(W_d\cap L_d)-\dim W_d}
\]
on that support: sum the squared amplitudes of \(\phi_d\) at \(e+\ell\), \(\ell\in L_d\). Projecting onto \(E\) distinguishes this state from any \(X\)-diagonal state by at least one minus that value. The uniform \(X\)-diagonal mixture on \(E_d+L_d\) attains the bound, since its support contains \(E\) and the dimensions give the eigenvalue comparison. Thus the exact conditional minimum trace distance is
\[
                     \delta_d=1-2^{\dim(W_d\cap L_d)-\dim W_d}.        \tag{1}
\]

If \(d\notin P\) and \(d\notin U^\perp\), then \(L_d=d^\perp\). To prove surjectivity, take \(v\in d^\perp\) and choose \(u_0\in U\) with \(d\cdot u_0=1\). Prescribe \(B d=v\) and \(B b=(b\cdot v)u_0\) for \(b\in P\). These prescriptions are linear and define compatible alternating pairings with \(P+\langle d\rangle\): pairs from \(P\) are zero since \(U\le P^\perp\), and \(b\cdot Bd=d\cdot Bb\). Choose a basis extending \(P,d\), and set the remaining unconstrained alternating pairings arbitrarily. This extends to the required \(B\in\mathcal M\). If \(d\notin P\) but \(d\in U^\perp\), the same argument instead gives \(L_d=d^\perp\cap P^\perp\), using \(B b=0\) on \(P\). The reverse inclusions follow from symmetry and alternation in both cases. In particular all \(d\notin P\cup U^\perp\) reset exactly to \(X\)-diagonal form. A joint approximant with the unchanged uniform difference law has trace distance at most \(2^{-q}+2^{p-n}\), by averaging (1).

## 3. Exact one-probe tradeoff and spectrum

Specialize to \(P=\langle u\rangle\), \(u\ne0\), with \(U\le u^\perp\). Then \(\mathcal M u=U\): any prescribed \(Bu\in U\) can be extended to an alternating \(B\), by choosing a basis containing \(u\) and completing its pairings. Let \(r_u=\dim W_u\) and \(c=\dim(U\cap W_u)\). The joint trace distance to the best \(X\)-diagonal approximant with the **same** uniform \(d\) law is exactly
\[
                  \left(2^{-q-1}+2^{-n}\right)
                       \left(1-2^{-(r_u-c)}\right)
                  \ \le\ 2^{-q-1}.                            \tag{2}
\]
For \(d\notin\{0,u\}\) in \(U^\perp\), (1) is \(1/2\) when \(B_d^F u\ne0\), and zero otherwise. The condition \(B_d^F u=B_u^F d\) is the symmetry of the cubic polarization. Within \(U^\perp\), the subset annihilated by \(B_u^F\) has codimension \(r_u-c\). The cases \(d=0\) and \(d=u\) are always in that annihilated subset, but \(d=u\) itself has error \(1-2^{c-r_u}\) since \(L_u=U\). This proves the formula. Its inequality uses \(q+r_u-c=\dim(U+W_u)\le n-1\).

After the pad, apply the **same** cubic \(F\) again and read \(X^u\), which can be done by Hadamards on its support and affine parity into a \(Z\) readout. The two cubic gates cancel for every mask because the pad is diagonal. The preparation fault sign is denoted \(\omega\). A basis average of the remaining quadratic derivative gives exactly
\[
                 g(w)=(-1)^{\omega\cdot u+Q_B(u)}
                             {\bf1}_{B u=0}.                    \tag{3}
\]
The exponent is linear in all the physical mask bits, and \(Bu=0\) is a rank-\(q\) linear constraint on the flag-mask coordinates. The other physical faults have no effect on the readout. The exact scalar Walsh support is therefore the known character from the linear exponent plus the orthogonal space of the constraint, an explicitly listed affine space of size \(2^q\), with each coefficient \(2^{-q}\). The noiseless margin is one. This conclusion is compatible with the reset error (2).

For instance take \(F=\sum_{j=1}^m u_jx_jy_j\) and \(u\) the parity probe on the \(u_j\)'s, precisely the witness for closed Pauli padding. For any \(q\le2m\), choose \(U\) of dimension \(q\) inside \(W_u\). Taking \(q=O(\log m)\) gives \(O(2^{-q})\) average reset error, only \(2^q\) physical characters, and deterministic polynomial extraction and evaluation by known linear equations. To get **exact** reset on every \(d\) for this particular pad, (2) requires \(r_u=c\), hence \(q\ge2m\). There is no claim that the original identical-layer identity requires a pad to be solved; it is a test of the proposed simultaneous conditions.

## 4. Readout protection beyond the witness, and the unresolved part

For a suffix Heisenberg observable whose Pauli flip labels all lie in \(P\), the action of the pad depends on at most \(p(q+1)\) linear combinations of the fresh mask bits. Indeed conjugating a real Pauli \(X^bZ^z\) gives the label \(X^bZ^{z+Bb}\) and sign \((-1)^{Q_B(b)}\). The map \(B|_P\) takes values in \(U\) and is specified by \(pq\) bits. Since \(U\le P^\perp\), \(Q_B|_P\) has zero polarization and has only \(p\) sign bits. All these are linear in the raw flags. This statement holds even for non-Pauli suffixes, provided their flip supports obey the same \(P\) for all subsequent masks. It is a per-pad property, not a bound on the sum of the effective dimensions through arbitrary depth.

Two important limitations prevent a general compilation claim:
* A nonzero relative shift \(\tau\) on the pad's raw flags adds a known but potentially variable quadratic Clifford \(D_{Q_{B(\tau)}(a+d)}\) **after** the conditional \(Z\)-twirl, because the flags change linearly in the raw mask. The zero-shift reset does not erase this extra polarization. Controlling all shifts is needed to recover an arbitrary fault spectrum.
* The proof of the \(X\)-diagonal reset here starts with a conditional **full-support quadratic phase state** and uniform \(d\). A later arbitrary conditional state need not have that form. Directly protecting all probe directions of an arbitrary deep masked suffix may also require a high-dimensional \(P\). Neither a bounded summed rank nor a deterministic all-shift simulation has been established.

This is a positive repair of the specific Pauli reset example and a reusable observable-oriented gate identity. It does not prove a gap-preserving sparse deterministic compiler for general BQP.

Run `python3 verify_factor_diagonal_clifford_pad.py` in ordinary mode for exact alternating-map, reset-distance, physical-pad, and spectrum checks.
