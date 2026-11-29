# The commutative symbolic-rank boundary of faithful specialization

Let \(G_1,\ldots,G_s\in\mathrm{GL}_d(\mathbb Q(t))\) be a finite list, regular at \(t=0\) with \(G_i(0)=I\), whose signed group \(\Gamma\) is nilpotent. Functions are supplied by explicit **dense univariate** numerator and denominator polynomials over \(\mathbb Q\). Let \(n_*(\Gamma)\) be the least degree of an admissible algebraic parameter giving faithful whole-matrix specialization of this very list; admissible means that \(G_i\) and \(G_i^{-1}\) have no pole there. The group can be nonabelian, and the matrix dimension, number of generators and rational coefficient bit lengths are all input data.

Let SDIT be the commutative symbolic nonsingularity problem: given a square matrix of affine linear forms over \(\mathbb Q\) in independent **commuting** variables, decide whether its determinant is not identically zero. This is the full-rank form of commutative Edmonds' problem.

**Theorem.** The decision problem \(n_*(\Gamma)\le n\) is deterministic polynomial-time many-one equivalent to SDIT, with \(n\ge1\) supplied in binary. The reduction from SDIT uses only normalized integer polynomial generators of the form \(I+X\), with every \(X\) supported in the off-diagonal part of the first row. Their group is abelian, all \(XX'=0\), and for a pencil with \(n\) variables the output instance has \(n_*\) either \(n\) or \(n+1\). On that construction the generic nullity of the pencil is exactly the defect in the rank at degree \(n\).

In particular the decision problem has a randomized polynomial-time algorithm with one-sided error, but a deterministic polynomial-time decision for the indicated square-zero subclass would give one for commutative SDIT. The latter statement is a reduction, not a lower bound separating deterministic and randomized time. The upper reduction uses no factoring of a spectral function field and no search for a number-field point. It does not make the general semisimple faithful sample search polynomial-time.

We use the fixed faithful-specialization theorem for the optimal degree. That theorem gives its characterization by a finite rank, but does not resolve the uniform bit complexity studied here. Computing the actual unipotent log space efficiently, expressing the degree-\(n\) rank by one affine linear pencil, and encoding every affine pencil in a square-zero group are the three steps.

## 1. The exact rank to be computed

For the normalized nilpotent list, set
\[
\mathcal V=\operatorname{span}_{\mathbb Q}\{\log g:g\in\Gamma,\quad
                                          g\text{ unipotent}\}
\subseteq\operatorname{Mat}_d(\mathbb Q(t)).
\]
Here \(\log\) is the finite nilpotent logarithm. Let \(Y_1,\ldots,Y_m\) be a rational vector-space basis and choose one common denominator \(D(t)\), so that \(Z_j=D Y_j\) have polynomial entries. Write
\[
                   P_{\mathbf c}(t)=t^n+\sum_{i=0}^{n-1}c_i t^i .
\]
The \(j\)-th column of \(T_n(\mathbf c)\) contains the coefficient vectors of all the entrywise remainders \(Z_j\bmod P_{\mathbf c}\) in increasing powers \(1,t,\ldots,t^{n-1}\). Its rank over \(\mathbb Q(\mathbf c)\) will be denoted \(r_n\).

The fixed theorem gives
\[
    n_*(\Gamma)=\min\{n\ge1:r_n=m\},\qquad n_*(\Gamma)\le\max(1,m).
\tag{1}
\]
The ranks are nondecreasing: at independent distinct roots they are ranks of the stacked evaluations, with an invertible change from remainder coefficients by the Vandermonde matrix. Each extra generic point can only increase rank. Clearing the common denominator has no generic effect; it is invertible modulo the generic monic \(P_{\mathbf c}\). The semisimple part imposes no extra degree by the faithful-specialization theorem. Formula (1) involves the unipotent **kernel of the original group**, not the group one would obtain by freely adjoining all unipotent Jordan parts.

## 2. Extracting \(\mathcal V\) in polynomial bit time

All operations in this section use exact rational-function arithmetic in one variable, or ordinary rational linear algebra. A basic bound used repeatedly is as follows. A matrix over \(\mathbb Q(t)\) with polynomially many entries of polynomial-size dense degree and coefficient bit length can be put over one common polynomial denominator of polynomial-size degree and height. Polynomial minors have polynomially bounded degrees and logarithmic coefficient norms, by the determinant expansion (the factorial factor contributes only a logarithmic term). Exact rank and solving consistent systems can be performed with fraction-free or minor-based elimination in polynomial bit time; rational polynomial arithmetic and gcd in one variable are polynomial. These bounds are applied afresh to controlled-size input matrices at each step. We will maintain bases from **actual** short products or bracket words where iterative operations are used, so that we never assume arbitrary repeatedly computed pivots remain small without a bound.

### 2.1 Rational Jordan parts without iterative height growth

Fix one \(G_i\). Its monic minimal polynomial \(f(Z)\) over \(F=\mathbb Q(t)\) has degree \(h\le d\). It is obtained by the first dependence among \(I,G_i,\ldots,G_i^d\) in the \(d^2\)-dimensional matrix space over \(F\). These powers have one common denominator, a power of an input common denominator to exponent at most \(d\), and polynomial degree and coefficient bit bounds. Thus the coefficient functions of \(f\) have polynomial-size dense representations.

For \(0\le j\le h\) let
\[
                   g_j=\gcd(f,f',\ldots,f^{(j)})
\]
be monic, with derivatives in \(Z\), not \(t\). We describe an implementation with direct bounded matrices, avoiding a chain of height assumptions on successive gcd computations. In the \(h\)-dimensional algebra \(F[Z]/(f)\), the ideal generated by \(f',\ldots,f^{(j)}\) is the linear span of their products with \(Z^a\), \(0\le a<h\), reduced modulo \(f\). These are polynomially many vectors obtained by powers of a **fixed** companion matrix of degree at most \(2h\) in its rational entries, with polynomial bounds after a common denominator is chosen. If the span is zero, take \(g_j=f\). Otherwise its unique monic vector of minimum \(Z\)-degree is \(g_j\): this ideal is \((g_j)/(f)\), and a representative of degree \(<h\) is itself divisible by \(g_j\). Find the lowest degree by imposing zero high coefficients in the span and normalize the leading coefficient. This uses only polynomially many linear systems of the preceding size. We compute each \(g_j\) from the original \(f\).

Put \(q_j=g_j/g_{j+1}\) for \(0\le j<h\), with \(g_h=1\). At a root \(\lambda\) of \(f\) of multiplicity \(e\), the exponent in \(g_j\) is \(\max(e-j,0)\) because the field has characteristic zero. Hence \(q_j\) is squarefree and has precisely the roots of multiplicity \(>j\). The needed exact monic divisions are again polynomial-size: ordinary long division by a fixed monic polynomial reduces powers of bounded degree and uses only polynomially many products of its coefficient functions.

Solve for the polynomial \(S(Z)\) of degree \(<h\) by the **linear** congruences
\[
                      S(Z)\equiv Z\pmod{q_0},\qquad
                      S^{(j)}(Z)\equiv0\pmod{q_j}\quad(1\le j<h).
\tag{2}
\]
Congruence modulo a monic polynomial of degree zero imposes no condition. Over a splitting field these are exactly the Hermite conditions that \(S\) agrees with the constant \(\lambda\) on the entire local algebra at each eigenvalue \(\lambda\); by the polynomial Chinese remainder theorem they have a unique solution. Because the linear system is defined over \(F\), the unique solution lies there. The coefficient matrix is made of remainders of low-degree monomials and their derivatives under fixed \(q_j\). Their common denominators are polynomial powers of these fixed input denominators; all degrees and coefficient bit lengths are polynomial. This gives the rational semisimple part \(S_i=S(G_i)\) and the unipotent part \(U_i=S_i^{-1}G_i\). Evaluation and inverse use only products of length at most \(d\) and polynomial-size determinant minors. Computing the finite logarithm \(X_i=\log U_i\) uses powers of \(U_i-I\) up to \(d-1\), again over one controlled common denominator.

The normalized nilpotent promise can itself be tested in polynomial bit time if a total language is wanted. After checking regularity, normalization and invertibility, the fixed normalized matrix-word theorem says that the \(S_i\) commute with each other and all \(U_i\), and the nilpotent differences \(U_i-I\) are simultaneously strictly upper triangular in some basis, exactly when the normalized group is nilpotent. Check the commutators and the vanishing of the span of length-\(d\) products of the differences applied to \(\mathbb Q(t)^d\). For the latter, begin with the standard basis, repeatedly take a basis of its images under the differences, and retain actual products applied to basis vectors. Every word at each of these at most \(d\) stages has bounded length and hence polynomial bit size. The zero criterion is equivalent to a common strict flag: the descending images of all words of each length give a flag with a one-step drop by every difference, which can be refined if necessary. A NO instance can be assigned immediately to malformed data or to a list outside this normalized nilpotent class.

### 2.2 Semisimple exponent relations without a splitting field

By the fixed normalized nilpotent structure, the \(S_i\) are central in the group generated by the Jordan parts, and the \(U_i-I\) are simultaneously strictly upper triangular. We recall the trace construction of the fixed faithful-specialization theorem, now with a bit bound. Compute a basis of
\[
                            A=F[S_1,\ldots,S_s]
\]
by repeated multiplication by the generators, keeping independent actual monomials in the \(S_i\)'s. Over a common splitting field this is the diagonal algebra of functions on distinct joint eigenvalue tuples, so its dimension is at most \(d\). Thus the chosen words have length at most \(d-1\), apart from unneeded trial words of length at most \(d\), and they have polynomial bit size. The trace bilinear form on \(A\) is nondegenerate, since in its split indicator basis its diagonal entries are the positive multiplicities of the joint tuples.

For each \(i\), compute the unique \(L_i\in A\) satisfying
\[
                     \operatorname{tr}(L_i B)
                      =\operatorname{tr}(S_i'S_i^{-1}B)\quad(B\in A),
\tag{3}
\]
where now prime means derivative in \(t\). This is a polynomial-size rational-function linear system on the actual basis just obtained. In a moving eigenbasis with diagonal \(\lambda_{ij}\), the diagonal entries of \(S_i'S_i^{-1}\) in that basis are precisely \(\lambda'_{ij}/\lambda_{ij}\); the differentiated change-of-basis terms contribute a commutator with the diagonal matrix and hence zero diagonal. Equation (3) gives those entries in the split algebra. After clearing one common denominator, compare all matrix coefficients of the \(L_i\)'s to obtain a rational matrix with columns \(w_i\). For an integer exponent vector \(e\),
\[
             \sum_i e_i w_i=0\quad\Longleftrightarrow\quad
                                      \prod_iS_i^{e_i}=I.
\tag{4}
\]
Indeed the left side means all products of eigenvalues have logarithmic derivative zero, so are algebraic constants. At any place above \(t=0\) every eigenvalue of \(G_i\), hence of \(S_i\), is a unit with residue \(1\) by the specialized characteristic polynomial. Thus these constants are \(1\). This argument is only for correctness; no splitting field, place, or eigenvalue arithmetic is needed to compute (3) or (4).

### 2.3 The paired rational Lie space

Let \(\mathfrak L\) be the rational Lie algebra generated by \((w_i,X_i)\), first coordinate central, second coordinate with the ordinary matrix commutator. The group these exponentials generate under the BCH law is the original \(\Gamma\) in paired coordinates: the first coordinate determines the entire generic semisimple word by (4), and the second is its unipotent Jordan part. The rational nilpotent power property gives
\[
             \mathcal V=
          \operatorname{pr}_2(\mathfrak L\cap (0\times\operatorname{Mat}_d(F))).
\tag{5}
\]
For clarity, the power property states that a rational Lie element of a space generated in this way has some positive integer multiple whose exponential is a word in the generators. It follows by induction on the last lower-central term: length-\(c\) brackets in class \(c\) are logarithms of the corresponding group commutators, so span the last central term; after lifting a power from the quotient, clear denominators and cancel that central error. In the abelian base case, merely clear coefficients of the generator span. Thus after taking the first-coordinate kernel, (5) is the span of the logarithms of the actual unipotent words, not of all \(\log U_i\) separately.

The Lie computation is polynomial bit time. Every bracket of length at least \(d\) vanishes in the strictly triangular second space, and all brackets of length greater than one have first coordinate zero. By Jacobi, generators and repeated brackets with a single generator span the space of all brackets (expand the left argument by induction using Jacobi); for \(d=1\) keep just the central first coordinates. Iterate through the bounded lengths keeping a basis from actual nested bracket words and try bracketing these with the original generators. The commutator is rational-linear, so previously discarded dependencies do not lose any new directions. A common denominator \(D_X\) of all \(X_i\) has polynomial degree and height. A raw bracket of length at most \(d\) can be stored over \(D_X^d\), with polynomial bounds: in a nested bracket each product doubles the number of matrix terms in the worst case, adding at most a linear logarithmic height in the length, and any individual product has at most \(d\) factors. Expanded ordinary polynomial numerator arrays still have polynomial size because their degrees are bounded. Appending the first rational coordinates \(w_i\) therefore places every trial vector in one explicitly polynomial-dimensional rational coefficient space. At most polynomially many independent raw vectors and bracket trials are used. Ordinary rational linear algebra for (5) then yields a basis of \(\mathcal V\), with a dense common denominator and numerators of polynomial degree and bit length. This proves the full input-to-\(Z_j\) bound, without arithmetic in number fields.

## 3. The upper reduction: one affine pencil via the companion system

Use (1); return the constant nonsingular answer if \(n\ge\max(1,m)\), and return the fixed singular answer on a malformed or rejected input. In all other cases \(n\le m\), so the numeric degree of the modulus is polynomial even though supplied in binary. If \(n d^2<m\), there are too few observation rows and we can also return the fixed singular answer.

Let \(\delta\) bound the dense degrees of all entries of \(Z_j\). Write \(a_{i j k}\in\mathbb Q\) for the coefficient of \(t^k\) of entry \(i\) in \(Z_j\), where \(1\le i\le d^2\) vectorizes the matrices. The companion \(C(\mathbf c)\) acts on the ordered coefficient basis \(1,t,\ldots,t^{n-1}\) by multiplication by \(t\) modulo \(P_{\mathbf c}\); its shift columns are constant, and its last column is \((-c_0,\ldots,-c_{n-1})^{\mathsf T}\).

For an input column of coefficients \(u\in\mathbb Q(\mathbf c)^m\), introduce \(n\)-vectors \(z_{i,k}\) for \(0\le k\le\delta\). The following Horner recurrence is an affine-pencil system:
\[
           z_{i,k}-C(\mathbf c)z_{i,k+1}
                    = e_0\sum_j a_{i j k}u_j,\qquad
                    z_{i,\delta+1}=0.                     \tag{6}
\]
Then the stacked vector \((z_{i,0})_i\) is exactly \(T_n(\mathbf c)u\). Write (6) as \(B(\mathbf c)z=K u\) and let \(\Pi z=(z_{i,0})_i\). In the order of decreasing \(k\), \(B\) is block triangular with identity diagonal blocks. In particular it is invertible for every coefficient specialization, including repeated-root moduli. Thus
\[
 \operatorname{rank}
 \begin{pmatrix}B(\mathbf c)&-K\\ \Pi&0\end{pmatrix}
          =\dim B+\operatorname{rank}(\Pi B(\mathbf c)^{-1}K)
          =\dim B+r_n,                                    \tag{7}
\]
by block elimination. Every entry of the displayed matrix is affine linear in the commuting coefficients \(\mathbf c\). Its size and rational bit lengths are polynomial. One does not expand the polynomial entries of \(T_n\) in all the coefficient variables.

Testing that the rectangular matrix in (7) has full column rank reduces to one square symbolic determinant. If there are more rows than columns, append the required number of columns of fresh independent variables. When the original columns are dependent, they remain dependent over the larger rational function field. When independent, some standard basis columns complete them, so the appended generic determinant is not identically zero. If there are fewer rows than columns, use the fixed singular answer. This is a single polynomial-time many-one reduction to affine SDIT. The usual finite-grid polynomial zero bound for a nonzero determinant then yields the randomized one-sided decision: choose integers independently from a grid larger than twice the determinant-degree bound, evaluate and test exact nonsingularity. Identically singular matrices never accept.

## 4. The reverse reduction: every affine pencil is a specialization kernel

Take an arbitrary \(r\times r\) pencil in \(\nu\ge1\) commuting variables:
\[
                                 L(\mathbf c)=A+\sum_{i=0}^{\nu-1}c_i B_i .
\]
A pencil with no variables can be made one-variable by adding an unused variable. Work over \(\mathbb Q\), and let \(V\) consist of vector polynomials \(q(t)=\sum_{i=0}^{\nu}v_i t^i\), \(v_i\in\mathbb Q^r\), satisfying the single **stack of constant rational linear relations**
\[
                                 A v_\nu+\sum_{i=0}^{\nu-1}B_i v_i=0.
\tag{8}
\]
Compute a rational basis of \(V\) and, independently, the extra one-coordinate space \(W=\operatorname{span}_{\mathbb Q}\{1,t,\ldots,t^{\nu-1}\}\). Embed \(t(V\oplus W)\) into row \(1\) off its diagonal in dimension \(r+2\). For every basis element \(X(t)\) of this row space, clear constant rational denominators and make a generator \(I+X(t)\). All labels are dense integer polynomials of degree at most \(\nu+1\). They are normalized and commute, because any two row directions multiply to zero. Their actual unipotent logarithm space is exactly the prescribed row space. Constructing it is ordinary rational linear algebra with polynomial bit bounds, not symbolic rank.

At the generic degree-\(\nu\) modulus \(P_{\mathbf c}=t^\nu+\sum_i c_i t^i\), the factor \(t\) is a unit (the independent constant coefficient \(c_0\) is nonzero in the rational function field). The extra coordinate \(W\) is observed injectively. A degree-at-most-\(\nu\) vector \(q\) is divisible by \(P_{\mathbf c}\) precisely when \(q=P_{\mathbf c}v\) with constant vector \(v\) over \(\mathbb Q(\mathbf c)\). Thus \(v_\nu=v,\ v_i=c_i v\); plugging into (8) yields \(L(\mathbf c)v=0\). This correspondence is a vector-space isomorphism between the kernel of the degree-\(\nu\) observation and the generic kernel of \(L\). It proves the claimed defect identity, not just a decision reduction.

For any degree below \(\nu\), \(W\) alone has more dimensions than its output row coordinate in that field or quotient. At degree \(\nu+1\), after the generic invertible factor \(t\) is removed, all the source polynomials have smaller degree than the modulus, so the observation is injective. It follows from (1) that
\[
                n_*=\begin{cases}
                    \nu,&\det L\not\equiv0,\\
                    \nu+1,&\det L\equiv0 .
                    \end{cases}                           \tag{9}
\]
The multiplication by \(t\) enforces normalization at zero; it need not be invertible at every actual sample and is used only on the nonempty generic open. No required point is taken at \(t=0\). The dummy coordinate gives the exact one-step dichotomy. The two reductions are therefore deterministic many-one reductions even when the threshold question is restricted to the common square-zero row subclass.

## 5. Two consequences and limits

**A constructive arithmetic point in the unipotent case.** If the original normalized group is wholly unipotent, there is no additional semisimple part to preserve. Once an admissible degree \(n\) with \(r_n=m\) is desired, one can find a faithful degree-\(n\) parameter with polynomial-bit minimal-polynomial coefficients by an elementary Eisenstein grid, as long as \(n\) is polynomially bounded (in particular \(n=n_*\)). Choose a nonzero \(m\)-minor of \(T_n\); it has total coefficient-variable degree at most \(m\delta\) by (6), with the empty minor interpreted as \(1\). Multiply it by \(\operatorname{Res}_t(P_{\mathbf c},D_0)\), where \(D_0\) contains all input poles and any denominators used to represent the log-space basis. This is a nonzero polynomial; the resultant degree in \(\mathbf c\) is at most \(\deg D_0\), by the product over roots of the fixed polynomial \(D_0\) including multiplicities. The fixed rational coefficients and denominator heights are polynomial. Substitute \(c_0=2+4x_0\) and \(c_i=2x_i\) for \(i>0\); this invertible affine parametrization preserves nonzero polynomials. For integer \(x_i\) the monic modulus is Eisenstein at \(2\). On a grid of size greater than twice the above total degree bound, a random sample has both properties with probability at least one half (a constant zero-degree case uses any grid point). One checks full rank and coprimality exactly at the sample. This proves a randomized efficient search with expected polynomial trial count once such \(n\) is supplied. It does not assert such a search at optimal degree for groups with semisimple directions, where the arithmetic certificate of the fixed theorem remains separate.

**The word “commutative” cannot be dropped.** Consider the familiar \(3\times3\) skew pencil
\[
              \begin{pmatrix}0&a&b\\-a&0&c\\-b&-c&0\end{pmatrix}.
\]
Over commuting variables its rank is two. Yet replacing \(a,b,c\) by \(2\times2\) blocks \(I,\operatorname{diag}(1,-1),\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\), respectively, gives an invertible \(6\times6\) matrix. The first two block equations express the first two coordinates through the third, and the last equation is an invertible commutator of the two noncentral blocks. On applying §4 the commutative defect at degree three is one and the square-zero group has \(n_*=4\). An algorithm for noncommutative rank or invertible matrix substitutions cannot by itself substitute for the scalar symbolic test.

The results concern a fixed one-parameter representation under admissible evaluation, not arbitrary faithful representations of the same abstract group. The degree test is uniform for dense univariate input; huge exponents encoded only in binary in sparse rational functions are not covered by the upper reduction. Exact qualitative injective specialization and the generic rank principle are prior. The added conclusions are the uniform input-to-rank construction and the exact deterministic reduction boundary, including the square-zero converse.
