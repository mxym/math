# Frobenius cycle coefficients and a matroid support trichotomy

## 1. Statements

Let \(S=\mathbb F[X_v,Y_v:v\in V]\) over a field of characteristic \(p\), with \(p\) prime. Orient the edges of a finite simple graph \(G\). Put \(f_{uv}=X_uY_v-X_vY_u\), \(q=p^e\) with \(e\ge1\), \(Q=q-1\), and \(\mathfrak m^{[q]}=(X_v^q,Y_v^q:v\in V)\). Fix a product \(\prod_{f\in E}f^{a_f}\) with \(0\le a_f\le Q\), and write \(s_f=Q-a_f\). Let \(g=|E|-|V|+c(G)\) be the cycle rank, with isolated vertices allowed, and let \(A\) have as columns a fundamental-cycle basis of the oriented integral flow lattice. For an arbitrary full-column-rank matrix \(A\) over \(\mathbb F_p\) with rows indexed by \(E\) and \(r\) columns, write
\[
    C_{A,q}(Z)=\prod_{j=1}^{r}\left(\sum_{f\in E} A_{fj}Z_f\right)^Q
        \quad\bmod (Z_f^q:f\in E),\qquad
    \kappa_{A,q}(s)=[Z^s]C_{A,q}(Z).                          \tag{1}
\]
This homogeneous polynomial in the truncated ring is independent of the chosen basis of the column space. For a graph cycle matrix we reduce \(A\) modulo \(p\) in (1).

**A (cycle transfer).** If \(\sum_f s_f<gQ\) the product is zero modulo the Frobenius ideal. If \(\sum_f s_f=gQ\), all target monomials admitting an integer edge split with both exponents in \([0,Q]\) at each vertex have the same coefficient, \(\kappa_{A,q}(s)\). At this boundary the product survives if and only if this coefficient is nonzero and \(\sum_{f\ni v}a_f\le2Q\) for every vertex. For an arbitrary surviving product and every edge subgraph \(H\), there are necessary bounds
\[
    \sum_{f\in E(H)}s_f \ \ge g(H)Q,\qquad
    \sum_{f\in E(H)}\left\lfloor s_f/(q/p)\right\rfloor\ \ge g(H)(p-1).
                                                                  \tag{2}
\]

**B (support trichotomy for matrices).** Let \(M\) be the row matroid of \(A\), and let \(P(M)\) be the convex hull of its basis indicators. The support of \(C_{A,q}\) is contained in \(QP(M)\cap\mathbb Z^E\). Equality holds as follows:
- If \(q=2\), for every representation over \(\mathbb F_2\).
- If \(q=p\) is odd, exactly when every component of \(M\) is series-parallel (allowing singleton loops and coloops).
- If \(e\ge2\), exactly when \(M\) has no \(U_{1,3}\) minor, or equivalently is a direct sum of circuit matroids and singletons.

Whether the support is full is independent of the chosen representation. In the odd-prime arm the two missing minors are \(U_{2,4}\) and \(M(K_4)\); both produce explicit cancellations for every odd prime in which they are representable. Missing-support witnesses lift through arbitrary represented matroid minors. If \(A\) is a graph cycle matrix, the odd-prime condition is equivalently that \(G\) is \(K_4\)-minor-free. The higher-depth condition is intrinsic to the **cographic**, not the graphic, matroid in that application.

**C (effective survival at the boundary).** For all \(q=p^e\) and any matrix whose row matroid has only series-parallel components, deterministic polynomial bit time decides whether a specified coefficient in (1) is nonzero. Its signed residue is a unit times a product of binomial coefficients specified by series and parallel reductions. This statement is about deciding nonzero and providing that product, not evaluating arbitrary binomial coefficients modulo a prime provided in binary in polynomial bit time. In particular it gives a bit-polynomial test for survival of a given forest-tight product on a \(K_4\)-minor-free graph. It is not an algorithm for maximizing powers over all products.


**D (complexity inside the scaled base polytope).** For each fixed prime and depth with \(q=p^e>2\), deciding whether \(\kappa_{A,q}(s)\ne0\) is \(\operatorname{Mod}_p\mathrm P\)-complete under deterministic polynomial-time many-one reductions, even given a partition of the row multiset with multiplicities \(s_i\) into \(q-1\) explicit bases. When \(q=p\) is odd the reduction uses \(s=\mathbf 1\); when \(q=4\) it uses only \(s_i\in\{1,2\}\). At \(q=2\) the coefficient is a determinant and the test is polynomial time. The hardness assertions concern general matrices and do not claim hardness on regular or cographic matroids.

