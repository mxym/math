# Moving-rank physical fibres with a bounded-degree inner inverse

A parameterized path pivot can pay physical normalization even if its output image moves so that **no useful fixed row space survives**. For a Boolean matrix pencil \(A(z)\), search linearly for a bounded-degree inner inverse \(G(z)\) satisfying \(A G A=A\). It gives a low-degree uniform parametrization of every consistent fibre. On a certified fixed-width rank interval \([R,R+c]\), the exact variable fibre weights can be recovered by low-order principal minors, giving deterministic signed estimation at effective physical scale \(\Gamma2^{-R}\). This does not require the rank itself to be constant or the right-hand side always to be consistent.

There is an explicit Clifford+CCZ return family with a valid moving-rank path chart, where a fixed row projection can account for at most one power of two but the inner-inverse method accounts for the growing physical factor and a rank-one variation. The same underlying circuits have an elementary independent solution. These are representation-level simulation and certification results, not a universal P=BQP argument.

## 1. Recover a low-degree inner inverse and integrate fibre signs

Let \(A(z)\) be an explicit \(m\times n\) matrix of Boolean polynomials and \(b(z)\) an explicit \(m\)-vector. For fixed degrees, finding a matrix \(G(z)\) with \(\deg G\le D\) and
\[
                       A(z)G(z)A(z)=A(z)                              \tag{1}
\]
is a binary linear system on the coefficients of \(G\). The unknowns occur linearly because both copies of \(A\) are fixed; equate all coefficients in the square-free Boolean ring. Thus the test succeeds if and only if an inner inverse of the prescribed degree exists. It is deterministic polynomial bit time for fixed input and candidate degrees. No condition \(GAG=G\) is needed.

Put \(E=AG\), \(J=I+GA\). Pointwise \(E\) is idempotent with image equal to \(\operatorname{im}A\), and \(J\) is a projection onto \(\ker A\). Indeed \(E^2=E\), \(EA=A\), and \(AJ=0\) while \(J\) fixes \(\ker A\). Thus \(A(z)x=b(z)\) is consistent exactly when \(Eb=b\). In that case
\[
                         x(z,w)=G(z)b(z)+J(z)w
\]
for uniform \(w\in\mathbb F_2^n\) is uniform on its solution space, with exactly \(2^{r(z)}\) preimages per point, \(r(z)=\operatorname{rank}A(z)\). All these maps have bounded degree. For any residual signed \(\varphi\), the exact weighted identity is
\[
 \mathbb E_x[\varphi(z,x)1_{\{A(z)x=b(z)\}}]
   =2^{-r(z)}1_{\{E(z)b(z)=b(z)\}}\,\mathbb E_w[\varphi(z,x(z,w))].
 \tag{2}
\]
An inconsistent right-hand side contributes zero, not a normalized conditional value. Substitute in all other signs and consistency constraints as well. This does not choose a variable basis for the moving image or require a constant subspace of it.

## 2. Compute the rank weight on a fixed-width interval by low-degree tests

