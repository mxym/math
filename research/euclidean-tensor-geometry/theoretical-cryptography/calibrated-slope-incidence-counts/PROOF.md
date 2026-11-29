# Arity of incidence counts with calibrated slopes

## 1. Model and statements

Let \(R\) be a finite commutative ring and \(W=R^d\). There are \(k\ge3\) known scalar slopes, \(\infty,a_0,\ldots,a_{k-2}\), with \(a_0=0,a_1=1\) and all differences \(a_i-a_j\) units when \(i\ne j\). There is one distinguished hidden slope, an operator \(T\in\operatorname{End}_R(W)\). In \(W\oplus W\) the corresponding labelled submodules are
\[
       U_\infty=0\oplus W,\qquad
       U_a=\{(x,ax):x\in W\},\qquad U_T=\{(x,Tx):x\in W\}.
\]
An arity-\(r\) test supplies finitely many pairs \((c,J)\), with \(c\in R^r\) and \(J\) one of these names. It returns the number of tuples \(v_1,\ldots,v_r\in(W\oplus W)^r\) such that \(\sum_i c_i v_i\in U_J\) for every supplied pair. The number of pairs is unbounded, the same scalar multiplies both coordinates, and the model supplies no target vectors, affine offsets, or direct operations with \(T\). The three labels \(0,\infty,1\) force any simultaneous labelled isomorphism to act by the same change of basis in both coordinates. The graph label thus encodes operator similarity, as in the classical four-subspace construction [BGP, Z].

Write
\[
     \kappa=k-2,\qquad D(r)=\left\lfloor\frac{\kappa r}{\kappa+1}\right\rfloor,
     \qquad r_b=b+\left\lceil b/\kappa\right\rceil.                 \tag{1}
\]
Thus \(D(r)\ge b\) if and only if \(r\ge r_b\). In particular more known slopes reduce the arity, but they are explicit resources of the test, not deductions from the unknown operator.

For the local assertions, let \(\mathcal O\) be a complete DVR with uniformizer \(\pi\), finite residue field \(\mathbf F_q\) and quotient \(R_L=\mathcal O/\pi^L\), \(L\ge1\). The known finite slopes have distinct residues (so \(k\le q+1\)). A monic degree-\(m\) polynomial \(F\in R_L[X]\) is **admissible** if its residual polynomial is irreducible and is none of \(X-\bar a_i\). On \(W=R_L[X]/F\) let \(T_F\) be multiplication by \(X\). The number \(I\) of admissible residual polynomials is \(q-(k-1)\) when \(m=1\), and the usual degree-\(m\) irreducible count otherwise. Assume \(I\ge1\). All the indicated submodules are pairwise complementary on these targets. For two admissible polynomials define
\[
 c_L(F,G)=\max\{0\le j\le L:F\equiv G\bmod\pi^j\}.
\]

**Theorem A (sharp entry and exact query plateau).** Every test of arity \(r<r_m\) is blind to the choice of \(F\). All tests throughout \(r_m\le r<r_{2m}\) are constant or have the form
\[
          F\longmapsto q^{m(s+\min(h,c_L(F,G)))}
              \qquad(s\ge0,\ 0\le h\le L)                     \tag{2}
\]
for a fixed admissible \(G\). Every full prefix \(q^{m c_L(F,G)}\) can already be tested at arity \(r_m\), so \(r_m\) is the exact least distinguishing arity whenever there are multiple targets. For **every** arity budget in the plateau, deterministic exact identification requires, in the worst case, exactly
\[
                    (I-1)+(L-1)(q^m-1)                       \tag{3}
\]
adaptive tests. Computation between queries is unrestricted. If there are at least three targets, the first arity admitting a test that is not a single capped prefix is \(r_{2m}\), except when \(I=1,L=2,\lceil2m/\kappa\rceil=1\). In that case it is \(r_{2m}+1=4\), and (2)–(3) still hold at \(r_{2m}=3\).

