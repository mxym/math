# Degree-limited stabilizers of split torus invariants

A degree budget does not merely limit how many invariant monomials can be written: it can leave a finite diagonal ambiguity that is present over an algebraic closure and absent over the rational numbers. For split torus actions on columns we determine the entire right stabilizer at each budget, including the undetected columns, and compute it in fixed-nullity polynomial bit complexity without enumerating all admissible monomials.

## 1. Setup and main statements

Let \(K\) be a field of characteristic zero, let \(r,d\ge2\), and consider \(d\) row copies of \(r\) coordinate variables \(X=(x_{ij})\). A split torus acts by scaling the \(r\) columns with characters given by the columns of an integer matrix \(W\in\mathbb Z^{q_0\times r}\). Denote its algebraic image in the diagonal subgroup of \(\mathrm{GL}_r\) by \(H\). Equivalently, let \(L=\ker_{\mathbb Z}W\); the \(K\)-points of \(H\) are all \(\operatorname{diag}(a_1,\dots,a_r)\) with \(a_j\in K^\times\) and \(a^\ell=\prod_j a_j^{\ell_j}=1\) for all \(\ell\in L\). This defines the image algebraic subgroup without assuming surjectivity on \(K\)-points of the original torus map. The character lattice description follows at once by Smith normal form, and \(L\) is saturated in \(\mathbb Z^r\).

For an integer degree budget \(D\ge0\), put
\[
 \mathcal B_D=\{\beta\in\mathbb Z_{\ge0}^r:W\beta=0,\
                      |\beta|_1\le D\},\quad
 L_D=\mathbb Z\mathcal B_D,\quad
 J_D=\{j:\beta_j>0\text{ for some }\beta\in\mathcal B_D\}.
\]
Let \(G_D(K)\) be the group of \(g\in\mathrm{GL}_r(K)\) such that \(f(Xg)=f(X)\) as a polynomial identity for **every** \(H\)-invariant polynomial \(f\) of degree at most \(D\).

**Right stabilizer.** After putting the indices of \(J_D\) first, \(G_D(K)\) consists exactly of
\[
       \begin{pmatrix}\operatorname{diag}(a_j)_{j\in J_D}& B\\
                                  0& C\end{pmatrix},
       \qquad a_j\in K^\times,\quad C\ \text{invertible},
       \qquad a^\beta=1\quad(\beta\in L_D).                    \tag{1}
\]
Only active columns enter the monomial equations, and \(B\) is arbitrary. If \(J_D\ne\{1,\ldots,r\}\), the group cannot equal \(H(K)\). If all columns are active, then
\[
                  G_D(K)/H(K)\simeq
                         \operatorname{Hom}(L/L_D,K^\times). \tag{2}
\]
Consequently:
* over \(\mathbb Q\), equality with \(H(\mathbb Q)\) occurs exactly when all columns are active, \(L_D\otimes\mathbb Q=L\otimes\mathbb Q\), and the index \([L:L_D]\) is odd;
* over an algebraically closed field of characteristic zero the last condition is instead \(L_D=L\);
* over a number field (or any characteristic-zero field with finitely many roots of unity) the last condition is \(\gcd([L:L_D],|\mu(K)|)=1\), following the same full-rank test.

Here the index test is applied only when the ranks agree. An equivalent rational test is equality of the images of \(L_D,L\) modulo 2 in \((\mathbb Z/2\mathbb Z)^r\), together with the rank test. The formulas also describe non-recovery, so they do not require all columns to be detectable.

**Degree and computation.** For fixed nullity \(s=\operatorname{rank}_{\mathbb Z}L\), there is a deterministic algorithm polynomial in the binary lengths of \(W,D\) that computes \(J_D,L_D\), gives a finite monomial suite of degree at most \(D\) with the stabilizer in (1), and decides the above equalities over \(\mathbb Q,\overline{\mathbb Q}\) and a field with a specified finite roots-of-unity order. It also computes the least degree achieving those equalities, or certifies that there is no finite degree, in polynomial bit complexity. This algorithm uses at most \(s+1\) integer variables in each feasibility test and does not enumerate the full monomial suite at degree \(D\). In growing column dimension, even deciding whether one specified column belongs to \(J_D\) is NP-complete for a single-row weight matrix.

