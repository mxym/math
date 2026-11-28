# Square-zero matrix lifting over a PID

Let \(R\) be a principal ideal domain, with fraction field \(K\). Let \(N\in M_n(R)\) satisfy \(N^2=0\). Write \(r=\operatorname{rank}_K N\), \(s=n-2r\), and let \(0\ne d_1\mid d_2\mid\cdots\mid d_r\) be the nonzero Smith factors of \(N\), up to associates. The identity matrix is implicit in constant terms of matrix polynomials.

**Theorem A (all monic quadratics).** For \(f(T)=T^2-uT-v\) in \(R[T]\), the equation \(f(B)=N\) has a solution \(B\in M_n(R)\) exactly as follows.

* If \(f\) is irreducible over \(K\), both \(r\) and \(s\) must be even, and \(f\) must have a scalar root modulo \(d_{j+1}/d_j\) for every odd \(j<r\).
* If \(f=(T-a)(T-b)\) with \(a,b\in R\), there is a solution whenever \(r\) is even or \(s>0\). In the remaining case \(r\) odd and \(s=0\), there is a solution if and only if \(a\ne b\) and \(a-b\mid d_r\). Thus the repeated-root case has no solution in this remaining regime.

A quadratic that splits over \(K\) has its roots in \(R\) by integral closure. The scalar congruences in the first bullet are vacuous modulo a unit and can be replaced by one congruence modulo their least common multiple, with an empty least common multiple equal to \(1\).

**Theorem B (arbitrary pure nilpotent powers).** For any integer \(k\ge2\), \(B^k=N\) is solvable over \(R\) if and only if it is solvable over \(K\). The exact criterion is
\[
 s\ \ge\ k\left\lceil \frac{r}{k}\right\rceil-r ,
\]
with the right-hand side zero for \(r=0\). All admissible Smith weights are lifted by an explicit weighted chain construction.

**Theorem C (local-global boundary over the integers).** Every equation covered by Theorem A over \(\mathbb Z\) is soluble over \(\mathbb Z\) if and only if it is soluble over \(\mathbb Z_p\) at every prime \(p\). In contrast, for each integer \(k\ge3\) there is a square-zero integer \(N\) such that \(B^k=I+N\) is soluble over \(\mathbb Q\) and every \(\mathbb Z_p\), but not over \(\mathbb Z\). The exhibited witnesses over the fraction field and every completion have determinant one.

The Smith normal form used below and the field-valued Jordan criterion in Theorem B are classical and separately credited in UPSTREAM.md. The lifting statements address integral matrix equations, not integer factorization or cryptographic targets.

## 1. The common lattice normal form

Set \(U=(\operatorname{im}N\otimes_R K)\cap R^n\), the saturation of the image, and \(L=\ker N\). They are saturated and \(U\subseteq L\). The induced injection \(R^n/L\to U\) has full rank \(r\) between free \(R\)-modules. Here the kernel and saturated image are direct summands: the relevant quotients are finitely generated torsion-free over a PID and hence free. Choose separate Smith bases for this injection, then a complement of \(U\) in \(L\) and lifts of the quotient basis. This yields a single basis of \(R^n\) ordered by blocks of sizes \(r,s,r\):
\[
 N=\begin{pmatrix}0&0&D\\0&0&0\\0&0&0\end{pmatrix},\qquad
 D=\operatorname{diag}(d_1,\ldots,d_r).                                      \tag{1}
\]
These are the same nonzero Smith factors as for \(N\) on \(R^n\), since the other blocks in (1) vanish. A matrix commuting with \(N\) preserves \(L\) and \(U\): for \(U\), if a nonzero multiple of a vector lies in \(\operatorname{im}N\), the same multiple of its image also lies there. Thus it has block form
\[
 B=\begin{pmatrix}X&P&C\\0&Y&Q\\0&0&Z\end{pmatrix},
 \qquad XD=DZ.                                                               \tag{2}
\]
Conversely any matrix of this form satisfying \(XD=DZ\) commutes with \(N\). A solution of any polynomial equation \(f(B)=N\) must commute with \(N\). For the quadratic above, substituting (2) shows that the remaining equations are exactly
\[
 \begin{gathered}
 f(X)=f(Y)=f(Z)=0,\\
 (X-uI)P+PY=0,\qquad (Y-uI)Q+QZ=0,\\
 (X-uI)C+CZ+PQ=D.                                                            \tag{3}
 \end{gathered}
\]
Empty blocks are omitted when \(r=0\) or \(s=0\).

