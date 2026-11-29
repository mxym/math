# The remaining affine-direction case for an eight-variable cubic APN permutation

**Scope.** This is a continuation of [the divided-square plane theorem](cubic-divided-square-plane.md). It excludes two or more common radical directions, gives an exact algebraic reformulation when one remains, and identifies an explicit obstruction to extending the first result using only the highest-degree filters. It is not a solution of the cubic existence question. The objects are abstract finite-field functions, not any deployed or externally supplied construction.

## 1. At most one common radical direction

Let \(V=W=\mathbb F_2^8\). For a degree-at-most-three map \(F:V\to W\), denote by \(T:W^*\to\Lambda^3 V^*\) its linear family of top forms, and by
\[
R=\{a\in V:\iota_a(T\lambda)=0\ \text{for all }\lambda\}
\]
their common radical. Equivalently \(D_aF\) is affine for precisely the directions in \(R\).

**Theorem 1.** If \(F\) is an APN permutation, then \(\dim R\le1\). If \(R=\langle a\rangle\), let \(\lambda_0\) be the unique nonzero character with \(D_a(\lambda_0 F)\) constant. Then that constant is one and \(M(\lambda_0F)\ge576\). Consequently at least 88 components have \(M=192\), rather than 85. If \(G(T\lambda_0)=0\), at least 90 do.

**Proof.** Suppose \(L\subset R\) is two-dimensional. All top forms descend to the six-dimensional quotient \(V/L\), so all nonzero divided squares are multiples of its volume, and all nonzero \(G(T\lambda)\) equal the same bivector with plane \(L\). Their nonzero label set is the support of a Boolean polynomial \(q(\lambda)=\gamma_2(T\lambda)\) of degree at most two, with \(q(0)=0\). The divided-square theorem gives at least 85 such labels, since every balanced component with minimum cost 192 is among them. The second difference in \(L\) has linear image zero and must avoid zero, so its constant value is a nonzero vector; the same theorem forces the entire support of \(q\) into that vector's annihilating hyperplane. After making this hyperplane \(x_1=0\), \(q=(1+x_1)h(x_2,\ldots,x_8)\) with \(h\) of degree at most one. Since \(h(0)=0\), the support has at most 64 points, a contradiction.

If \(a\in R\setminus0\), the affine derivative \(D_aF\) has linear rank seven by APN, has kernel direction \(a\), and its range is an affine hyperplane not containing zero because \(F\) is injective. The unique nonzero normal \(\lambda_0\) therefore has constant derivative one. In adapted coordinates its scalar component is \(f(x,t)=h(x)+t\), with \(h\) of degree at most three in seven variables. Set \(w(u)=W_h(u)/8\). The numerical expansion of the preceding note shows these are integers, and the parity \(w\bmod2\) is affine in \(u\): in the expansion in frequency coordinates, the term on \(I\) has factor \(2^{|I|}\) times a sign sum on \(7-|I|\) variables, divisible by \(2^{\lceil(7-|I|)/3\rceil}\); the product is a multiple of sixteen when \(|I|\ge2\). Hence the number \(N_{\rm odd}\) of odd \(w\)'s is \(0,64\), or 128. The eight-variable Walsh values of \(f\) are zero on one half and \(2W_h\) on the other, so \(M(f)=\sum w^4-256\) and \(\sum w^2=256\). The fourth-moment inequality from the preceding note gives \(\sum w^4\ge1024-3N_{\rm odd}\), enough for \(N_{\rm odd}=0,64\). If all 128 are odd, then \(w^4-1\ge10(w^2-1)\), giving 1408 instead. The lower bound \(M\ge576\) follows. The parity form for \(f\) is the product of its \(t\)-frequency with \(w\bmod2\), so it has polar rank zero precisely in the two constant cases; both then give \(M\ge768\). In the APN moment budget, a component with \(M\ge576\) or \(M\ge768\) exceeds the other non-minimum baseline 288 by at least 288 or 480, respectively. Dividing these excesses by the gap 96 gives the additional three or five minimum components. \(\square\)

## 2. The exact condition for a prescribed pair of permutations

A complete map in the following elementary sense is a map \(P:X\to X\) on \(X=\mathbb F_2^m\) such that both \(P\) and \(P+\mathrm{id}\) are permutations. No hypothesis about its other properties is included.

**Theorem 2.** For any dimension \(m+1\ge3\), an APN permutation with a specified nonzero affine derivative is affine-equivalent, with that direction as its last basis direction, to
\[
F_{P,h}(x,t)=(P(x)+(t+h(x))x,\ t+h(x))
\tag{1}
\]
for a complete map \(P\) and a Boolean function \(h\). For a fixed \(P\) define the critical affine two-flats in \(X\) by
\[
\mathcal C(P)=\{B:\ \sum_{x\in B}P(x)\in\mathrm{dir}(B)\}.
\tag{2}
\]
Then \(F_{P,h}\) is APN if and only if \(\sum_{x\in B}h(x)=1\) on every \(B\in\mathcal C(P)\). Every nonzero \(b\in X\) belongs to the direction of at least one critical flat.