**Theorem B (finite-field completeness and exact profile arity).** Over \(R=\mathbf F_q\), consider arbitrary \(T\) with every \(T-a_iI\) invertible. Two targets of the same dimension have identical test values through arity \(r\) exactly when
\[
        \dim\ker f(T)^j
 \quad\text{agrees for every monic irreducible }f\ne X-a_i,\quad
                 j\ge1,\quad j\deg f\le D(r).                 \tag{4}
\]
Furthermore, take any nonempty list of monic nonconstant polynomials \(g_1\mid\cdots\mid g_t\), with no known linear factors, and put \(b=\sum_i\deg g_i\). The least arity of a single test realizing the profile \(\sum_i\dim\ker g_i(T)\), **up to an additive constant times \(\dim W\) in the log count** and uniformly over all finite-dimensional eligible \(T\), is
\[
                          b+\max\{t,\lceil b/\kappa\rceil\}.     \tag{5}
\]
In particular sufficiency in (4) holds even when the hidden operator is not semisimple.

**Theorem C (depth and complete-arity consequences).** For a direct sum of admissible companion blocks over \(R_L\), test values through arity \(r\) determine exactly the multiset of blocks of degree at most \(D(r)\), as polynomials modulo \(\pi^L\), together with the total rank of the remaining blocks. Over an arbitrary finite commutative coefficient ring, arity at most \(2d\) always suffices to characterize similarity of a rank-\(d\) operator using just the labels \(0,\infty,1,T\). This last statement is a completeness result and not an efficient-query claim.

## 2. The determinant bound from collisions of slopes

In a base field \(K\), view the scalar matrix of any test as a polynomial pencil in \(z\) with \(2r\) columns. A finite-slope row and an infinity row are respectively
\[
                 (-a c,c),\qquad(c,0);
\]
for a hidden row use \(a=z\). Given \(2r\) selected rows of a nonzero full determinant \(\Delta(z)\), let \(n\) count the hidden rows and \(n_i\) count the rows of each of the \(k\) known slopes. The hidden coefficient vectors must be independent, since any dependence among them would give a determinant identically zero. In particular \(n\le r\).

At a finite known slope \(a_i\), \(n+n_i\) of the rows lie in one \(r\)-dimensional subspace, so their rank deficiency is at least \(e_i=(n+n_i-r)_+\). A constant invertible row change at this specialization gives at least \(e_i\) rows divisible by \(z-a_i\), proving divisibility by \((z-a_i)^{e_i}\). At infinity the polynomial \(w^n\Delta(1/w)\) is the determinant with each reciprocated hidden row normalized by \(w\). At \(w=0\) these hidden rows are in the infinity subspace, giving a zero of order at least \(e_\infty=(n+n_\infty-r)_+\). Thus, after removing all actual finite known linear factors, the remaining polynomial \(H\) satisfies
\[
 \deg H\le n-\sum_{i} (n+n_i-r)_+\le D(r).                      \tag{6}
\]
In the sum the infinity slope is included. To verify the last inequality, put \(u=r-n\); since \(\sum_i n_i=r+u\), the right side before \(D(r)\) is at most
\[
    r-u-\max(0,r-(k-1)u)=\min(r-u,(k-2)u)
         \le \frac{(k-2)r}{k-1}.
\]
This proof uses zero multiplicities, not a derivative argument, and works in every characteristic. Over \(\mathcal O\), remove the finite known factors over its fraction field; the remaining \(H\) belongs to \(\mathcal O[z]\) because the removed factors are monic.