## 2. An odd-dimensional scalar-root lemma

Let \(q\in R\) be nonzero. If \(W\) is an odd-dimensional square matrix over \(R\) and \(f(W)=0\bmod q\) for a monic quadratic \(f(T)=T^2-uT-v\), then \(f(c)=0\bmod q\) for some scalar \(c\in R\). This fails in general for even dimension (the companion matrix can solve an irreducible quadratic over a field).

First suppose that the characteristic is not two. We use the following square version: if \(J\) is a square matrix of odd size \(m\) and \(J^2\equiv \Delta I\bmod a\) for nonzero \(a\), then \(\Delta\) is a square modulo \(a\). If \(\Delta=0\) this is immediate. Write the condition at a prime power dividing \(a\), use the normalized valuation \(w\) of the localized DVR, and set \(e=w(a)>0\). If \(w(\Delta)\ge e\), zero is a local solution. Otherwise write \(h=w(\Delta)<e\) and
\[
 J^2=\Delta(I+E),\qquad E\in \pi^{\,e-h}M_m(R_{(\pi)}).
\]
Then \(\det(I+E)\equiv1\bmod\pi^{e-h}\) is a unit, so
\[
 2 w(\det J)= mh,\qquad
 z=\frac{\det J}{\Delta^{(m-1)/2}},\qquad
 w(z)=h/2\ge0,\qquad z^2=\Delta\det(I+E).
\]
All divisions here are in \(K\), and \(z\) belongs to the localized DVR; odd \(m\) forces even \(h\) from the valuation equality. In particular \(z^2-\Delta\) has valuation at least \(e\), with the full original precision. Every localized residue modulo \(\pi^e\) has a representative in \(R\) (its denominator is coprime to \(\pi\)); the Chinese remainder theorem gives the square version. If \(a\) is a unit there is nothing to prove.

Now \((2W-uI)^2\equiv(u^2+4v)I\bmod 4q\). Apply the square version with \(a=4q\), obtaining a scalar \(z\) modulo \(4q\), lifted to \(R\). It must satisfy \(2\mid(z-u)\). Indeed at any prime dividing \(2\), if \(w(z-u)<w(2)\), the identity \(z+u=(z-u)+2u\) gives \(w(z+u)=w(z-u)\). This contradicts \(w(z^2-u^2)\ge2w(2)\), which follows from \(z^2\equiv u^2+4v\bmod4q\). Therefore \(c=(z+u)/2\) belongs to \(R\), and \(4 f(c)=z^2-u^2-4v\) shows \(q\mid f(c)\). The valuation argument does not assume that \(2\) has only one prime divisor or that it is unramified.

In characteristic two no division is needed. For square matrices over a commutative ring of characteristic two, \(\operatorname{tr}(W^2)=(\operatorname{tr}W)^2\) (off-diagonal terms pair and cancel). The odd size gives \(\operatorname{tr} I=1\). Taking the trace of \(f(W)\bmod q\) shows that \(c=\operatorname{tr}W\) is a scalar root. This completes the lemma in all characteristics.

## 3. The quadratic criterion and witnesses

Assume first that \(f\) is irreducible over \(K\). Applying (3) after extension to \(K\), the spaces carrying \(X\) and \(Y\) are modules over the degree-two field \(K[T]/(f)\), so \(r,s\) are even (including the zero-dimensional cases). For any cut after an odd index \(j<r\), decompose \(X\) into a \(j\)-by-\(j\) leading block \(X_{11}\) and complementary blocks. Equation \(XD=DZ\) gives
\[
 X_{ij}d_j=d_iZ_{ij}
\]
for scalar indices, so every entry in the entire lower-left block across the cut is divisible by \(q_j=d_{j+1}/d_j\). To see this without changing notation for the cut: if a row index \(i>j\) and column index \(t\le j\), then \(d_i/d_t\) is a multiple of \(q_j\), and \(X_{it}=(d_i/d_t)Z_{it}\). In \(f(X)=0\), the leading block is \(f(X_{11})+X_{12}X_{21}=0\). It follows that \(f(X_{11})\equiv0\bmod q_j\) in odd dimension \(j\). The scalar-root lemma proves necessity.