## 2. From graph coefficients to a materialized cycle space

Fix a target satisfying the bounds on its \(X\)- and \(Y\)-exponents, and let \(d_f\in[0,a_f]\) be one integer split giving it; if none exists then its coefficient is zero without further test. The number \(d_f\) counts choices of the second (reverse) term on edge \(f\). At each vertex its contribution to the \(X\)-exponent has sign \(+1\) for an entering edge and \(-1\) for a leaving edge, relative to the all-forward split. Thus all integer splits giving the target lie in \(d+\ker B\), where \(B\) is the oriented vertex-edge incidence matrix. A spanning forest gives an integral fundamental-cycle basis of \(\ker B\), and its reductions form a basis of the modular kernel even over \(\mathbb Z/q\mathbb Z\). In fact, once the nonforest coordinates are prescribed one recovers forest coordinates from the vertex equations, eliminating leaves using coefficients \(1\) or \(-1\); the removed conservation equations are redundant componentwise.

For \(0\le t<q\),
\[
 (-1)^t\binom{q-1-s}{t}\equiv \binom{s+t}{s}\pmod p .
\]
This follows by comparing the coefficients below degree \(q\) in \((1-Z)^{q-1-s}=(1-Z^q)(1-Z)^{-1-s}\) in characteristic \(p\). Also \(\binom{s+t}{s}\bmod p\), for \(s<q\), depends only on \(t\bmod q\). Indeed replacing \(t\) by \(t+q\) multiplies the formal series \((1+Z)^{s+t}\) by \(1+Z^q\) after reduction. This argument applies to arbitrary integer \(t\), using the formal inverse when needed.

For any modular split in the incidence fibre, use representatives \(0\le t_f\le Q\). A nonzero summand forces \(t_f\le a_f\); such a split produces nonnegative \(X\)- and \(Y\)-exponents at every vertex with fixed sum \(d_v=\sum_{f\ni v}a_f\). Its two exponents are congruent modulo \(q\) to the prescribed two exponents. If its \(X\)-exponent differed by a positive multiple of \(q\), its \(Y\)-exponent would be negative, since the target \(Y\)-exponent is at most \(q-1\). A negative multiple makes the \(X\)-exponent negative instead. Thus modular solutions contributing nonzero terms are exactly the allowable integer splits, represented once. This uses joint capacity of both variables, not an assumption about the lengths of fundamental cycles or the number of incident edges.

We have proved that the coefficient equals the sum over \(x\in[0,q-1]^g\) of the integer-valued polynomial
\[
       \prod_{f\in E}\binom{s_f+d_f+\sum_j A_{fj}x_j}{s_f}
          \quad\bmod p.                                        \tag{3}
\]
It has total degree at most \(\sum_f s_f\). Expand (3)'s summand in the multivariate Newton basis \(\prod_j\binom{x_j}{c_j}\), whose coefficients are integers by finite differences. Summation in each coordinate multiplies a basis term by \(\binom q{c_j+1}\), which vanishes modulo \(p\) unless \(c_j=Q\), including the case \(c_j>Q\), when it is zero as an integer. In degree less than \(gQ\) this proves vanishing. At degree \(gQ\), the only surviving coefficient is obtained from the homogeneous leading part by multiplying its \(x_1^Q\cdots x_g^Q\) coefficient by \((Q!)^g\) over \(\mathbb Q\). In that leading part the \(f\)-factor is \((\sum_j A_{fj}x_j)^{s_f}/s_f!\). Expanding by arrays with row totals \(s_f\) and column totals \(Q\) turns the answer into
\[
 \sum_{\substack{c_{fj}\ge0\\ \sum_jc_{fj}=s_f,\ \sum_fc_{fj}=Q}}
        \prod_j {Q\choose(c_{fj})_{f\in E}}\prod_{f,j}A_{fj}^{c_{fj}}
       =[Z^s]\prod_j\left(\sum_f A_{fj}Z_f\right)^Q.
\]
The equality is an identity of integers after the factors are expanded; it does not involve division by \(s_f!\) modulo \(p\). It also shows independence from the chosen split \(d\). In the forests case \(g=0\), the empty product and empty sum of degrees give the same statements.

Some compatible split exists exactly when all \(d_v\le2Q\). Necessity is immediate. For sufficiency, distribute \(a_f\) units from an edge to its two ends, with received amount at \(v\) between \(\max(0,d_v-Q)\) and \(\min(d_v,Q)\). This is the usual supply-and-demand flow with integer lower and upper capacities. The real allocation \(a_f/2\) to each end is feasible, so integrality of the feasible flow polytope gives an integer solution; the two resulting exponents are the assigned amount and its complement in \(d_v\). This argument concerns existence of an integer split, which need not yet have a nonzero coefficient.