Two additional observations about (6) will be useful. Any square minor can be completed, up to its sign, by appending the standard rows for the omitted columns; these have the known slopes \(0,\infty\). Second, for a full \(2r\)-row pencil with nonzero determinant, the rank deficiency at any nonexceptional scalar is at most \(r-n\). Indeed set \(y=v-zu\), where \(u,v\) denote the original \(r\)-column groups. The \(n\) hidden rows are independent conditions on \(y\). At a scalar \(\lambda\) distinct from all finite known slopes, divide each finite known row by \(\lambda-a_i\), giving
\[
        c\cdot u+(\lambda-a_i)^{-1}c\cdot y,
\]
while infinity rows are \(c\cdot u\). The coefficient matrix in \(u\) of all known rows is constant and has rank \(r\), since otherwise a nonzero \(u\) with \(y=0\) is a generic kernel vector. Together with the \(n\) hidden constraints it gives rank at least \(r+n\) at every such \(\lambda\), including roots in the algebraic closure but not the base field. The degree bound and this bound on the number of deficient directions measure different resources. The former uses all known slopes, rather than reparametrizing only three of them.

## 3. A single companion block over the DVR quotient

Lift the coefficients of a test and \(F\) to \(\mathcal O\), keeping \(F\) monic of degree \(m\). With \(E=\mathcal O[X]/F\) and \(\beta=X\bmod F\), \(E\) is the ring of integers of an unramified extension of degree \(m\). For clarity, residual irreducibility and Gauss's lemma give the domain claim, and finiteness over \(\mathcal O\) and the fact that \(E/\pi E\) is a field give a unique maximal ideal \(\pi E\); a one-dimensional Noetherian local domain with principal maximal ideal is a DVR. Its residue has size \(q^m\). In particular every \(\beta-a_i\) is a unit there. Evaluating the pencil of §2 at \(\beta\) expresses the test on this block as a matrix over \(E/\pi^LE\) in \(2r\) scalar variables.

Add the \(2r\) rows \(\pi^L I_{2r}\) to the evaluated test over \(E\). They impose zero conditions modulo \(\pi^L\) and before evaluation they are of allowed types \(0,\infty\). The resulting row span has full rank. Its quotient in \(E^{2r}\) has length \(\sigma\), which is the minimum of the valuations of the \(2r\)-row minors. The kernel of the test over \(E/\pi^LE\) has size \(q^{m\sigma}\): after Smith diagonalization the exponents \(b_i\) satisfy \(0\le b_i\le L\) by the added rows, the kernel has size \(\prod_i q^{m b_i}\), and \(\sum_i b_i=\sigma\). In what follows ignore identically zero minors; a nonzero one is provided by the added rows.

For a nonzero such minor, remove the known factors as in (6). Its valuation at \(\beta\) is the valuation of \(H(\beta)\). For \(s=\min_i v_\pi([X^i]H)\), the reduction of \(\pi^{-s}H\) is nonzero. If its degree is \(<m\), it cannot vanish at the residue of \(\beta\); hence the valuation is exactly \(s\), independently of \(F\). At every \(r<r_m\), (6) forces this to happen for every nonzero minor. This proves the subcritical assertion of A, including all truncation depths and any number of equations.

Throughout \(r<r_{2m}\), the degree bound is \(D=D(r)<2m\). Thus the primitive reduction of \(H\) has at most one admissible degree-\(m\) irreducible factor and its multiplicity is one. If there is no such factor, the valuation is always \(s\). If it exists, write \(\overline{\pi^{-s}H}=\bar G\bar V\), with \(\bar G\) monic irreducible of degree \(m\) and \((\bar G,\bar V)=1\). Factor \(\pi^{-s}H=G V\), with \(G\) monic of degree \(m\), by elementary Hensel lifting. The degree drop of the primitive reduction is harmless: take the degree bound \(D\) also for the original polynomial, keep \(\deg V\le D-m\), and at each successive digit use
\[
 (\Delta G,\Delta V)\longmapsto\bar V\,\Delta G+\bar G\,\Delta V,
 \qquad \deg\Delta G<m,\quad \deg\Delta V\le D-m.
\]
The linear map is injective by coprimality and the bound on \(\Delta G\), and both spaces have dimension \(D+1\); hence it is bijective onto the possible errors of degree at most \(D\). Completeness gives the indicated factorization with the prescribed reductions. Since \(\bar V\) has no admissible factor of degree \(m\), \(V(\beta)\) is a unit for every target. In this case define \(c(F,G)\in\mathbb Z_{\ge0}\cup\{\infty\}\) using congruences of the lifts without truncation. Since \(F(\beta)=0\), the valuation of \(G(\beta)\) is exactly \(c(F,G)\). For unequal lifts this follows by reducing the normalized degree-\(<m\) polynomial \(G-F\); for equal lifts it is \(+\infty\). Thus the exponent divided by \(m\) in the count is a minimum of finitely many constant functions \(s_i\) and functions \(s_i+c(F,G_i)\).

