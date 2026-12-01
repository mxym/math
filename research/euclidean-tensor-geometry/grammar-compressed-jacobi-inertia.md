# Exact inertia of grammar-compressed unit-edge Jacobi chains

We give a deterministic polynomial-bit-time method to compute inertia for an open Jacobi chain whose diagonal is specified by a concatenation grammar. The matrix order may be exponential in the written input. The method uses determinant signs without writing the determinants or the eigenvalues.

## Statement

Let \(W=(a_1,\ldots,a_N)\) be a finite word of signed binary integers represented by an acyclic concatenation grammar (a string straight-line program, abbreviated SLP). Each rule writes a binary integer terminal or concatenates two earlier words; an empty word is also permitted. Let \(J(W)\) be the real symmetric tridiagonal matrix with this diagonal and every immediate off-diagonal entry equal to \(1\). Given any binary integer \(E\), the three inertia counts of \(J(W)-EI\) are deterministically computable in bit time polynomial in the full written grammar and the bit length of \(E\). The same holds when immediate off-diagonal entries are allowed signs \(\pm1\), since diagonal sign changes remove them. This statement concerns unit-magnitude edges and integer thresholds only.

In particular, fix a base \(b\) and a digit automaton with integer output. The exact three counts for the open-chain matrix whose diagonal is the first \(N\) outputs of the automatic sequence, compared with any fixed integer \(E\), are polynomial in \(\log(N+1)\) given only binary \(N\). This is an individual input invariant, not an infinite-volume limit or a formula for an underlying period. There is no assertion for noninteger thresholds, arbitrary tridiagonal edge magnitudes, arbitrary sparse matrices, or prime data of the integer \(N\).

## 1. Exact determinant signs from a compressed modular normal form

Subtract \(E\) from every terminal, so it suffices to work at zero. Write \(D(W)=\det J(W)\), with \(D(\varnothing)=1\). Set
\[
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
R=ST=\begin{pmatrix}0&-1\\1&1\end{pmatrix},\quad
A(a)=T^aS=\begin{pmatrix}a&-1\\1&0\end{pmatrix}.
\]
The elementary continuant recurrence with initial values \(1,0\) gives
\[
D(W)=(A(a_N)\cdots A(a_1))_{11}.
\]
The group product is in reverse word order, which just switches the order of each concatenation rule.

Use the classical presentation \(\operatorname{PSL}_2(\mathbb Z)=C_2*C_3\), with syllable alphabet \(s=\bar S,\ r=\bar R,\ r^2=\overline{R^2}\). Replace a terminal by a compressed word for \(\bar T^a s\) using \(O(1+\log(|a|+1))\) rules, since \(\bar T=sr\) and \(\bar T^{-1}=r^2s\). The projected product has a unique alternating reduced syllable form. This form can be found as a polynomial-size compressed word without expanding it. The relevant compression argument is as follows.

For each grammar concatenation of two reduced words \(U,V\), find the longest prefix of \(V\) matching a prefix of \(U^{-1}\), where inversion reverses the word and inverts each syllable. Delete the matched suffix of \(U\) and prefix of \(V\). If the remaining two boundary syllables are in different factors, no further change is needed. If they lie in the same factor and both exist, maximality of the deletion ensures their product is nonidentity. Replace the two syllables by that product; the adjacent syllables, if any, belong to the other factor. This gives the reduced concatenation. The compressed longest common prefix and cut operations are polynomial time by the Plandowski / Gąsieniec–Karpiński–Plandowski–Rytter and Hagenah results. For an explicit size bound retain the intermediate reduced forms in one composition system, in which cutting an already represented word is a rule with binary positions. Inverse versions use reversed concatenations and reflected cuts. Each concatenation introduces only a constant number of rules and cuts, not a copied materialized SLP. For each equality or LCP query the current composition system can be converted to an equivalent SLP in polynomial time, without replacing the retained representation by its converted copy. All cut positions have polynomial bit length because word lengths are at most exponential in the grammar with terminals expanded by the binary-power rules. This is the finite-factor case of the construction of Lohrey–Schleimer, §4.2.