For a surviving graph product each subproduct survives, so the degree argument gives the first half of (2). Write each \(a_f=(q/p)b_f+c_f\), \(0\le c_f<q/p\). If the product of the \(f^{b_f}\) did not survive modulo \(\mathfrak m^{[p]}\), its \((q/p)\)-th power and all multiples would belong to \(\mathfrak m^{[q]}\). Apply the same bound in the appropriate subgraph at precision \(p\), using \(p-1-b_f=\lfloor s_f/(q/p)\rfloor\). This proves (2). It does not give a converse away from the degree boundary.

## 3. Basis invariance, matroid rank and minor faces

The top degree \(rQ\) of \(\mathbb F_p[T_1,\ldots,T_r]/(T_1^q,\ldots,T_r^q)\) is the one-dimensional span of \(\prod_jT_j^Q\). Linear changes over \(\mathbb F_p\) preserve the ideal by Frobenius and fix that top vector: permutations fix it, shears contribute only the unchanged term, and multiplication of a variable by \(c\in\mathbb F_p^\times\) multiplies it by \(c^Q=1\). These operations generate all invertible changes. Substitution of the column forms defines a map to the truncated ring in (1), again by Frobenius. This proves exact basis invariance. Scaling one row by \(c\ne0\) multiplies its coefficient at \(s\) by \(c^{s_f}\), so nonzero support is also projectively invariant.

If a set \(I\) of rows spans dimension \(t\), change the column coordinates so its rows have support only in the first \(t\) coordinates. The last \(r-t\) factors of (1) then do not contain the corresponding \(Z_f\)'s. Any surviving monomial consequently satisfies \(\sum_{f\in I}s_f\le tQ\), in addition to \(\sum_f s_f=rQ\). These are the rank inequalities of the scaled base polytope. For completeness the base polytope description follows from greedy maximization of an arbitrary real linear functional: order the weights, shift them all by a common constant using the total sum, and write the result as the nonnegative linear combination of prefix ranks. The greedy basis attains all those prefix ranks. Hence the inequalities describe the convex hull of bases.

A row deletion that does not lower the rank is realized by setting \(Z_f=0\); its coefficient witnesses lift by setting \(s_f=0\). For a nonloop row contraction, take coordinates in which that row is \((0,\ldots,0,1)\). Then the coefficient of \(Z_f^Q\) in (1) is just the product of the other \(r-1\) column forms, precisely the representation on the quotient by the contracted row. The \(Q\)-face therefore lifts by setting \(s_f=Q\). A coloop deletion is the same minor as its contraction, and a loop contraction the same as its deletion. In every case the lifted exponent vector is in the scaled base polytope: bases of the minor lift to bases avoiding a deleted noncoloop or containing a contracted nonloop. It follows that failure of full support lifts through arbitrary represented minors, even when the ambient matrix has more rows than the minor.

## 4. Series, parallel and the polynomial-bit test