For Domokos's weight family [D, Example 9.4], take \(q\ge2\), \(m\ge2\), and the \(2q+1\) columns
\[
        -e_1,\ldots,-e_q,\quad-\mathbf 1,\quad me_1,\ldots,me_q .
                                                                 \tag{3}
\]
These differ from [D] by a common sign, which does not change the kernel. The algebraically closed recovery degree is exactly \(m+2q-1\). The rational degree for odd \(m\) is \(m+q\), so the difference is \(q-1\); for even \(m\) the two degrees coincide. Throughout \(m+q\le D<m+2q-1\) the residual diagonalizable group scheme is \(\mu_m\). Already for five columns its order can be arbitrarily large. Neither recovery degree is bounded by a polynomial in the bit length of \(W\), even at fixed \(r\).

## 2. The full linear stabilizer, not just diagonal separation

Every monomial has a column multidegree \(\beta\), the sum of the exponents over the copies of each column. Its torus weight is \(W\beta\). Since distinct monomials form a basis and the split torus acts diagonally, the invariant polynomials through degree \(D\) are spanned by exactly those monomials with \(\beta\in\mathcal B_D\). This is the elementary standard zero-weight description. We use identities in the polynomial ring, not equality on a finite list of points.

Fix \(j\in J_D\) and a witness \(\beta\in\mathcal B_D\) with \(\beta_j>0\). Use the monomial
\[
                    x_{1j}^{\beta_j}\prod_{h\ne j}x_{2h}^{\beta_h}.
                                                                 \tag{4}
\]
It involves two independent rows. Write \(P_h(x)=\sum_i g_{ih}x_i\), the linear forms induced by the columns of \(g\) on a row. From the identity for (4), unique factorization in the variables of the first row implies \(P_j(x)=a_j x_j\) with \(a_j\ne0\); the factors from the second row are nonzero polynomials independent of the first variables. Equivalently one can compare coefficients after viewing the identity over the rational function field in row two. This locks each active column separately, even if several columns have equal weights or occur symmetrically in every column multidegree. With a single row this conclusion can fail because permuting active variables can preserve a symmetric monomial. With two rows the distinguished copy separates them.

Once these columns are locked, for the all-in-one-row monomial of multidegree \(\beta\) invariance is exactly \(a^\beta=1\). These conditions extend multiplicatively from \(\mathcal B_D\) to \(L_D\). Conversely they preserve every invariant monomial and hence the stated entire invariant space. This proves (1). If a column \(j\) is inactive, \(I+E_{ij}\) with any \(i\ne j\) is a nondiagonal invertible matrix fixing every other column axis in (1), so it is in \(G_D(K)\) but not \(H(K)\).

If all columns are active, identify the diagonal group with \(\operatorname{Hom}(\mathbb Z^r,K^\times)\). Vanishing on \(L_D\) gives homomorphisms from \(\mathbb Z^r/L_D\). Restriction to \(L/L_D\) is surjective because \(L\) is a direct summand of \(\mathbb Z^r\), and its kernel is exactly \(H(K)\). This proves (2), including over an arbitrary characteristic-zero field, without an extension-of-characters assumption on its multiplicative group. If \(L/L_D\) has positive free rank there is a nontrivial homomorphism, for example using \(2\in K^\times\). If it is finite, homomorphisms take values among the roots of unity, so (2) has no nontrivial elements precisely when no nontrivial invariant factor of \(L/L_D\) shares a prime with the roots-of-unity order; over the algebraic closure every nontrivial invariant factor is visible. Over \(\mathbb Q\), \(\mathbb Q^\times\) is a direct product of its sign group and the free group of finitely supported prime valuations. The rank and parity tests reflect these two independent parts. Since \(L\) is a direct summand, its reduction modulo 2 injects from \(L/2L\), and full reduction holds exactly for odd index once the ranks agree.

