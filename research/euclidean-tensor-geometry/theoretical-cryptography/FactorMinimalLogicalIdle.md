# One exact logical idle, but not a repeatable one, on the minimum pair-linear bank word
**Question.** Can the physical state change while an unobserved gauge changes and a fixed subsystem decoder sees exactly the same unknown logical qubit? This issue is not settled by the nonrecurrence of a whole physical state. Here the word is exactly one full Z bank followed by one full X bank, repeated, on the minimum width with neighboring pair-linearity. The experiment starts with the all-plus physical state for logical zero. The conclusion is **yes for one use and no for indefinite reuse of that same two-bank word**; it does not concern the fixed three-color benchmarks or impose a cost on an arbitrary time-dependent decoder.

With three wires per triple and neither bank reusing a pair from its neighbor, any triple must meet three different triples in the other bank. Thus at least nine wires are needed. At nine wires every pair of matchings of this form is the row and column partition of a \(3\times3\) grid after relabeling. Write \(P\) for the negative spectral projector of the full diagonal row bank, \(Q\) for that of the full reflected column bank, and
\[
                   U=(I-2Q)(I-2P).
\]
The tested word therefore represents all adjacent-pair-linear two-bank words at that minimum width. Alternating repetitions preserve the pair-linearity at the word boundary as well.

We ask for a fixed real isometric embedding \(V:\mathbb R^2\otimes G\to\mathbb R^{512}\), normalized gauge states \(g_j\), and
\[
 V(|0\rangle\otimes g_0)=|+\rangle^{\otimes9},\qquad
 U^j V(l\otimes g_0)=V(l\otimes g_j)
\]
for every logical vector \(l\) and every allowed number \(j\) of uses. The gauge need not remain the same, and the decoding need not have any specified simple form or cost.

## A genuine one-use logical idle

Let \(\psi_0=|+\rangle^{\otimes9}\). The X-basis bank fixes \(\psi_0\), and the overlap with the full word is \(c=\langle\psi_0,U\psi_0\rangle=(3/4)^3=27/64\). There exist real unit vectors \(e_+,e_-\) orthogonal to \(\psi_0\) with \(Ue_\pm=\pm e_\pm\). Here are explicit choices up to normalization, numbering the grid row-major from 0:

* For \(e_+\), take the difference of two products with \(|0\rangle\) at the zero placements \(0,4,8\) and \(1,5,6\), respectively, and \(|+\rangle\) elsewhere. Each row has a zero and each column a plus, so both banks fix each product. The two overlaps with \(\psi_0\) are equal.
* For \(e_-\), take the difference of two products with first row \(|111\rangle\); the zero placements on its other rows are \(3,7\) and \(4,8\), respectively, and all remaining wires are plus. On each product the row bank contributes one minus, and every column has a plus so the X-bank acts trivially. Again the two overlaps with \(\psi_0\) agree.

They are orthogonal to each other as distinct orthogonal-matrix eigenstates. Put
\[
       \psi_1=\sqrt{(1+c)/2}\,e_++\sqrt{(1-c)/2}\,e_- .
\]
Both pairs \(\{\psi_0,U\psi_0\}\) and \(\{\psi_1,U\psi_1\}\) have Gram matrix \(\left(\begin{smallmatrix}1&c\\c&1\end{smallmatrix}\right)\). The two pairs are orthogonal to each other, since \(U\) preserves the span of \(e_+,e_-\) and its orthogonal complement. Choose unit gauges \(g_0,g_1\) with this same overlap. Sending \(|i\rangle\otimes g_j\) to \(U^j\psi_i\), \(i,j\in\{0,1\}\), therefore extends to a real isometry giving the desired one-use identity. The gauges are genuinely different because \(c\ne1\). This is an existence construction, not an assertion that its encoder or decoder can itself be compiled into the restricted banks.

## Repeatability needs an independent copy of the visible spectrum

If such a fixed decoding survives repeated use, the cyclic part of the gauge must appear as **two orthogonal equivalent copies** in the physical word: one for each logical basis state. In particular after complexification any eigenvalue present in the spectral support of \(\psi_0\) must have multiplicity at least two in \(U\). This follows either from representing \(U\) on the span of the \(g_j\)'s as \(I_{\rm logical}\otimes U_{\rm gauge}\), or by taking the same spectral projector polynomial of \(U\) on both encoded logical states. One copy of a complex conjugate rotation pair is *not* two logical copies.