A loop forces \(s_f=0\) and simply disappears; a coloop forces \(s_f=Q\) and its removal is the contraction just described. If \(u,v\) are parallel nonzero rows and row \(u\) is \(c\) times row \(v\), (1) uses those two variables only through \(Z_v+cZ_u\). Delete row \(u\), and let \(s_v'=s_v+s_u\). The coefficient is the reduced coefficient multiplied by
\[
                     c^{s_u}\binom{s_v+s_u}{s_u}.             \tag{4}
\]
If \(s_v'>Q\), the coefficient is zero because \((Z_v+cZ_u)^q=0\) in the truncated ring. For a lattice point of the base polytope in the parallel case \(s_v'\le Q\) already, and the projected vector belongs to the deletion base polytope by projection of bases.

If \(u,v\) form a series pair (a two-element cocircuit), there is a column direction vanishing on all other rows with values \(1,c\) on \(u,v\), where \(c\ne0\). Place it last and choose the other directions in the kernel of row \(u\). The last factor is \((Z_u+cZ_v)^Q\) and row \(u\) appears nowhere else. Contract \(u\) in the remaining forms and put \(s_v'=s_v+s_u-Q\). The coefficient is zero if \(s_v'<0\), and otherwise is the reduced coefficient times
\[
                        c^{Q-s_u}\binom{Q}{s_u}.              \tag{5}
\]
For a scaled-base lattice point the inequality \(s_u+s_v\ge Q\) holds because every basis meets that cocircuit. The resulting vector belongs to the contraction base polytope: for a basis containing \(u\), remove \(u\). For one not containing \(u\), replace \(v\) by \(u\) before removal. This swap is legal because the basis elements other than \(v\) span the hyperplane annihilated by the direction just chosen, while \(u\) is not in it. Either way the new \(v\)-indicator is the sum of the two former indicators minus one. These arguments also cover the possible two-point component that is simultaneously series and parallel.

For \(q=p\) the binomial factors in (4) and (5) are nonzero on all valid scaled-base lattice points. For arbitrary \(q\) the factor (5) is always a unit when \(0\le s_u\le Q\), by the all-\((p-1)\) digits of \(Q\). The factor (4) vanishes exactly on a carry in the base-\(p\) addition, by Lucas. Components with series-parallel reductions therefore have the asserted recursion and full support at prime depth. To implement it on a supplied matrix, find zero rows, rank-dropping single deletions, parallel pairs, and rank-dropping pairs after discarding coloops, all by linear algebra over the input field. A rank-dropping pair in a coloop-free configuration drops the rank exactly one, and gives the series direction used above. Each step removes a row. The existence of such a reduction sequence for the stated class is the series-parallel characterization referenced below; the rank changes and all binary arithmetic along a sequence have polynomial cost. No exponent larger than a polynomial bit-size operation on the input is required, and no polynomial with \(q\) terms is constructed. With prescribed orientation data (4)–(5) also give the exact multiplicative expression for the residue.

## 5. Sharpness at every prime and depth

For \(q=2\), the lattice points of \(P(M)\) with binary coordinates are exactly basis indicators (or use the rank inequalities above). The coefficient at one is the corresponding square permanent, which equals the determinant in \(\mathbb F_2\) and is nonzero. This is the full first arm.

For any odd prime \(p\), a connected matroid is series-parallel precisely when it has neither \(U_{2,4}\) nor \(M(K_4)\) as minor, with the singleton conventions, by Brylawski's theorem [B]. The criterion applies componentwise, so it suffices to show a missing point for either minor in any odd-prime representation. When \(q=p\), one may use the dual top coefficient \([x_1^Q\cdots x_r^Q]\prod_f(\sum_j A_{fj}x_j)^{s_f}\), equivalent to (1) by the multinomial formula in §2 with a nonzero factorial scalar.

Any representation of \(U_{2,4}\) is projectively equivalent to the four forms \(x,y,x+y,x+\lambda y\), with \(\lambda\in\mathbb F_p\setminus\{0,1\}\); choose two for a basis, then rescale to normalize the third. Choose the integer \(m\in[1,Q]\) congruent to \(-\lambda^{-1}\bmod p\). The deficit vector
\[
                  s=(Q-m,\ Q-1,\ 1,\ m)
\]
belongs to \(QP(U_{2,4})\); every coordinate is in \([0,Q]\) and the sum is \(2Q\). Its dual top coefficient reduces to the coefficient of \(x^m y\) in \((x+y)(x+\lambda y)^m\), equal to \(1+m\lambda=0\). This does not require \(\lambda=-1\).

A representation of \(M(K_4)\) can be taken to be the signed graphic forms on vertices \(0,1,2,3\) with the potential at vertex \(0\) set to zero. To see projective equivalence of any realization to this one, choose the three star edges at \(0\) for a basis. By the three triangles through \(0\), the other rows have exactly the three two-coordinate supports. Scale coordinates and rows so the first two such forms are \(x-y,x-z\) and the third is \(y-\lambda z\); dependence of the three edges of the outer triangle forces \(\lambda=1\). In these coordinates the transposition of vertices \(1,2\) swaps pairs of edge variables and reverses exactly the sign at edge \(12\) if edges are oriented increasingly. The action on (1) is invariant: on the potential variables it is just a column basis swap. Take the deficit vector giving one to each edge, plus \(Q-2\) on each edge of the star at \(0\). This is in \(QP(M(K_4))\): the all-ones vector is in \(2P(M(K_4))\), by averaging over all spanning trees and edge-transitivity, and that star is a basis. Its exponents are invariant under the transposition, but the reversed edge has exponent one. Its coefficient is its own negative, hence zero in odd characteristic. At \(p=3\) the vector is uniform. This uniform cancellation, viewed as a replicated incidence permanent on the self-dual \(K_4\), is related directly to the older wheel calculation [Cr, §4.2]; the weighted vector gives an obstruction in every odd prime. The minor-face argument then proves the second arm for every fixed odd prime.

For \(e\ge2\), the rank-one three-point matroid has linear form \(Z_1+cZ_2+dZ_3\) with all three coefficients nonzero, after rescaling. The deficit vector
\[
                 (p-1,\ p-1,\ q-2p+1)
\]
lies in \(QP(U_{1,3})\) and its least digits sum to \(2p-1\). Its multinomial coefficient is consequently zero by Lucas, including \(p=2,e=2\). Any representation having that minor lacks full support. Conversely a matroid with no \(U_{1,3}\) minor has a dual with no \(U_{2,3}\) minor. Any circuit of length at least three in the dual could be restricted to that circuit and then contracted to \(U_{2,3}\). Thus its dual consists only of parallel classes and singleton loops: choosing one member per nonloop class always gives an independent set because it contains no circuit. Dualizing gives singletons and direct sums of circuit matroids. For a circuit component of length \(d\ge2\), choose \(d-1\) basis rows to normalize (1) into
\[
                          \prod_{i=1}^{d-1}(Z_i+c_i Z_d)^Q,\qquad c_i\ne0.
\]
For each \(s\) in the scaled base polytope the only possible choices from these factors are the \(Z_i\)-powers \(s_i\), and the \(Z_d\)-power is then correct by the total degree. All the factors \(\binom Q{s_i}\) are nonzero. Direct sums factor the entire polynomial after a basis choice, and singleton loops and coloops pose no restriction beyond their forced exponents. This proves the third arm.

## 6. What the graph consequences do and do not say

The row matroid of the cycle matrix is cographic: a set of \(g\) rows is a basis exactly when the complement is a spanning forest, since the fluxes on those \(g\) edges then determine the unique flow. Conversely if the complement has a cycle the projection has a nonzero kernel. A graphic matroid has no \(U_{2,4}\) minor; using graphic/cographic duality and self-duality of \(M(K_4)\), the odd-prime condition is the familiar \(K_4\)-minor-free graph class [B]. Indeed graphic matroid deletions and contractions come from graph deletions and contractions, and any graph with matroid \(M(K_4)\) is simple and has just one non-isolated connected component of rank three. Its six edges on four vertices make it \(K_4\). Thus at prime precision \(q=p\) on a series-parallel graph, a forest-tight edge product survives exactly when its vertex degrees satisfy the \(2Q\) caps and its edge vector belongs to \(QP(M(G))\). The latter is the graphic base polytope, because the exponents of the complementary bases are interchanged by \(a_f=Q-s_f\). At larger \(q\) it is not sufficient without the carries; (4)–(5) furnish the extra test.

The converse direction in B concerns **matroid coefficient support**, not existence of an actual graph target at each lifted point. At \(K_4,\ p=3\) itself, \(s_f=1\) has a compatible orientation (direct a four-cycle cyclically and choose either directed split of its two diagonals); all compatible targets nevertheless cancel. At the other extreme, subdivide every edge of \(K_4\) once. The \(K_4\) matroid obstruction remains a minor, but the subdivided graph has no globally tight exponent vector satisfying vertex capacity at all: each of the four branch vertices has degree three, requiring incident deficits at least \(Q\), and their incident edge sets are now disjoint. This would force total deficit at least \(4Q\), whereas the cycle rank is three. This distinction prevents using the theorem as an excluded-minor characterization of general ambient F-pure thresholds. The statement also concerns only the rank-one binomial edge factors \(X_uY_v-X_vY_u\), not quotient F-purity or higher-row ideals.

## 7. A modular hardness boundary with a certified feasible exponent

We use \(\operatorname{Mod}_p\mathrm P\) for the languages decided by a nondeterministic polynomial-time machine whose accepting path count is nonzero modulo \(p\). For fixed \(p\), membership of the problem in this class is direct. Validate the dimensions and the supplied partition of the rows into bases by Gaussian elimination, and reject invalid inputs. In each of the \(p-1\) labelled copies of each column form, choose a row. If its coefficient in \(\mathbb F_p\) has least integer representative \(c\), make \(c\) accepting continuations of that choice (with zero continuations when \(c=0\)). Finally accept only paths in which each row has been selected exactly once. A fixed number of branching bits suffices per choice of a coefficient multiplicity; unused branches reject. The resulting number of paths modulo \(p\) is the desired squarefree coefficient, and the partition validation does not change valid counts.

For hardness, the weighted modular permanent over \(\mathbb F_p\) is already complete for this decision class: [V, Lemmas 3.1–3.2] realize the accepting path count of an arbitrary polynomial-time nondeterministic machine as the permanent of a polynomial-size integer matrix, multiplied by a power of four. Reduction of its entries modulo the fixed odd prime preserves nonzeroness. This uses the original signed-matrix construction, not a variable-modulus reconstruction or a randomized isolation reduction.

First replace any given \(n\times n\) matrix \(B\) over \(\mathbb F_p\) by an invertible \(4n\times4n\) matrix \(B'\) having permanent \((-1)^n\operatorname{per}(B)\). Use
\[
  D=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad
  C=\begin{pmatrix}1/2&1&0\\1&1&1\\0&1&-1\end{pmatrix}.
\]
Over this field, \(\operatorname{per}(D)=0,\ \det(D)=-2,\ \det(C)=0,\ \operatorname{per}(C)=-1\). The scalar \(1/2\) denotes the field inverse. Place \(B\) in the upper-left block, and append one \(3\times3\) diagonal copy \(C_i\) of \(C\) for each original index \(i\). Connect row \(i\) to the first column of \(C_i\), and the first row of \(C_i\) to column \(i\), each with entry \(1\); all other off-block entries are zero. In a permutation, using one of these two connections forces the other, since the three gadget rows and columns otherwise could not balance. Group the permanent or determinant expansion by the subset of gadgets whose connections are used. An unused gadget contributes the corresponding permanent or determinant of \(C\); a used one leaves the \(2\times2\) minor \(D\). For each fixed pattern the sign in the determinant factors as a fixed sign times the signs of the independent internal and original permutations; this is just row and column permutation with the chosen pattern fixed. Thus in the permanent every nonempty used set disappears because \(\operatorname{per}(D)=0\), giving the claimed permanent. In the determinant only the all-used set remains because \(\det(C)=0\); swapping the two indices in each used pair contributes sign \((-1)^n\), while the remaining blocks are the \(D\)'s. Hence \(\det(B')=(-1)^n(-2)^n=2^n\ne0\). The proof works in particular at \(p=3\), without any orthogonality condition.