The proof also gives a compact suite. It suffices to use the all-in-one-row monomials for any set of relation vectors in \(\mathcal B_D\) generating \(L_D\), and one mixed-row monomial (4) for each active column, using one of those vectors. The union of their supports is \(J_D\) since their linear span is unchanged. Existence of a witness list of size \(O(r+s\log(2+D))\) follows by starting with any maximal independent subset of \(\mathcal B_D\). Its index in its saturation is at most \(D^s\) when \(D\ge1\), by the determinantal divisor formula and Hadamard's inequality. Add an unused candidate only if the lattice grows, each time reducing that integer index by a factor of at least two. For \(D=0\) no tests are needed. These are sparse monomials: an exponent is represented in binary; we make no claim of a small dense expansion of a degree-budget invariant space.

## 3. Exact binary complexity and a finite search bound

First compute a primitive integer basis matrix \(Q\in\mathbb Z^{r\times s}\) of \(L\) by the Smith algorithm of Kannan–Bachem, retaining its unimodular multipliers. Thus \(\beta=Qy\) uniquely with \(y\in\mathbb Z^s\) for \(\beta\in L\); a bounded \(\beta\) has \(y\) of polynomial bit length by the inverse unimodular coordinate change. We keep the current subgroup \(M\subseteq\mathbb Z^s\) in those \(y\)-coordinates, originally \(M=0\). A fresh polynomial-bit Smith computation gives \(U\in\mathrm{GL}_s(\mathbb Z)\) such that membership in \(M\) is equivalent to divisibility \(d_i\mid(Uy)_i\) for the first \(\operatorname{rank}M\) coordinates and \((Uy)_i=0\) on the others. Here each \(d_i>0\). To find any \(\beta\in\mathcal B_D\setminus QM\), solve the linear integer constraints
\[
                  Qy\ge0,\qquad\sum_j(Qy)_j\le D
                                                                  \tag{5}
\]
with a single Smith test violated. For a zero coordinate use one of \((Uy)_i\ge1\) and \((Uy)_i\le-1\). For \(d_i>1\) use an extra integer \(z\) and require
\[
                      1\le(Uy)_i-d_i z\le d_i-1.              \tag{6}
\]
Euclidean residues show this works also for negative \((Uy)_i\). For \(d_i=1\) that test cannot be violated. These are at most \(3s\) linear integer feasibility queries in at most \(s+1\) variables, of polynomial bit size, so Lenstra's theorem gives a feasible vector or certifies there are none in polynomial bit complexity for fixed \(s\). The variables are bounded in explicit binary size by the unimodular coordinate change and (6). For \(s=0\) simply return the zero relation lattice.

Add a vector whenever a query supplies one; when no query succeeds the returned group \(QM\) is exactly \(L_D\). The rank rises at most \(s\) times. At a fixed rank \(v\), the saturation of the generated group in the original ambient lattice \(\mathbb Z^r\) is unchanged until a rank rise, and it is contained in \(L\) because \(L\) is saturated. The index over the generated group is at most \(\max(1,D)^v\) at the start of the rank phase: \(v\) independent vectors \(\beta\) encountered so far have Euclidean norms at most \(D\), and their maximal minors bound their determinantal divisor. This index is equal in the \(y\)-coordinates under the group isomorphism from \(\mathbb Z^s\) to \(L\); it gets divided by at least two at each strict enlargement with no rank rise. Thus \(O(s^2\log(2+D))\) iterations suffice. The stored generators \(y\) have polynomial bit length, and all Smith computations have polynomial bit complexity on the running list. Using the computed generators in original coordinates gives the suite at the end of §2. For the smaller list bound, pick a rational spanning sublist and then greedily keep only additional generators that strictly enlarge its lattice.