The alternating word now gives signs of matrix entries, rather than just a group equality test. Choose its lift using the matrices \(S,R,R^2\) at the written syllables. After removing an optional leading \(R\) or \(R^2\) and an optional final \(S\), the middle is a product of \(j\) pairs \(SR\) or \(SR^2\). Directly,
\[
SR=-T,\qquad SR^2=-\begin{pmatrix}1&0\\1&1\end{pmatrix}.
\]
Apart from \((-1)^j\), the middle is a product \(B\) of the upper and lower nonnegative unit shears. Its two diagonal entries are positive; \(B_{12}\) is positive exactly when an upper shear occurred, and \(B_{21}\) exactly when a lower shear occurred. These claims follow immediately from multiplication by either shear and nonnegativity. Thus only presence indicators, not the magnitude of the product, are needed. Multiplication on the left by the optional \(R\) or \(R^2\) does not involve sign cancellation, because every row of either matrix has its nonzero entries of a single sign. Multiplication on the right by \(S\) is a signed permutation of columns. Hence all entry signs of the chosen lift follow from the two boundary syllables, the occurrences of \(r,r^2\) in the middle, and the parity of \(j\). These are available by length/access/count arithmetic on the compressed word.

It remains to distinguish the true matrix from the negative of this lift. The character
\[
\chi:\operatorname{SL}_2(\mathbb Z)\longrightarrow\mathbb Z/12,\qquad
\chi(S)=-3,\quad\chi(R)=-2
\]
has \(\chi(T)=1\) and \(\chi(-I)=6\). For completeness, the displayed character follows from the projective presentation alone: a word in \(S,R\) mapping to the identity in the projective group is a product of conjugates of \(S^2,R^3\) and their inverses in the free group; these both lift to \(-I\) and each has additive weight 6 mod 12. Thus a word evaluating to \(I\) in \(\operatorname{SL}_2(\mathbb Z)\) has weight 0, so the proposed map descends. The true matrix has character \(\sum_i(a_i-3)\bmod12\), found by terminal sums in the original grammar. The chosen lift has character \(-3\,\#s-2\,\#r-4\,\#r^2\) over the syllables in the reduced compressed word. These differ by 0 or 6, which gives the missing overall sign. This also applies to the identity projective word. The lift sign cannot be ignored: diagonals \((0,0)\) give transfer product \(S^2=-I\), which projects to the identity but has determinant entry \(-1\), not \(+1\). Zero entries are identified by the same sign calculation. In particular \(\operatorname{sgn} D(W)\) is obtained in bit-polynomial time.

## 2. Gluing two blocks without evaluating any determinant magnitude

Use \(\mathcal I(A)=(n_+(A),n_0(A),n_-(A))\). Let nonempty path blocks \(A=J(U)\), \(B=J(V)\) be joined by a single edge of weight 1, yielding \(M=J(UV)\). Write \(A^-\) for \(A\) with its last row and column removed, and \(B^+\) for \(B\) with its first row and column removed. Denote the last coordinate vector of \(A\) by \(u\), and the first of \(B\) by \(v\). Thus the off-diagonal block in \(M\) is \(uv^\top\). Denote the contribution of a single scalar of sign \(\epsilon\in\{-1,0,1\}\) by \(e_\epsilon\): one in the corresponding negative, zero, or positive slot of the inertia tuple.

**Both blocks invertible.** Put \(\alpha=u^\top A^{-1}u=D(U^-)/D(U)\), \(\beta=v^\top B^{-1}v=D(V^+)/D(V)\). Eliminating the \(A\) block gives \(A\oplus(B-\alpha vv^\top)\) up to congruence. If \(\alpha=0\), the inertias add. Otherwise applying Schur complement to the matrix
\[
\begin{pmatrix} B & v\\ v^\top & 1/\alpha\end{pmatrix}
\]
in the two orders yields
\[
\mathcal I(M)=\mathcal I(A)+\mathcal I(B)
+e_{\operatorname{sgn}(1/\alpha-\beta)}-e_{\operatorname{sgn}\alpha}.
\]
The sign of \(\alpha\) is read from the determinant of \(A^-\) and that of \(A\); the other sign is the sign of
\[
1/\alpha-\beta=\frac{\det M}{\alpha\,\det A\,\det B}.
\]
This identity, including equality to zero, follows from the determinant lemma for the rank-one correction. Since only determinant signs and inertia counts are used, no inverse entry is actually evaluated as a rational number.

**A singular block.** For an unreduced path tridiagonal matrix, each zero eigenvector is fixed by its first coordinate through the recurrence, and if that coordinate were zero the whole vector would be zero. The same holds at the last endpoint by reversal. Thus a singular \(A\) has nullity one and nonzero coupling of its nullvector with \(u\). Split off its kernel and eliminate the invertible complement by congruence. The null coordinate and the first coordinate of \(B\) form a block
\[
K=\begin{pmatrix}0&c\\c&h\end{pmatrix},
\qquad c\ne0,
\]
with one positive and one negative eigenvalue. They only couple to the rest of the matrix through the second coordinate of \(K\), and \((K^{-1})_{22}=0\). Consequently eliminating \(K\) leaves \(B^+\) unchanged. This gives
\[
\mathcal I(M)=\mathcal I(A)-e_0+e_1+e_{-1}+\mathcal I(B^+).
\]
This case works even if \(B\) is singular too. If \(A\) is invertible and \(B\) is singular, apply the reflected rule with \(A^-\). Empty blocks are treated by passing the nonempty block unchanged. The conventions are \(\det\varnothing=1\), \(\mathcal I(\varnothing)=(0,0,0)\).

## 3. Four endpoint states per nonterminal

Precompute generated lengths in binary and simplify any rules with empty child. For each nonterminal \(X\), store the determinant sign and inertia of \(X_{\ell,r}\) for \(\ell,r\in\{0,1\}\): delete the first symbol if \(\ell=1\) and the last if \(r=1\), with empty output if no symbols remain. For a nonempty binary production \(X=UV\) with both children nonempty,
\[
X_{\ell,r}=U_{\ell,0}\,V_{0,r}.
\]
These four variants themselves have a compact grammar of at most a constant number of extra rules per original rule. Apply §1 for each variant. To glue the displayed children by §2, the only extra endpoint data needed are those of \(U_{\ell,1}\), \(V_{1,r}\), which are already stored in earlier children. This remains correct when one child is initially a one-letter word and a deletion empties it. The base cases are the empty and one-letter words with exact scalar signs. Thus the dynamic calculation needs polynomially many calls to the determinant-sign procedure and arithmetic on inertia counts with \(O(\log(N+1))\) bits. The output consists of the three inertia counts.

For the stated automatic-prefix consequence, use a fixed automaton over digits \(0,\dots,b-1\) reading the usual expansions, with its start convention extended to harmless leading zeroes. For each state \(q\) and depth \(\ell\) form the block of outputs on all length-\(\ell\) continuations in lexicographic order by concatenating its \(b\) transition blocks of depth \(\ell-1\). For \(b^\ell\ge N\) with minimal \(\ell\), take the prefix of length \(N\) in the start-state block. The grammar has \(O(1+\log(N+1))\) rules for fixed automaton: prefix truncation keeps complete child blocks and recurses into at most one partial block per level, or may equivalently be described by a compressed cut. This shows that the finite-chain invariant is available directly from binary \(N\) in that fixed family.

## Closest tools and checks

- [Serre, *Trees*](https://doi.org/10.1007/978-3-642-61856-7), modular group normal form. [Lohrey–Schleimer, *Efficient computation in groups via compression*](https://doi.org/10.1007/978-3-540-74510-5_26), §4.2, Theorem 2 and its compressed reduced-word construction. [Schleimer, *Polynomial-time word problems*](https://sschleimer.warwick.ac.uk/Maths/2008polynomial-time.pdf), Theorems 2.9, 7.1, 8.1, gives compressed LCP, cut-system conversion, and equality. The compressed group machinery itself is classical; the entry-sign readout is an elementary consequence of the particular nonnegative shears and the lift character.
- [Haynsworth, *Determination of the inertia of a partitioned Hermitian matrix*](https://doi.org/10.1016/0024-3795(68)90050-5) for Schur-complement inertia. [Fernando, *Computation of exact inertia and inclusions of eigenvalues (singular values) of tridiagonal (bidiagonal) matrices*](https://doi.org/10.1016/j.laa.2006.09.008) treats explicitly supplied matrices. The assertion here is the combined compressed-input theorem, including singular joins and binary terminal values, not a new Schur-complement or group-normal-form theorem.
- Arithmetic cross-checks used all 97,656 words of length up to 7 over \(\{-2,-1,0,1,2\}\) for all four entry signs, plus all 561,525 nonempty splits against direct rational pivot inertia. The split checks include 3,866 both-singular joins and 13,888 joins with invertible blocks and singular result in the nonzero correction branch. Further 400 small acyclic grammar checks verified 32,000 stored endpoint variants, including 9,052 joins with a child emptied by deletion. These finite checks are separate from the proof.