For sufficiency, group the Smith factors into adjacent pairs, taking \(d=d_j\), \(q=d_{j+1}/d_j\) with \(j\) odd. Choose \(c\in R\) with \(f(c)\equiv0\bmod q\). In the two-dimensional upper and lower portions of this pair take
\[
 X=\begin{pmatrix}c&1\\ v+uc-c^2&u-c\end{pmatrix},\quad
 Z=\begin{pmatrix}c&q\\ (v+uc-c^2)/q&u-c\end{pmatrix},\quad
 C=\begin{pmatrix}0&0\\d&0\end{pmatrix}.                                     \tag{4}
\]
The lower-left entry of \(Z\) is integral by the congruence. Here \(XD=DZ\) for \(D=\operatorname{diag}(d,dq)\), and \(f(X)=f(Z)=0\) by trace and determinant or direct multiplication. In fact \((X-uI)C+CZ=\operatorname{diag}(d,dq)\): the entry in the bottom-left cancels exactly, rather than merely vanishing modulo \(q\). This works for square or nonsquare discriminants and all characteristics. On the \(s\) free positions use \(s/2\) companion matrices for \(f\), with \(P=Q=0\) for these pairs. To choose a single scalar root simultaneously modulo all \(q_j\), choose for each prime appearing in their least common multiple a root modulo the highest power, supplied by one \(q_j\). CRT combines these residues into a common scalar for (4). The converse is immediate, so no extra compatibility between overlapping congruences is needed.

Next let \(f=(T-a)(T-b)\), allowing \(a=b\). Formula (4) can always pair Smith chains, using \(c=a\). Free directions not otherwise used may carry the scalar \(a\). For an odd leftover chain of weight \(d\) with one free direction available, take a three-dimensional block in (1) with \(X=Z=a\), \(Y=b\), \(P=1\), \(Q=d\), \(C=0\). Because \(a+b=u\), (3) holds. If \(s=0\), \(r\) odd and \(a-b\) is a nonzero divisor of \(d_r\), pair the first \(r-1\) chains and take for the last \(X=Z=a\), \(C=d_r/(a-b)\). Its equation in (3) holds since \(2a-u=a-b\). These formulas give all the promised existence cases, including \(N=0\).

It remains to prove the obstruction for \(s=0\) and \(r\) odd in the split case. Treat \(D\) as invertible over \(K\); put \(E=CD^{-1}\). The last equation in (3) and \(ZD^{-1}=D^{-1}X\) give
\[
 (X-uI)E+EX=I.                                                               \tag{5}
\]
If \(a=b\), put \(T=X-aI\) so that \(T^2=0\). Equation (5) becomes \(TE+ET=I\). For \(w\in\ker T\), it implies \(w=TEw\), hence \(\ker T=\operatorname{im}T\), forcing even \(r\).

If \(a\ne b\), use the decomposition of \(K^r\) into the eigenspaces for \(X\) with eigenvalues \(a,b\); one space can be zero. Since \(r\) is odd, one is strictly larger. Its diagonal block of \(E\) is a scalar matrix, with scalar \(1/(a-b)\) or \(-1/(a-b)\), by (5). In the larger space there is a nonzero vector killed by the off-diagonal block from it to the smaller space (dimension alone). Thus that scalar is an eigenvalue of \(E\) over \(K\). The matrix \(d_r E\) has entries in \(R\), since \(D^{-1}d_r\) does. Its eigenvalue \(\pm d_r/(a-b)\) is integral over \(R\) and lies in \(K\), hence belongs to \(R\). This is exactly \(a-b\mid d_r\). The argument is unchanged in characteristic two: the two displayed scalars agree in that characteristic, but the strict dimension comparison still holds. This proves Theorem A.