We next bound the degree search without fixing the numerical magnitude of the weights. Write \(q=\operatorname{rank} W\) and \(M_W=\max(1,\max_{ij}|W_{ij}|)\). Put
\[
                       D_* = r(q+1)q!\,M_W^q.                   \tag{7}
\]
Then \(L_D,J_D\) are constant for all \(D\ge D_*\), indeed the entire nonnegative integer relation monoid is generated in that degree bound. To see this, use the pointed rational cone \(\mathcal C=\ker_{\mathbb R}W\cap\mathbb R_{\ge0}^r\). An extreme ray has support \(S\) whose restricted kernel has dimension one: otherwise a small signed perturbation in another restricted kernel direction preserves nonnegativity and contradicts extremality. Hence \(|S|\le q+1\). Choosing \(|S|-1\) independent rows restricted to \(S\), the minors give a primitive integer ray generator of norm \(\ell^1\) at most \((q+1)q!M_W^q\) (divide the signed cofactor vector by its gcd, which cannot increase its norm). For a one-coordinate ray this bound is immediate. The cone is generated by its extreme rays, and each element is a nonnegative real combination of at most \(r\) of them, by conic Carathéodory. Subtract the integer part of each coefficient; if the original element is integral, the remainder is again an integral nonnegative kernel vector, with degree at most \(D_*\). This proves the bound, including the zero cone and rank-zero matrix cases. It is a standard cone argument, not a new invariant-ring degree estimate.

The tests for equality with \(H\) are monotone in \(D\), since the right stabilizers decrease and all contain \(H\). We test \(D_*\) first and then binary-search the minimum, or report that no degree suffices. Computing (7) and searching it costs polynomially many bit operations for fixed \(s\). For the equal-rank case, compute the quotient index using the saturated integer kernel of \(W\) from Smith normal form. If some column is never active, (1) already shows impossibility. Conversely if every column is eventually active, adding one nonnegative relation per coordinate yields a strictly positive relation \(b\); for any \(\ell\in L\), the vector \(\ell+n b\) is nonnegative for sufficiently large integer \(n\). Thus \(L\) is generated by all nonnegative relations, and (7) shows \(H\) is eventually detected over every field here. Equivalently finite recovery occurs exactly when there exists a positive nonnegative-kernel vector. This equivalence concerns column detectability and is independent of whether low-degree torsion is visible over the field.

For fixed rank \(q\) the numerical weight growth in (7) is of the correct power in general (with \(r\) fixed). For example take \(r=q+1\), and equations \(\beta_{i+1}=M\beta_i\) for \(i=1,\ldots,q\). The primitive generator of the nonnegative kernel is \((1,M,\ldots,M^q)\). The only possible nonconstant invariant degrees are positive multiples of its degree, and at its degree (1) already gives exactly \(H\). Thus the minimum recovery degree is \(1+M+\cdots+M^q\), over every field in the statement. The examples assume \(q\ge1\) and \(M\) a positive integer. They highlight why a binary degree algorithm is different from enumerating polynomial coefficients up to that degree.

For variable \(r\), membership of an index in \(J_D\) is in NP by certifying a bounded \(\beta\in\mathcal B_D\). For NP-hardness reduce binary SUBSET-SUM with weights \(a_i\) and target \(b\) to nonnegative integer variables \(t,x_1,x'_1,\ldots,x_n,x'_n\), with homogeneous weight equations
\[
          x_i+x'_i=t\quad(1\le i\le n),\qquad
                       \sum_i a_i x_i=bt .
\]
Set \(D=n+1\) and test whether column \(t\) is active. The degree is \((n+1)t\) on every admissible vector. Therefore any witness of activity has \(t=1\), each \(x_i\in\{0,1\}\), and it is exactly a subset-sum solution. The converse takes \(x'_i=1-x_i\). This reduction can be made rank one without changing its allowed integer vectors under the degree cap. Let \(w_0,\ldots,w_{\ell-1}\) be its weight rows and choose an integer base \(C>2D\max(1,\max_{ij}|(w_i)_j|)\). Replace all rows by the single row \(\sum_{i=0}^{\ell-1} C^i w_i\). For a nonnegative degree-\(\le D\) vector, every row evaluation has absolute value \(<C\). If the packed row vanishes, reduction modulo \(C\) forces \(w_0\beta=0\); dividing by \(C\) and repeating forces every row evaluation to vanish. The converse is immediate. The row is nonzero (for example an \(x'_i\) column has exactly one nonzero input row entry), and the new bits grow polynomially. Thus even weight rank one is not a substitute for fixed nullity. This is a degree-bounded hardness result, not a claim about the complexity of rational torus orbit equality using unrestricted Laurent invariants.