For the two involutions, any principal eigenvalue \(\mu\in(0,1)\) of \(PQP\) yields a physical rotation pair whose sum is \(4\mu-2\). Indeed let \(e\) be its unit eigenvector in the range of \(P\) and \(f=(Qe-\mu e)/\sqrt{\mu(1-\mu)}\). On the plane \(e,f\), the projector \(P\) is diagonal with entries \(1,0\), and \(Q\) has diagonal entries \(\mu,1-\mu\) and off-diagonal entries \(\sqrt{\mu(1-\mu)}\). Thus \(U\) acts there with eigenvalues \(2\mu-1\pm2i\sqrt{\mu(1-\mu)}\). Orthogonal principal eigenvectors give orthogonal planes; the remaining endpoint sectors contribute just signs. Distinct interior \(\mu\)'s give distinct pairs, so a simple interior \(\mu\) gives a simple physical complex eigenvalue. If \(e\) overlaps \(P\psi_0\), the actual real state has nonzero projection onto this plane and onto both complex branches.

### Exact simple visible eigenvalue without a numerical spectrum

In either bank the negative subspace has rank \((512-6^3)/2=148\). If \(A,B\) are the corresponding computational negative-label sets for rows and columns, the matrix of \(512PQP\) on the row-negative subspace is
\[
       M=C C^T,\qquad C_{xy}=(-1)^{x\cdot y}\quad (x\in A,\ y\in B).
\]
The vector \(P\psi_0\) there is proportional to \(b=\mathbf1\). The rank and overlap certificate operates entirely over \(\mathbb F_{13}\). At \(r=4\),
\[
 \operatorname{rank}(M-rI)=147,\qquad
       \ker(M-rI)=\langle v\rangle,\qquad
       v^Tv=8,\quad v^Tb=4\pmod{13}.
\]
The first nonzero scalar splits off a one-dimensional nondegenerate invariant eigenspace, so \(r\) is a *simple* modular root of the characteristic polynomial. The second implies \(M-rI+bb^T\) is invertible modulo 13: a supposed null vector first pairs with \(v\) to give \(b^Tx=0\), then is a multiple of \(v\), then is zero.

To lift, factor the monic integer characteristic polynomial of \(M\) into monic irreducibles over the rationals. The simple modular root \(r\) lies in the reduction of exactly one such factor, with multiplicity one both modularly and in characteristic zero. It cannot be the factor for the endpoints \(0\) or \(512\), since \(r\) is distinct from both residues. That factor cannot divide the characteristic polynomial of \(M+bb^T\), because its reduction would otherwise force zero determinant at \(r\). Any real eigenvector of \(M\) at any of its roots must therefore overlap \(b\): otherwise the corresponding real root would also be a root of the shifted characteristic polynomial, implying divisibility by the same irreducible factor. The spectrum of \(M\) is real and lies in \([0,512]\), hence this supplies at least one exact simple visible interior principal eigenvalue after dividing by 512.

Consequently the all-plus input cannot have a repeatable exact logical idle for this two-bank word. A finite sufficient diagnostic horizon is 297 uses: there are at most \(2\cdot148+2=298\) distinct physical eigenvalues, so an exact polynomial projecting onto the simple visible eigenvalue has degree at most 297. If the same decoder and gauge worked through that many uses, applying this polynomial to both logical inputs would produce two nonzero orthogonal physical eigenvectors of a simple eigenvalue. This horizon bound is not claimed minimal. In particular the explicit one-use construction above survives only one: \(U^2\psi_1=\psi_1\), whereas \(\psi_0\) does not return. The indefinite obstruction does not rule out a different decoder for a shorter finite schedule, a wider word, more than two banks in a repeated word, or approximate logical idling.

## Checks

The verifier builds the 148-square integer Gram from the actual gate table and uses exact modular elimination to verify both rank statements and the two overlaps. It independently reconstructs the Gram by full integer Walsh butterflies on computational basis columns; direct signed banks verify both explicit idle witnesses and the rational gauge overlap \(27/64\). The same nonzero modular witnesses hold for 12 independent physical relabelings. No floating spectrum is needed by the certificate or used as a proof. No frozen case is invoked, and no simulation speed or complexity separation is asserted.