For \(R=\mathbb Z\), the normal form (1) and its unimodular basis change can be computed in polynomial bit time by Smith normal form algorithms. Explicitly, the column and row changes from an initial Smith form give bases of \(\ker N\), \(R^n/\ker N\), and \(U\); taking the primitive complement to \(U\) inside \(\ker N\) reduces to another Smith computation on the coordinates in the kernel. One may then use the original injection's Smith factors, or diagonalize the restricted map again. Dimensions and bit sizes of these finitely many computations remain polynomial. Split roots are found by integer discriminant testing, and the single least common multiple is computed by gcd operations. Given an integer scalar congruence witness, take it in the standard residue range; (4) and the conjugation back to the original basis then have polynomial bit length and cost. Conversely already \(r=2,s=0,d_1=1,d_2=q\) realizes the scalar monic quadratic congruence modulo any positive integer \(q\) as a special matrix existence problem (in the split case the congruence is always soluble). This is an exact scalar-congruence equivalence, not a claim of a polynomial-time algorithm for solving unprovided general composite-modulus congruences.

## 4. Arbitrary nilpotent powers: explicit integral lift

If \(B^k=N\) over \(K\), then \(B^{2k}=0\). A Jordan chain for \(B\) of length at most \(k\) contributes only one-dimensional zero blocks to \(N\). A chain of length \(k+h\) for \(1\le h\le k\) contributes \(h\) two-dimensional chains and \(k-h\) one-dimensional zero blocks, by splitting successive indices according to their residue modulo \(k\). If there are \(t\) contributing nontrivial chains of this second kind, then \(r\le kt\) and \(s\ge kt-r\), giving the stated necessary inequality. This part is the square-zero case of the known criterion over fields.

Conversely partition the list of \(r\) Smith weights into successive groups of size \(k\), with a final group of size \(h<k\) only if necessary. On a group of \(h\) weights \(\delta_1\mid\cdots\mid\delta_h\) with \(1\le h\le k\), make a chain \(e_1,\ldots,e_{k+h}\) for \(B\), where
\[
 B(e_1)=0,\qquad B(e_{j+1})=w_j e_j .
\]
Start with all \(w_j=1\). Change \(w_h\) to \(\delta_1\) and \(w_{k+i}\) to \(\delta_{i+1}/\delta_i\) for \(1\le i<h\). These index sets are disjoint, and every \(k\)-window from \(j=i\) through \(i+k-1\) for \(1\le i\le h\) contains \(h\) and exactly the adjusted positions \(k+1,\ldots,k+i-1\). Therefore \(B^k(e_{k+i})=\delta_i e_i\) and all earlier \(e_j\) are killed by \(B^k\). A coordinate permutation puts this power into the block (1) with \(h\) chains and \(k-h\) free directions. In full groups the required number of free directions is zero; the last group uses \(k-h\). Any remaining directions carry \(B=0\). This is a witness over the PID for the entire input, proving Theorem B. When \(r=0\) simply take \(B=0\); no assumption that \(k<n\) is needed. Over \(\mathbb Z\) the same polynomial-bit normal form and weight quotient operations are sufficient even for binary \(k\), because every explicit chain in a yes-instance uses at most \(n\) positions.

## 5. The local-global boundary

### 5.1. Why the quadratic criterion glues

The local-to-global statement for a PID holds with solvability over \(K\) and over all completed local DVRs. Indeed in the split case the needed divisibility is equivalent to its local counterparts (and the repeated-root obstruction is field-valued). If \(f\) is irreducible globally, a \(K\)-solution gives even \(r,s\). For each prime \(\pi\) dividing a gap \(q_j\), apply the odd leading-block argument and scalar-root lemma to a solution over the completed DVR at \(\pi\). That argument works regardless of whether \(f\) splits there. It gives a scalar root modulo the full power of \(\pi\) in \(q_j\). The residue ring modulo that power is the same as for the localization and for \(R\); CRT over \(R\) gives the required gap conditions. Theorem A then supplies a global solution. If \(R\) is a field, the fraction field is \(R\) itself and there are no finite conditions.