Set \(s_0=\min_i s_i\). If a constant term attains that minimum, the answer is constant. Otherwise choose one term \(s_0+c(F,G_0)\). For a second nonconstant term write \(\delta_i=c(G_0,G_i)\) and \(k_0=c(F,G_0)\). If \(k_0<\delta_i\), then \(c(F,G_i)=k_0\), so the second term cannot improve the first. If \(k_0>\delta_i\), then \(c(F,G_i)=\delta_i\); when \(k_0=\delta_i\), the second term is still at least the first. It follows in all cases, also allowing infinite valuations, that the original minimum is
\[
 s_0+\min\!\left(k_0,\ 
           \min_{i\ \mathrm{constant}}(s_i-s_0),\
           \min_{i\ \mathrm{nonconstant}}(s_i-s_0+\delta_i)\right).    \tag{7}
\]
The latter two minima together define a finite nonnegative cap \(h\), since the added rows supply a constant term. The cap is at most \(L\): the two admissible lifts \(G_0\) and \(G_0+\pi^L\) give the identical target over \(R_L\), but their unclipped distances from \(G_0\) are \(+\infty\) and \(L\). Formula (7) would assign different counts if \(h>L\). This proves (2) without needing the input test to have a special normal form other than its scalar graph pencil.

For the converse, §4 gives a test of arity \(r_m\) whose tuples are in bijection with \(\ker G(T_F)\). On \(E/\pi^LE\) multiplication by \(G(\beta)\) has kernel of size \(q^{m\min(L,v_\pi(G(\beta)))}\), and the valuation was just shown to be \(c(F,G)\). The resulting full prefix test has precisely the indicated cost.

To obtain (3), use the finite rooted trie of admissible residues at the first digit (branch count \(I\)), then arbitrary increments of \(m\) coefficients at every additional digit (constant branch count \(q^m\)). The value \(c_L\) is the length of the common prefix. Full prefix-length queries are available by the construction, while (2) says any competing query is a fixed coarsening of one of them or a constant. At each node, all but one child can be queried by choosing a leaf in that child. A query either rules out that child, or jumps to a deeper known prefix; the unqueried last child is inferred if needed. This gives the upper bound \(\sum_{\text{levels}}(\text{branch count}-1)\). For the lower bound, maintain an active prefix and its remaining children. As long as there are two or more children and a query lies in a remaining child, answer that it diverges at that edge, eliminating just that child. Outside the active candidates answer the already forced divergence. Once one child remains, descend and repeat. A one-child level needs no queries. Prior answers do not distinguish any descendant of the last child, and at every stage some leaf remains possible. Thus at least \(\text{branch count}-1\) informative queries are needed per level on that path. If the entire trie has one leaf the value is zero, consistently with the theorem.

## 4. Calibrated slope realizations and the first exit