## 4. Exact field gap on Domokos's family and a consequence for frame readouts

Write the exponents in (3) as \((a_1,\ldots,a_q,c,b_1,\ldots,b_q)\). Then
\[
                mb_i=a_i+c\qquad(1\le i\le q).
\]
The integer relation lattice \(L\) has a sublattice \(L_0\) generated by the \(q\) rays \(a_i=m,b_i=1\) (all other coordinates zero), and the central ray \(c=m,b_i=1\) for all \(i\) (all \(a_i=0\)). The homomorphism \(\beta\mapsto a_1\bmod m\) from \(L\) is onto: the vector with every \(a_i=1\), \(c=m-1\), and every \(b_i=1\) has residue one. In the kernel, all \(a_i\) and \(c\) are multiples of \(m\), and the \(b_i\) are determined by the equations. Hence the kernel is exactly \(L_0\), the nonnegative members of that kernel are nonnegative integer sums of the rays, and \(L/L_0\simeq\mathbb Z/m\mathbb Z\).

In a nonzero residue \(j=1,\ldots,m-1\), every \(a_i\ge j\), \(c\ge m-j\), and every \(b_i\ge1\). The degree is therefore at least \(m+q+(q-1)j\), attained by setting those coordinates to their respective minima. This is precisely the non-ray family of atoms appearing in [D, Example 9.4]. In particular before degree \(m+q\), the central coordinate \(c\) is inactive. At \(m+q\) all \(q+1\) rays are admitted (their degrees are \(m+1\) and \(m+q\)), all columns become active, and \(L_D=L_0\). This same lattice persists up to degree \(m+2q-2\); there may be non-atomic multiples of its ray generators, which do not enlarge it. At \(m+2q-1\), a residue-one vector is admitted, so \(L_D=L\). Domokos already gives the geometric separating upper bound \(m+2q-1\); here the exact right stabilizer has first geometric equality at that degree.

By (2), throughout the intermediate interval the quotient on \(K\)-points is exactly the group of \(m\)-th roots of unity in \(K\), and its diagonalizable algebraic group is \(\mu_m\). Thus recovery on \(K\)-points occurs at \(m+q\) if \(K\) has no nontrivial \(m\)-th roots of unity, and otherwise at \(m+2q-1\). For \(\mathbb Q\) this is exactly the odd-versus-even distinction. The degree gap can grow with \(q\) and the missed geometric group can grow independently with \(m\). The distinction is absence of rational points of a finite residual group, not a comparison of sample accuracy.

For orientation toward exact arithmetic observations, take \(K=\mathbb Q\) as coefficient field and \(d>r\), and include the rational column span when reading a frame. Applying the separately established polynomial-frame stabilizer theorem [F] to the explicit finite monomial suite, its typical labelled fibre is the windowed rational orbit of \(G_D(\mathbb Q)\). Equality over \(\mathbb Q\) above therefore gives exact rational \(H\)-refinement at the degree in question even when the same degree cannot identify \(H\) over an algebraic closure. This application is for each fixed weight matrix and degree; it makes no limit claim with degree, dimension or coefficients changing with the frame dilation. No use of [F] is needed for the algebraic or computational statements here.