For \(\mathbb Z\) the fraction-field requirement is automatic if every \(\mathbb Z_p\) has a solution. In the globally split case Theorem A over \(\mathbb Q\) (no nonunit divisors) shows that only the repeated-root odd-rank/no-free-direction obstruction is possible, and that obstruction already holds over every \(\mathbb Q_p\). In the globally irreducible case \(\Delta=u^2+4v\ne0\) is a nonsquare integer. If some prime has odd valuation on \(\Delta\), it remains nonsquare there. Otherwise \(\Delta=-w^2\) for a nonzero integer \(w\); it is still nonsquare in \(\mathbb Q_3\) because \(-1\) is a nonsquare unit there. Thus \(f\) stays irreducible at some finite place, where a local solution forces the two even dimensions. This suffices in Theorem A over \(\mathbb Q\). Over \(\mathbb Z\), one can equivalently test the existence of solutions modulo every positive integer: for a fixed \(p\), nonempty solution sets at all \(p^e\) form a finitely branching tree of compatible residues with arbitrarily deep nodes, and hence an infinite branch giving a \(\mathbb Z_p\)-solution.

### 5.2. Sharp failure for every higher shifted power

Fix \(k\ge3\), put \(q=k-1\), and use the square-zero \(N\) in (1) with \(r=k,s=0,D=\operatorname{diag}(1,q,\ldots,q^{k-1})\). Over \(\mathbb Q\), or over \(\mathbb Z_p\) if \(p\nmid k\), the root is \(I+N/k\). If \(p\mid k\), all Smith weights \(q^i\) are units in \(\mathbb Z_p\). By an invertible coordinate scaling \(I+N\) is similar there to the direct sum of \(k\) copies of \(V=I_2+J_2(0)\). On these copies use the block cyclic operator
\[
 (v_1,\ldots,v_k)\longmapsto (Vv_k,v_1,\ldots,v_{k-1}).
\]
Its \(k\)-th power has \(V\) in every block. This operator has determinant one because the block shift permutes two coordinate families in \(k\)-cycles and \(\det V=1\). Also \(\det(I+N/k)=1\). This gives the claimed local witnesses; they can even be defined in the corresponding localizations.

Suppose instead that \(B\) is integral. It commutes with \(N\) and in (2) now has just the two end blocks, so \(X^k=Z^k=I\). For every prime \(p\mid q\), the strict lower entries of \(X\) vanish modulo \(p\) by \(XD=DZ\), so its characteristic polynomial splits into linear factors modulo \(p\). Over \(\mathbb Q\) the characteristic polynomial of \(X\) is a product of cyclotomic polynomials \(\Phi_d\) with \(d\mid k\), since the minimal polynomial divides the squarefree \(T^k-1\). The equality of these monic integer polynomials can be reduced modulo any such prime.

For any \(d\mid k\) with \(d>2\), there is some prime \(p\mid q\) not congruent to \(1\bmod d\): otherwise \(q\) would itself be \(1\bmod d\), but \(q\equiv-1\bmod d\). Here \(p\nmid k\) and \(\Phi_d\bmod p\) has no root in \(\mathbb F_p\). Indeed \(T^k-1\) is separable in that characteristic; its factorization as the product of the reductions of the \(\Phi_e\), \(e\mid k\), shows that a \(\Phi_d\) root must have multiplicative order \(d\). This is impossible in \(\mathbb F_p^\times\) when \(d\nmid p-1\). Thus \(\Phi_d\) cannot occur in the characteristic polynomial of \(X\). This eliminates all orders other than \(1,2\), or just \(1\) if \(k\) is odd. Therefore \(X^g=Z^g=I\) with \(g=\gcd(k,2)\) (use also the squarefreeness of the minimal polynomial and the conjugacy \(Z=D^{-1}XD\) over \(\mathbb Q\)). Then \(B^g=I+L\) with integral \(L\) supported only in the upper-right block and \(L^2=0\). It follows that \(N=(k/g)L\), contradicting the entry \(1\) of \(N\) because \(k/g>1\).

The obstruction compares different locally chosen rational spectral factors, not a failure of CRT for a prescribed scalar congruence. In particular it does not contradict Theorem B (unshifted nilpotent power) or claim that local roots for a fixed rational conjugacy type fail to descend.