Assume \(r(z)\in[R,R+c]\) for every parameter word, where \(c\) is a fixed constant. This has to be verified separately. For example, it is enough to give bounded-degree matrices witnessing \(A=C D'\) with inner dimension \(R+c\) and \(L A S=I_R\); both are polynomial-identity checks. The rank interval can also follow from direct structure. An inner inverse alone does not imply a small interval.

Choose \(s\) least with \(2^s>c\), with \(s=0\) permitted for \(c=0\). For a pointwise idempotent \(E\) with rank \(r\),
\[
                   \det(I+tE)=(1+t)^r
\]
over \(\mathbb F_2[t]\), by decomposing its image and kernel. The coefficient of \(t^j\) is the sum of all principal minors of size \(j\). For \(j=2^i\) this coefficient is exactly bit \(i\) of \(r\), since \((1+t)^r\) factors as the product of \(1+t^{2^j}\) at precisely the set bits of \(r\). For each \(0\le i<s\) we can form this bit as a Boolean ANF in \(z\), by enumerating all principal minors of the fixed size \(2^i\). Their degrees are bounded by \(2^i\deg E\). This determines \(r\bmod2^s\), hence its exact value in the certified interval, even if that interval crosses a residue boundary. The rank-class indicators are explicit bounded-degree products of the tests for those \(s\) bits.

For an actual signed path amplitude \(\Gamma\mathbb E[\cdots]\), (2) now gives \(\Gamma2^{-R}\) times an average with weights \(2^{-j}\) on rank \(R+j\), together with consistency and the composed phase. Use the [fixed-degree generator](https://eccc.weizmann.ac.il/report/2007/132/download/) for each rank class and consistency condition. The bounded-degree phase, the class and all consistency polynomials may be combined by the Fourier identity for a vector being zero, so the number of constraints does not add to the degree. The generator evaluation only checks predicates directly; it does not enumerate their characters. Since \(\sum_{j=0}^c2^{-j}<2\), a raw generator tolerance of at most \(\epsilon/(2|\Gamma|2^{-R})\) suffices for physical additive error \(\epsilon\). If \(|\Gamma|2^{-R}\le\epsilon\), zero is already certified by the magnitude of the remaining integrand. This is polynomial bit time when the numerical scale \(|\Gamma|2^{-R}\) is bounded by a polynomial and all the stated degrees and \(c\) are fixed. Large rank windows are not covered by this estimate.

## 3. Actual normalized return amplitudes with rotating images

Take \(m+1\) separate pairs of data wires. Prepare all data and selector bits uniformly by Hadamards, apply an initial diagonal sign, apply Hadamards on the **data** only, apply a final diagonal sign and return against the all-zero state after inverse uniform preparation. Let \(a,b\) be the two-bit data path words on each side of the middle Hadamards. The selector bits keep the same values on both sides of that middle operation. This gives an actual physical factor \(\Gamma=2^{m+1}\) in the normalized signed mean. All operations below are explicit Clifford+CCZ gates.

For each of the first \(m\) pairs, put \(a_1a_2\) and \(b_1b_2\) on its two diagonals. Its written sign polynomial, including \(a\cdot b\), is
\[
                  (a_1+b_2)(a_2+b_1).
\]
Choose invertible linear path coordinates \(q_1=a_1+b_2,\ q_2=a_2+b_1,\ d_1=a_1,\ d_2=a_2\). For each pair add its own two exposed uniform selector bits \(z=(z_1,z_2)\); they are physical spectator wires in this part of the circuit. Put
\[
               v(z)=(1+z_2+z_1z_2,\ z_1+z_2).
\]
It visits all three nonzero vectors of \(\mathbb F_2^2\). Replace \((q_1,d_1)\) by a new pair \(u\) using the two rows \(v(z)\) and \((1+v_1(z),v_1(z))\). They form a binary matrix of determinant one for every nonzero \(v\). This is an exact measure-preserving change of written path coordinates, not an assumption about a sampled postselection. On \(x=(q_2,d_2)\) the phase becomes \(u^\mathsf T v(z)e_1^\mathsf T x\). Averaging \(u\) enforces \(A_i(z)x=0\) with \(A_i(z)=v(z)e_1^\mathsf T\), of rank one and rotating image.

For the last two data wires use one additional exposed bit \(t\). The diagonal signs together with their middle kernel and a selectable marker \(\vartheta=0,1\) give
\[
               a\cdot b+t(a_1a_2+b_1b_2)+\vartheta t .
\]
Use multipliers \((a_1,b_2)\) and data \((a_2,b_1)\). Their constraint matrix is
\[
               A_*(t)=\begin{pmatrix}t&1\\1&t\end{pmatrix}.
\]
It has rank two for \(t=0\) and rank one for \(t=1\). The full constraint matrix is the direct sum of the \(m\) moving blocks and this rank-switching tail, with rank in \([m+1,m+2]\). The signs of the actual circuit are unchanged by the reparametrization.

For a moving block use \(G_i=e_1(v_1,1+v_1)\), because \((v_1,1+v_1)\cdot v=1\); then \(A_iG_iA_i=A_i\). For the last block the choice \(G_*=(1+t)\begin{pmatrix}0&1\\1&0\end{pmatrix}+t\,e_1e_1^\mathsf T\) works, and all these certificates have bounded degree. The rank interval is certified directly: each first block has rank one and the last ranges from one to two. Thus the algorithm pays \(2^{-m-1}\), leaving numerical scale one, and uses only the low-order rank parity to give the additional factor \(1/2\) when \(t=0\).

No fixed row map with at least two independent rows maps the parameterized image onto its whole target for every selector assignment. Fix \(t=1\); the tail image is a line. For any proposed projection of rank at least two, choose a nonzero combination of its rows annihilating that tail line. In each moving block independently a nonzero 2-bit row annihilates one of the three available nonzero vectors \(v(z)\), and a zero row annihilates all. Choose the selectors accordingly; the row combination annihilates the entire image, disproving surjectivity. The first row of the tail alone does provide a constant rank-one projection, so the maximum is exactly one. In particular neither a fixed row projection nor the constant-output section of the [preceding method](FactorPhysicalPolynomialSections.md) can pay the increasing scale in this stated chart by itself.

For \(t=0\) the last pair's normalized amplitude is \(1/2\) for either marker. For \(t=1\) its amplitude is \(+1\) or \(-1\) for the two markers. Thus the full return amplitudes are \(3/4\) and \(-1/4\), with probabilities \(9/16\) and \(1/16\). Two independent trials joined by OR give actual YES probability \(207/256>2/3\) and NO probability \(31/256<1/3\). No conditioning on selectors was used. The phase coordinate change was deliberately chosen to make the rank-image obstruction visible: the original circuit is also tractable by its direct product structure, and the proof does not rule out other path charts.

## Replay and limits

Run `python3 verify_factor_moving_rank_physical_fibres.py` in normal mode. It solves and checks 72 exact rectangular inner-inverse systems, computes and checks principal-minor rank bits, checks signed fibre weights and inconsistent right-hand sides by independent enumeration, exhausts the small moving-image fixed-projection obstruction, and computes the physical signed amplitudes in the original circuit coordinates. The scope is a low-degree inner inverse with a separately certified fixed-width rank interval. No assertion is made that arbitrary BQP admits such a chart, such an interval, or a polynomial effective normalizer.