**Proof.** The affine derivative has linear rank \(m\) and takes values in a coset of its image not containing zero. Linear output coordinates can therefore normalize it to \((x,1)\). Writing a map with that derivative as \((G(x)+tx,h(x)+t)\) and fixing its last output \(s=t+h(x)\) makes it a permutation exactly when \(P=G+hx\) and \(P+\mathrm{id}\) are both permutations. This proves the normalization and the converse permutation property.

A two-flat whose projection to \(X\) has dimension one contains the last input direction; its output sum has first component equal to the nonzero projected direction. Every other two-flat is the graph of an affine \(t(x)\) on a base two-flat \(B\). The last output sum is \(\sum_B h\). If this is zero, \(h|_B\) is affine, and \(\sum_B (t(x)+h(x))x\) ranges over exactly \(\mathrm{dir}(B)\) as \(t\) runs over affine maps on \(B\). Indeed the two slope bits give the two generators in opposite order. Thus a zero output sum is possible exactly on the flats in (2) of parity zero. The APN condition is exactly absence of zero sums over distinct four-point two-flats.

Finally, for fixed \(b\ne0\) the map \(x\bmod\langle b\rangle\mapsto D_bP(x)\bmod\langle b\rangle\) omits zero: \(D_bP\ne0,b\) by the two permutation properties. Equal domain and codomain size forces a collision. The two distinct cosets giving that collision form a critical two-flat with direction containing \(b\). \(\square\)

**Theorem 3 (degree three and the exact completion count).** Let \(m\ge4\) and fix a complete map \(P\). A lift (1) of degree at most three requires \(\deg P\le4\) and a unique cubic form \(H\in\Lambda^3 X^*\) satisfying
\[
(P_j)_4=x_j\wedge H\quad \text{for every coordinate }j .
\tag{3}
\]
These conditions are sufficient for the degree cap with any \(h\) having cubic part \(H\) and no higher terms. In dimension eight, a cubic APN-permutation lift must moreover have \(H\ne0\) (it cannot have a quadratic component).

Fix a degree-at-most-three representative \(h_0\) of \(H\). For each two-plane \(U=\langle b,c\rangle\subset X\), let its exterior label be \(e_U=b\wedge c\in\Lambda^2X\); the label is independent of the ordered basis over \(\mathbb F_2\). The remaining APN-completion problem is exactly this:

1. On the critical flats parallel to \(U\), the value \(\varepsilon_U=D_bD_ch_0(x)\) must be constant (no condition if there are none).
2. There must be a linear functional \(\beta:\Lambda^2X\to\mathbb F_2\) satisfying \(\beta(e_U)=1+\varepsilon_U\) for all active directions, those with at least one critical flat.

If there is a solution, and the active labels have linear span rank \(r\), the number of lifts (1) for this fixed \(P\) of degree at most three is exactly
\[
2^{\,\binom m2-r+m+1}.
\tag{4}
\]
These are actual maps in fixed coordinates, counted before any equivalence.

All the critical flats of a single direction can be checked by two affine linear systems, rather than listing them. In \(X/U\), set \(G_0=P+xh_0\), \(L(x)=D_bD_cG_0(x)\bmod U\) and \(\ell(x)=D_bD_ch_0(x)\); both \(L,\ell\) are affine. For each \(e\in\mathbb F_2\) the system
\[
\ell(x)=e,\qquad L(x)+e x=0
\tag{5}
\]
gives exactly those critical flats of that direction with parity \(e\) for \(h_0\). If both systems are solvable, condition 1 fails. If only one is solvable, its \(e\) gives \(\varepsilon_U\). Thus the obstruction separates into a local two-branch condition and global linear compatibility of the surviving directions. It is a characterization for fixed \(P\), not a method for finding the requisite complete map.

**Proof.** The degree cap for \(F_{P,h}\) first implies \(\deg h\le3\), and its first block then gives the degree-four cancellations (3) by polarized square-free multiplication. Conversely those cancellations remove all degree-four terms. Uniqueness of \(H\) follows because a nonzero three-monomial has an index outside it when \(m\ge4\), so wedging it with every coordinate cannot kill it. Write \(h=h_0+q+\ell_0\) with \(q\) the homogeneous quadratic correction and \(\ell_0\) arbitrary affine. Its quadratic alternating coefficient \(\beta\) adds exactly \(\beta(e_U)\) to every two-flat sum in direction \(U\), independently of base point. This proves conditions 1 and 2 using Theorem 2. The linear system for \(\beta\) has exactly \(2^{\binom m2-r}\) solutions if it is consistent; affine \(\ell_0\) gives the remaining factor and different last outputs give distinct lifts. Finally
\[
D_bD_c(x h_0(x))\bmod U=x\,D_bD_c h_0(x)\bmod U
\]
by replacing each of the four points by the same \(x\bmod U\). Substituting into (2) gives (5), and all maps in (5) are well defined on \(X/U\). The exclusion \(H=0\) in dimension eight uses the known nonexistence of quadratic components in even-dimensional APN permutations. \(\square\)