Write \(N=4n\) and let \(L_j(X)=\sum_i B'_{ij}X_i\) for \(1\le j\le N\). Adjoin \(p-2\) private variables \(W_{h,j}\), \(1\le h\le p-2\), to each column form:
\[
  \widehat L_j=L_j+\sum_{h=1}^{p-2}W_{h,j}.
\]
The row matrix \(A\) consists of \(B'\) followed by \(p-2\) identity matrices. These are the explicit \(p-1\) bases; their indicators sum to the vector of all ones. In the coefficient of the product of all the variables in \(\prod_j\widehat L_j^{p-1}\), the \(p-2\) private variables must each appear once in their own factor, leaving exactly one occurrence of \(L_j\) in each factor. The resulting coefficient is
\[
            ((p-1)!)^N\,[X_1\cdots X_N]\prod_j L_j(X)
            =((p-1)!)^N(-1)^n\operatorname{per}(B).
\]
Every factorial factor is a unit in \(\mathbb F_p\); truncation does not affect a squarefree coefficient. The transformation has polynomial written size for fixed \(p\), and completes the many-one reduction.

The hardness holds despite a certified feasible exponent and a full-column-rank matrix. It is separate from the full-support characterization in B and from deciding any threshold for an actual graph. Invertible and other restricted permanents have substantial prior work: for example [GS, Theorem 3] treats real orthogonal matrices, and [GS, Theorem 9] gives a finite-extension-field orthogonal result for primes other than two and three. The reduction here is purely algebraic and supplies a base-polytope certificate over the prime field at every odd prime, not such an orthogonality claim.

## 8. The second binary digit is already parity-counting complete

For \(\mathbb F_2\) at \(q=2\), nonvanishing is just a basis rank test. At \(q=4\) the corresponding language is instead \(\oplus\mathrm P\)-complete, even with deficits in \(\{1,2\}\) and with a supplied partition of the chosen row multiset into three bases. Here a row multiset has \(s_f\) labelled copies of row \(f\); a partition into \(Q\) bases certifies that \(s\) belongs to the scaled base polytope. This is a statement about arbitrary represented matrices, not about the cycle space of a graph.

For an \(m\times r\) binary representation \(A\), regard its entries as integers \(0,1\). There is a convenient expression for any top-degree exponent \(\sum_i s_i=r(q-1)\) of the abstract matrix polynomial:
\[
 \kappa_{A,q}(s)=\sum_{x\in\{0,\ldots,q-1\}^r}
                  \prod_{i=1}^{m}\binom{(Ax)_i\bmod q}{s_i}
                          \pmod 2 .                            \tag{6}
\]
In fact, set \(V_j(Z)=\prod_i(1+Z_i)^{A_{ij}}\). The sum of
\(\prod_jV_j^{x_j}\) over the specified grid equals \(\prod_j(V_j-1)^{q-1}\) in characteristic two, since \(\sum_{a=0}^{q-1}V^a=(V^q-1)/(V-1)=(V-1)^{q-1}\) as a polynomial. At total degree \(r(q-1)\) the homogeneous part of this product is exactly the product of the leading linear forms to power \(q-1\). Coefficient extraction before the sum is the product of binomial coefficients appearing in (6); reduction of their top arguments modulo \(q\) does not change them when \(s_i<q\). Thus (6) need not enumerate actual flows or use any graph representation.

At \(q=4\), write \(x=a+2b\) with \(a,b\in\{0,1\}^r\). For a row \(v\), the low bit of \(v\cdot x\) is \(v\cdot a\). The high bit is
\[
 v\cdot b+\sum_{j<k}v_jv_k a_j a_k\pmod2 .
 \tag{7}
\]
The identity follows from \(\lfloor N/2\rfloor=\binom{N}{2}\bmod2\) applied to \(N=\sum_jv_j a_j\). By Lucas, a row with deficit one requests that its low bit be one, and deficit two requests its high bit be one.

Reduce from parity of the number of perfect matchings in a balanced three-partite 3-uniform hypergraph. It is \(\oplus\mathrm P\)-complete by the parsimonious reductions in [T, Propositions 2–3] and the usual parsimonious Boolean computation encoding. Write the three parts as \(I,J,K\), each of positive size \(\delta\), and let \(E\subseteq I\times J\times K\) be a set without duplicate triples. Consider
\[
             q_\ell(X,Y)=\sum_{(i,j,\ell)\in E}X_iY_j
                   \quad(\ell\in K).
\]
The coefficient of \(\prod_iX_i\prod_jY_j\) in \(\prod_{\ell\in K}q_\ell\) is precisely the matching parity: expanding chooses a single pair for each \(\ell\), and the exponents force both other parts to be used once.

Use the first \(2\delta\) low-bit coordinates \(a\) for \(X,Y\), and adjoin three fresh dummy coordinates per triple in \(E\), for a total of \(r=2\delta+3|E|\) columns. For each coordinate put a unit row in \(A\) with deficit two, forcing its corresponding \(b\)-bit to one. For each triple \((i,j,\ell)\) put three low-bit rows with deficit one, expressing that its dummy coordinates respectively equal
\[
                         1+X_i,\qquad 1+Y_j,\qquad 1+X_i+Y_j.
\]
Each equation is of the required form \(v\cdot a=1\) and includes its own dummy with coefficient one, so all dummy values are fixed independently. Finally, for each \(\ell\in K\) put one high-bit row with ones exactly on the collection of dummy triples indexed by that \(\ell\), with deficit two. The rank is \(r\) by the unit rows, and the sum of deficits is \(2r+(r-2\delta)+2\delta=3r\).

After the affine substitutions, the high bit (7) on that last row has degree at most two in the Boolean polynomial ring \(\mathbb F_2[X,Y]/(u^2-u)\), and its homogeneous squarefree degree-two part is exactly \(q_\ell\). Indeed, the linear parts of the three dummies of a triple sum to zero, so cross products between different triples have no quadratic part. Within a triple their pair sum is \(X_iY_j+X_i^2+Y_j^2\) in characteristic two, giving \(X_iY_j\) in squarefree degree two. Constants and linear terms, including \(v\cdot b\), cannot affect this assertion. In (6) the identity and dummy rows select one completion from every assignment of the \(2\delta\) free variables, and the product of the remaining high bits is the indicator for satisfying their requests. Summing this Boolean polynomial over the free variables modulo two extracts its full squarefree coefficient: every monomial missing a variable has even sum. Its total degree is at most \(2\delta\), so only the quadratic part of each remaining factor can contribute. Hence (6) is exactly the matching parity.

The resulting exponent need not initially be certified, but this does not weaken the reduction. Use Edmonds' deterministic matroid partition algorithm [E, Theorem 1 and §§1.3, 1.6] on the labelled multiset of \(s_i\) copies. Its criterion is exactly \(s(S)\le3r(S)\) for all row subsets \(S\), since the maximal set of copies with any specified support contains all copies over that support. When a partition exists its three independent sets must each have size \(r\); output them. If no partition exists then the coefficient is zero by §3; replace the instance by the fixed certified zero \(A=(1,1,1)^\top\), \(s=(1,1,1)\), with each row copy its own basis. The latter coefficient is \([Z_1Z_2Z_3](Z_1+Z_2+Z_3)^3=0\) in characteristic two. Thus every output, including all zero instances, meets the premise. Membership in \(\oplus\mathrm P\) follows by validating the certificate and counting the expansion with acceptance parity, as in §7 but requiring exactly \(s_i\) choices of row \(i\).

The fixed-depth complexity boundary extends to every \((p,e)\) except \((2,1)\). Starting from a hard coefficient at \(q_0=p\) for odd \(p\) or \(q_0=4\) for \(p=2\), and any fixed \(q=p^e>q_0\), add to each column \(L_j\) one private variable \(W_j\). Require exponent \(q-q_0\) on each such variable and keep the old exponents on the original rows. In \(\prod_j(L_j+W_j)^{q-1}\) this forces \(L_j^{q_0-1}\) with unit coefficient \(\binom{q-1}{q_0-1}=1\bmod p\), by Lucas. The old basis certificate is retained, and the added row copies form \(q-q_0\) additional identity bases. Thus the language is \(\operatorname{Mod}_p\mathrm P\)-complete for every fixed \(p,e\) with \(p^e>2\) (with \(\operatorname{Mod}_2\mathrm P=\oplus\mathrm P\)). For each fixed pair, the expansion has polynomially many choices along a nondeterministic path. This depth extension does not claim the all-ones restriction at higher depth: for \(e\ge2\), a nonconstant Frobenius-digit factor already contributes an exponent at least \(p\), making a globally squarefree coefficient zero.

## References

[B] Thomas H. Brylawski, [A combinatorial model for series-parallel networks](https://doi.org/10.1090/S0002-9947-1971-0288039-7), Trans. Amer. Math. Soc. 154 (1971), 1–22, Theorem 7.6. See the formulation and singleton conventions in Luis Ferroni and Matt Larson, [Kazhdan–Lusztig polynomials of braid matroids](https://mattlarson2399.github.io/Papers/KL-braid2024.pdf), Proposition 2.1, p. 6. The excluded minors for the series-parallel class are used, not reproved here.

[Cr] Iain Crump, [Properties of the extended graph permanent](https://arxiv.org/pdf/1608.01414), §4.2 and Corollary 35 (pp. 20–21), §5 Definition 37 and the \(K_4\) example (pp. 26–29). The incidence-permanent cancellation in the uniform wheel case is prior; the present question is full support over all exponent vectors and arbitrary represented matroids, with a graph-to-cycle coefficient transfer.

[La] Adam LaClair, [Invariants of binomial edge ideals via linear programs](https://doi.org/10.1007/s10801-025-01439-x), Proposition 3.12, for the characteristic-independent asymptotic LP upper bound.

[F] [Exact Frobenius thresholds of cycle-and-branch binomial edge ideals](https://github.com/mxym/math/tree/d7619a28bb943d1a6286734f9e14bb5a1d76a278/research/euclidean-tensor-geometry/theoretical-cryptography/exact-binomial-edge-frobenius-thresholds), §2, for the earlier single-cycle Newton calculation. Here all independent cycles are coupled via the entire represented cycle space.

[V] Leslie G. Valiant, [The complexity of computing the permanent](https://sites.math.washington.edu/~billey/colombia/references/valiant.permanent.1979pdf.pdf), *Theor. Comput. Sci.* 8 (1979), 189–201, Lemmas 3.1 and 3.2, printed p. 193 and construction pp. 194–196.

[GS] Daniel Grier and Luke Schaeffer, [New hardness results for the permanent using linear optics](https://arxiv.org/pdf/1610.04670), Theorems 3 and 9, for different invertibility or orthogonality settings; not used in the reduction.

[T] Soeren Terziadis, Alexandra Weinberger, Maarten Löffler and Günter Rote, [Solving simple curved nonograms](https://doi.org/10.1007/s00236-026-00536-z), *Acta Informatica* 63 (2026), article 37, §§4.2.1–4.2.2, Propositions 2–3. We use the parsimonious perfect three-dimensional matching reduction, not the nonogram conclusion.

[E] Jack Edmonds, [Minimum partition of a matroid into independent subsets](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p67_A1b.pdf), *Journal of Research of the National Bureau of Standards* 69B (1965), 67–72, Theorem 1 and §§1.3, 1.6, for a witnessed partition or rank obstruction.