We prove a constructive lemma over any commutative coefficient ring with the indicated slope differences units. Let \(B\) be an \(h\times h\) matrix for which all \(B-a_iI\) are invertible. Assume there are \(s\) row seeds \(M_j\) such that the rows
\[
                        M_j B^\nu,\qquad 0\le\nu<\kappa
\]
span the whole row module. Then there is an arity-\((h+s)\) test with tuples in bijection with the intertwiners \(B^\mathsf{t}\to T\). To see this, take \(h\) input slots \(x_i=(u_i,v_i)\) in \(U_T\) and \(s\) auxiliary slots \(z_j=(0,w_j)\in U_\infty\). Write \(u,v\) for the two column vectors of \(h\) entries from \(W\). Set
\[
   P(X)=\prod_{i=0}^{k-2}(X-a_i),\qquad
   Q_j=M_jP(B),\qquad \ell_{j,i}=Q_j(B-a_iI)^{-1}.
\]
For every known finite slope \(a_i\), impose \(z_j-\sum_{h'=1}^h(\ell_{j,i})_{h'} x_{h'}\in U_{a_i}\). This gives
\[
              w_j=\ell_{j,i}(v-a_i u)
                   =Q_j u+\ell_{j,i}(v-Bu).                  \tag{8}
\]
The finite-slope differences eliminate \(w_j\). After right-multiplying the resolvent difference by \(P(B)\), the polynomial differences are
\[
        P(X)((X-a_i)^{-1}-(X-a_0)^{-1})
                  =(a_i-a_0)\prod_{h'\notin\{0,i\}}(X-a_{h'})
                 \quad(1\le i\le k-2).
\]
These \(\kappa\) polynomials form an \(R\)-basis of the polynomials of degree at most \(\kappa-1\). Indeed their evaluations at \(a_1,\ldots,a_{k-2}\) form a diagonal matrix of units, and the ordinary Vandermonde matrix on those distinct-unit differences is invertible. This is the elementary denominator-clearing step in rational Krylov spaces [G]. Thus the row differences in (8) span precisely the rows generated by all \(M_j B^\nu\). They force \(v=Bu\), and then each \(w_j=Q_j u\) is uniquely fixed. The hidden memberships say \(v_i=T u_i\); identifying the \(u_i\) as the images of basis vectors gives exactly the intertwiner equations for \(B^\mathsf{t}\).

For a monic polynomial \(G\) of degree \(h\) with all \(G(a_i)\) units, take \(B\) the transpose of multiplication by \(X\) on \(R[X]/G\). Its row \(e_1^\mathsf{t}\) is cyclic because its copies under right multiplication correspond to the vectors \(1,X,\ldots,X^{h-1}\) under multiplication on the original module. All \(B-a_iI\) are invertible by the polynomial Bézout identity with \(X-a_i\), using only the unit \(G(a_i)\). Take \(s=\lceil h/\kappa\rceil\) and successive seeds \(M_j=e_1^\mathsf{t} B^{j\kappa}\) for \(0\le j<s\). They span all powers needed. An intertwiner from \(R[X]/G\) is specified freely by the image of \(1\) in \(\ker G(T)\). This proves the general monic probe, in \(r_h\) slots.

We also need a block form of the construction. Suppose \(B\) is block diagonal with \(t\) row-cyclic blocks of sizes \(b_1,\ldots,b_t\), of total size \(b\). We claim that \(s=\max\{t,\lceil b/\kappa\rceil\}\) row seeds, each used for its first \(\kappa\) powers, suffice. Fix a cyclic row of each block and use its powers from \(0\) to \(b_i-1\) as a basis, supported on that block. Give each block an initial seed slot. On a block of size at least \(\kappa\), use that seed wholly for its first \(\kappa\) rows; run all those long-block seeds first. For shorter blocks reserve the first \(b_i\) positions of their respective seed slots, leaving \(\kappa-b_i\) available each. Other free seed slots have \(\kappa\) positions. The remaining tails of the long blocks have total length no greater than this available space, by \(s\kappa\ge b\). Fill it greedily, processing the remaining tail of one block until the tail or the current seed slot is exhausted. If the next segment of a long block starts at position \(o\) of a seed (counted from \(0\)), and its already covered prefix has length \(p\), add to that seed the block's cyclic row shifted by \(B^{p-o}\). Here \(p\ge\kappa\) and \(o<\kappa\), so the shift is nonnegative. There is at most one segment per block in any such seed. At each position, components assigned to future segments are in already covered prefixes. A past segment that ended before this position exhausted its block, so later powers in that component are also in the known span. In a short-block slot the short block contributes its first \(b_i\) basis rows before starting any long segment, and afterwards remains in their span. Thus each occupied position contributes exactly the next basis row modulo already generated rows. This is a bounded-power row-packing form of the familiar controllability-index mechanism [R]. The displayed triangular construction proves the claim over \(R\), without choosing generic scalars or requiring a splitting field. With \(B\) the transpose of a direct sum of companions \(G_i\), it gives a test of arity \(b+\max\{t,\lceil b/\kappa\rceil\}\) computing \(\prod_i\#\ker G_i(T)\).

For strict local examples at the first new arity \(r_{2m}\), or just past it, let the coefficient trie have at least three leaves. If at least three leaves share a penultimate prefix, take two of these leaves \(G_1,G_2\). Their parallel prefix profile, realized by the two-block construction at arity \(2m+\max\{2,\lceil2m/\kappa\rceil\}\), has maximum exactly at those two leaves: \(c_L(F,G_1)+c_L(F,G_2)=2L-1\) there and at most \(2L-2\) elsewhere. A single capped-prefix profile has a whole trie ball for its maximizing set, so cannot give this two-leaf maximum. Whenever \(\lceil2m/\kappa\rceil\ge2\), this already uses exactly \(r_{2m}\) slots; in particular it proves the strict four-label case.

There is also a one-companion probe \(G_1G_2\) at arity \(r_{2m}\), whose response exponent after division by \(m\) is \(\min(L,c_L(F,G_1)+c_L(F,G_2))\). If there are two different admissible residues, choose the two leaves in different residues. The maximum is attained at those two leaves only, and any trie ball containing both is the entire trie; with at least three leaves this is again strict. If there is a single admissible residue and \(L\ge3\), choose the centers with common prefix \(h=\lfloor(L-1)/2\rfloor\ge1\), diverging at the next digit. There are at least three children at that level: in the admissible family \(q^m\ge3\). Neither child is a prefix of the other, the two chosen leaves achieve the largest capped value \(L\), and a leaf from a third child of their common prefix has sum \(2h<L\). Thus again the maximum cannot be a single ball, regardless of any additional maximizing leaves. The only multiple-leaf case in this discussion not shown strict at \(r_{2m}\) is \(I=1,L=2,\lceil2m/\kappa\rceil=1\), where the two-block construction is one slot beyond \(r_{2m}\). We now show that all tests remain single-prefix at the intervening arity in that corner. For one or two leaves there is no need for a first-exit statement.

Indeed \(q\ge \kappa+1\ge2m+1\), and for \(m\ge2,q\ge3\) the number of monic irreducibles of degree \(m\) is at least two: the elements of smaller degree in \(\mathbf F_{q^m}\) occupy at most \(\sum_{j<m,\ j\ge1}q^j\) points, so at least \(q^m/2\ge2m\) points have degree \(m\). Thus \(I=1\) forces \(m=1\), with \(q=k\ge4\). The hidden slope is multiplication by the scalar \(c+\pi d\) modulo \(\pi^2\), with one fixed residue \(\bar c\) and \(d\) ranging over the residue field. At \(r=r_{2m}=3\), let \(P(z)\) denote the test pencil, and let \(h_0\) be the rank of \(P(\bar c)\) over the residue field. Unit row and column elimination of \(P(c)\) modulo \(\pi^2\) gives an identity block of size \(h_0\) and a residual block \(\pi A\), with the off-diagonal blocks zero. For \(P(c+\pi d)\) continuing that elimination has residual block \(\pi(A+dB)\); the terms coupling the two blocks are divisible by \(\pi^2\). Here \(B\) is the derivative over the residue field projected from the kernel of \(P(\bar c)\) into its cokernel. The count is consequently
\[
             q^{\,2(2r-h_0)-\operatorname{rank}(A+dB)}.        \tag{8a}
\]
The original derivative has rank at most \(n_0\), where \(n_0\) is the rank of the hidden coefficient vectors modulo \(\pi\). To get the opposite bound, use \(y=v-zu\) and divide finite known rows by \(z-a_i\), all units near \(\bar c\). In these coordinates the hidden rows are constant conditions on \(y\), and every derivative sees only the \(y\) projection of the residual kernel, of dimension at most \(r-n_0\). Changing row and column coordinates in a pencil preserves the induced derivative from kernel to cokernel: the extra product-rule terms factor through the specialized pencil and vanish on that subquotient. Thus \(\operatorname{rank}B\le\min(n_0,r-n_0)\le1\).

For a linear pencil \(A+dB\) over a field with \(\operatorname{rank} B\le1\), every minor is affine in \(d\): every term using two columns from \(B\) vanishes. A nonzero minor of generic maximal size bounds the rank-drop locus by at most one point, and the rank can drop there by at most one because the difference from any other specialization has rank at most one. Formula (8a) is therefore constant or has a single multiplicative bump of \(q\). In the latter case \(2r-h_0\ge1\), so its base exponent is at least one and the response is (2) with cap \(2\) and center the exceptional lift. This proves the extra plateau step. The two-block test at arity four is strict as above.

## 5. Finite-field exact profiles

Let the base ring be \(\mathbf F_q\). For a given test of arity \(r\) its polynomial pencil has generic rank \(h\); write its nonzero Smith polynomials as \(p_1,\ldots,p_h\), in divisibility order. Their product is the gcd of the \(h\)-minors, up to a scalar. Remove from them all factors \(z-a_i\) associated with known slopes, and omit all resulting units. Write \(g_1\mid\cdots\mid g_t\) for the remaining list, and \(b=\sum_j\deg g_j\). For \(h=0\) the list is empty and \(b=t=0\).

After completing a nonzero \(h\)-minor by the known coordinate rows as in §2, the nonexceptional part of that determinant has degree at least \(b\), hence \(b\le D(r)\) by (6). We also have \(b\le n\), the number of its hidden rows. If there is a nonempty list, take an algebraic root \(\lambda\) of \(g_1\). This root is not a known scalar, and the divisibility order makes the original polynomial test's rank at \(\lambda\) exactly \(h-t\) (all \(t\) remaining factors contain that root; every former unit is nonzero at it). The completed square matrix selects some rows of the original test and adds only \(2r-h\) known rows. Its rank at \(\lambda\) is at most \(2r-t\), so by the last bound in §2 we have \(t\le r-n\). Together these show
\[
               r\ge b+\max\{t,\lceil b/\kappa\rceil\}.          \tag{9}
\]
This argument does not demand that any selected minor realize the full gcd, or that a nonexceptional root lie in the base field.

Evaluating the test's polynomial row and column changes at \(T\) preserves kernels, since the polynomial inverses evaluate to inverses. With the known differences invertible the resulting log count is
\[
 d(2r-h)+\sum_i\dim\ker g_i(T)
   = d(2r-h)+\sum_i\sum_{f\mid g_i}\dim\ker f(T)^{v_f(g_i)},   \tag{10}
\]
where \(f\) runs through monic irreducibles, and the second equality follows from Bézout for pairwise coprime factors. This proves sufficiency of (4); for necessity use the single probe for \(G=f^j\) in §4, whose arity is \(r_{j\deg f}\). This classification uses no split eigenvalues or classification of four-subspace representations; field-level Hom dimensions in the classical homogeneous tubes are well known [M].

For sharpness of (5), §4 realizes that very list of companion kernel counts by one test. To see that a cheaper test cannot realize the same profile via a different Smith list, compare (10) on companion targets of every allowed primary power \(f^\ell\), over all ranks. There are irreducibles outside the union of any two finite lists and all known slopes, so the constant coefficient of \(d\) is determined independently. For each allowed irreducible \(f\), after removing that term and dividing by \(\deg f\), the values on \(f^\ell\) are
\[
                     \sum_i \min(\ell,v_f(g_i)).
\]
Their successive differences count the exponents at least \(\ell\), and determine the multiset of positive exponents. In a divisibility-ordered list, the largest number of positive exponents over the irreducibles is the number \(t\) of nonconstant entries. Sorting the exponents and padding by zero at the beginning for each \(f\) then recovers the list. Thus \(b,t\) are forced by the normalized profile, making (9) sharp. We do not assert this uniqueness from just a single fixed small target rank.

## 6. Direct sums and unrestricted targets

On a direct sum of admissible companion blocks, every test separates along the direct summands and multiplies counts. For a block of degree higher than \(D(r)\), the subcritical proof in §3 gives a factor \(q^{m\sigma}\) where \(\sigma\) is the minimum of the coefficient valuations (after known factors are removed) for the padded determinants. It depends on the base test and depth, not on the block's degree or polynomial. All high-degree blocks contribute only their total rank. To read the remaining blocks, fix an admissible \(G\) of degree \(m\le D(r)\) and define
\[
     A_j(G)=\frac{\log_q \#\ker(G(T)\bmod\pi^j)}{m},\qquad
                  0\le j\le L,\quad A_0(G)=0 .
\]
These are readable using the arity-\(r_m\) probe at the given top depth \(L\). For \(j<L\), multiply all coefficients of all the membership conditions of this probe by \(\pi^{L-j}\). The graph and infinity quotient maps are free, so this asks for the original equations modulo \(\pi^j\). Each solution over the smaller ring has \(q^{(L-j)2r_m d}\) lifts, which can be divided out; the rank \(d\) is known or given by the empty test. Blocks with a different residual polynomial contribute zero to \(A_j(G)\). The remaining blocks have degree \(m\) and yield
\[
               A_j(G)=\sum_{F\text{ a degree-}m\text{ block}}
                                \min(j,c_L(F,G)).
\]
Their multiplicity for the precise lift \(G\bmod\pi^L\) is \(A_L(G)-A_{L-1}(G)\). This proves the direct-sum assertion in both directions.

For the final assertion, let \(N\) be an \(R[X]\)-module whose underlying \(R\)-module has \(b\le d\) generators \(e_1,\ldots,e_b\), with a finite list of underlying \(R\)-relations and a matrix \(B\) expressing \(X e_i=\sum_jB_{ji}e_j\). Use \(2b\) slots \(x_i=(z_i,0)\), \(y_i=(0,w_i)\), forced by the horizontal and vertical labels. Require \(x_i+y_i\in U_1\) to set \(w_i=z_i\), and \(x_i+\sum_j B_{ji}y_j\in U_T\) for the intertwining relations. For each underlying relation \(\sum_i a_i e_i=0\), require additionally \(\sum_i a_i x_i\in U_\infty\), which forces that zero relation because the \(x_i\) are horizontal. This counts \(\operatorname{Hom}_{R[X]}(N,M_T)\), where \(M_T=(R^d,T)\). It does not require a cyclic or free underlying source.

The standard quotient-kernel decomposition [L] reads
\[
       \#\operatorname{Hom}_{R[X]}(N,M_T)
           =\sum_{K\le N}\#\operatorname{Inj}_{R[X]}(N/K,M_T).
\]
Every quotient of such a source still has at most \(d\) underlying generators. If the test values through arity \(2d\) agree for \(T,T'\), induction on the source's finite cardinality gives agreement of all these injection counts. Now take \(N=M_T\); its identity injection gives an injection into \(M_{T'}\) of the same finite cardinality, hence an isomorphism. This is the advertised ring-general observational upper bound. No exhaustive process used to derive it is asserted to be efficient. We do not claim an analogous full prescription (5) over general finite rings or arbitrary non-étale local blocks.