## 3. A top-level barrier with one common radical

The highest-degree conditions in the preceding work do not by themselves exclude \(\dim R=1\). Here is a fixed eight-dimensional cubic top with one-dimensional common radical, no lower-degree component, 120 eligible rank-two labels, and compatibility with all plane-span and Walsh-divisibility tests. It is not asserted to be the top of an APN permutation, or even to have a permutational completion.

Split the input into \((x,t)\) with \(x\in X=\mathbb F_2^7\). Write \(E^*=\langle x_1,x_2,x_3\rangle\) and \(S^*=\langle x_4,x_5,x_6,x_7\rangle\), where \(S\) is the corresponding coordinate four-space; let \(J\) interchange coordinates 4 with 5 and 6 with 7. For output label \(\lambda=(y_1,\ldots,y_7,z)\), set
\[
T\lambda
=y_1 x_1\wedge x_2\wedge x_3
 +\iota_{Jy_S}(x_4\wedge x_5\wedge x_6\wedge x_7)
 +x_1\wedge(y_2 x_4\wedge x_5+y_3x_4\wedge x_6+z x_4\wedge x_7).
\tag{6}
\]
The three groups of monomials have disjoint types and give an injective \(T\). The first group forces a common radical vector to have first three coordinates zero; contraction of the four independent three-forms on \(S\) then forces the other four \(x\)-coordinates to vanish. Let \(a\) denote the \(t\)-direction.

Only the product of the first and second groups contributes to \(\gamma_2(T\lambda)\): all terms within the second group live on a four-space, within the third they share \(x_1\), and every other cross product either shares \(x_1\) or has degree five on \(S\). Thus \(G(T\lambda)=a\wedge(y_1 Jy_S)\). There are \(15\cdot8=120\) rank-two labels. In each associated plane with \(b=Jy_S\), contraction by \(a\) is zero; contraction by \(b\) kills the first two groups, and the third has an \(x_1\) factor left, so has rank at most two. The labels satisfy the eligible contraction patterns, and any fixed nonzero \(b\) implies \(y\cdot b=0\), so the span obstruction holds (here \(I_L=0\)). Finally add the affine derivative with value \((x,1)\), i.e. add \(t(x,1)\) to a cubic representative of (6). The term \(J(T\lambda)\) from the preceding note is zero, since all cubics miss the \(t\) coordinate; the remaining residue obstruction is the quadratic pairing of \(t(y\cdot x)\) with \(a\wedge(y_1 Jy_S)\), also zero. Thus all Walsh coefficients have the necessary divisibility. Lower-degree balance and the critical-flat balances remain nontrivial.

## 4. Prior scope and verification

* [Beierle–Leander–Perrin, *Trims and extensions of quadratic APN functions*, §§3.1–3.2 and Theorem 1](https://link.springer.com/article/10.1007/s10623-022-01024-4) give the standard affine-in-the-new-variable extension form, then use the ortho-derivative in the quadratic setting. The normal form (1) instead incorporates bijectivity by fixing a pair of permutations after exchanging the last input/output fibers. It retains a cubic companion and a quartic top restriction on \(P\).
* [Gillot–Langevin, *Observation of known APNs*, §6](https://arxiv.org/html/2601.11247v1) give the general linear parity test on zero-sum two-flats when extending a fixed output projection by a Boolean component. The parity mechanism is not claimed new. Here the fixed object is the complete map \(P\), not a projection of \(F\), and the specific projected condition in (2), the shared quartic top, the two-branch reduction and the dimension of the normalized lifts all use the presence of an affine derivative.
* [Calderini–Sala–Villa (2017), Corollary 3.4](https://arxiv.org/abs/1511.08101) excludes quadratic components in even-dimensional APN permutations. [Musukwa et al. (2024), Theorem 51 and §5](https://link.springer.com/content/pdf/10.1007/s00009-024-02660-x.pdf) give the constant-derivative restriction and component costs in dimension eight. Here Theorem 1 uses simultaneous divided-square planes, not a running enumeration of scalar classes.

The companion synthetic checks cover exact parity versus two-flat injectivity and the completion multiplicities in small dimensions, a fully prescribed quartic complete map with a nonzero cubic top, and all labels of the finite top-level barrier. They serve as checks on the identities, not as general proofs.
