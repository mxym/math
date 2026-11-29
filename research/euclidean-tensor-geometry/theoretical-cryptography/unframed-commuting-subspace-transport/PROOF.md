# Exact unframed subspace transport under commuting matrices

A framed condition \(GU_0=V_0\) specifies the images of individual basis vectors. Here the observed objects are only the subspaces \(U=\operatorname{im}U_0\) and \(V=\operatorname{im}V_0\); we ask whether the **whole image subspace** is \(V\), not whether the orbit of a point belongs to a larger target subspace. These distinctions are essential.

**Theorem.** Let \(A_1,\ldots,A_k\) be pairwise commuting rational \(d\times d\) matrices, and let \(U,V\le\mathbb Q^d\) be rational subspaces given by bases.

1. If the generators are invertible, the complete set
   \[
      \{n\in\mathbb Z^k:A_1^{n_1}\cdots A_k^{n_k}U=V\}
   \]
   is either empty or a single affine integer lattice, and its offset and basis can be computed in deterministic polynomial bit time for variable \(k,d\). A rational commuting-matrix membership instance of polynomial dimension can be constructed without forming a large exterior power or a common splitting field.
2. Allow arbitrary singular generators and require \(n\in\mathbb Z_{\ge0}^k\). A complete description is a union of at most \((d+1)^k\) strata, each a fixed set of small coordinates and an affine lattice intersected with a translated positive orthant in the other coordinates. Each specified stratum is computable in deterministic polynomial bit time. For fixed \(k\) the whole description and a witness when one exists are computable in polynomial bit time. For one generator this describes the exact finite transient plus the arithmetic-progression part, including a possible singleton tail.
3. For variable \(k\) the nonnegative decision problem is NP-complete. Hardness holds already with \(d=2\), the fixed lines \(\langle(1,0)\rangle,\langle(3,1)\rangle\), and all generators strictly positive symmetric doubly stochastic rational matrices with eigenvalues \(1\) and a number in \((1/2,1)\). Thus neither the ambient dimension nor ill-conditioning is required for this lower bound.

There is a polynomial-dimensional **algebraic quotient representation** behind item 1. For a faithful commutative rational matrix algebra \(R\subseteq\operatorname{Mat}_d(\mathbb Q)\) and a fixed \(U\), let \(B=\{r\in R:rU\subseteq U\}\), with \(R\) and \(B\) unital. If \(J=\operatorname{rad}R\), \(S=R/J\), and \(T\) is the image of \(B\) in \(S\), the reductive part of the representation has dimension
\[
 \dim_{\mathbb Q}\ker\bigl(\mu:S\otimes_T S\longrightarrow S\bigr)
      \ \le\ d(d-1)
\]
where \(\mu\) is multiplication. Its algebraic kernel, together with an additive nilpotent quotient, is exactly the stabilizer \(B^\times\). The quadratic reductive bound is sharp **as a faithful algebraic representation bound** by the established type-\(A\) symmetric rank theorem [H], realized by this transporter construction. It is not a lower bound for the running time of the decision problem or for the dimensions of all conceivable reductions on a particular generated subgroup.

The constructive matrix membership subroutine is [BBCIL, Theorem 1.2], along with ordinary polynomial-time integer normal forms and fixed-dimensional integer programming. The new reduction is from unframed transport to that standard subroutine. The point-to-subspace problem of [COW] and [BV] is a different reachability question; the theorem here does not resolve it.

## 1. Transporters are unit cosets

First assume all generators invertible and \(\dim U=\dim V\); if the two dimensions differ, the answer is empty immediately. The zero-dimensional ambient space is trivial, and we may suppose \(d\ge1\). Work in the unital commutative algebra \(R=\mathbb Q[A_1,\ldots,A_k]\subseteq\operatorname{Mat}_d(\mathbb Q)\). The algebra contains the inverse of any of its elements that is invertible as a matrix, by Cayley–Hamilton. It has rational dimension at most \(d^2\). A basis of word matrices is computed by starting with the identity, extending the span by multiplication by each generator, and retaining independent columns until the span is stable. Every retained word has length at most \(d^2\). All coordinates and structure constants are computed by rational elimination.

Let \(L=\{r\in R:rU\subseteq V\}\) and \(B=\{r\in R:rU\subseteq U\}\). Both are computable rational linear subspaces: apply a basis of annihilating covectors of the target to \(r\) on a basis of \(U\). The second is a subalgebra containing 1. One can find an invertible \(g_0\in L\), or certify that none exists, deterministically in polynomial bit time. Over an algebraic closure, commuting matrices are simultaneously triangularizable. Their diagonal positions define finitely many linear characters on \(R\), not necessarily distinct. A matrix in \(R\) is invertible if and only if all these diagonal evaluations are nonzero. If \(L_0,\ldots,L_{b-1}\) is a basis of \(L\), use the trial family
\[
                 M(t)=L_0+tL_1+\cdots+t^{b-1}L_{b-1}.
\]
A diagonal evaluation not identically zero on \(L\) is a nonzero polynomial on this family, because the coefficients appear at distinct degrees. Consequently either some character vanishes identically on \(L\) and no transporter unit exists, or \(\det M(t)\) is nonzero of degree at most \(d(b-1)\). Testing the integer values from 0 to this degree finds a good one, using only ordinary rational determinants. The empty-basis case \(L=0\) has no unit. The splitting argument proves the bound; the algorithm does not construct the triangular basis.

This unit \(g_0\) need not be a word in the generators. Because the dimensions match, \(g_0U=V\). For an arbitrary \(g\in R^\times\),
\[
                  gU=V\quad\Longleftrightarrow\quad
                  g_0^{-1}g\in B^\times.                        \tag{1}
\]
In fact \(g_0^{-1}g\in R^\times\) and preserves \(U\) into itself if and only if it preserves \(U\) onto itself. Its inverse also preserves \(U\), so \(B\cap R^\times=B^\times\). This explains why the solution is one affine lattice in the group case, but does not by itself calculate the lattice: the stabilizer is a subalgebra unit group, not a listed finitely generated matrix subgroup.

## 2. A small faithful representation of the quotient

We give the representation over \(\mathbb Q\), without calculating any Galois extension. For the proof one may extend scalars to the algebraic closure. Simultaneous triangularization identifies the radical \(J\) with the elements having all diagonal entries zero. Its powers vanish by exponent \(d\), and the quotient \(S\) is a finite étale algebra of dimension at most \(d\): in split coordinates it consists of all functions on the distinct diagonal characters of \(R\). To see the last assertion, a subalgebra of functions on a finite set is the full algebra of functions constant on its equivalence classes of equal evaluations. Over an infinite field one can choose a linear combination that separates the distinct classes and apply one-variable polynomial interpolation to it. The trace form \((x,y)\mapsto\operatorname{Tr}_{\mathbb Q^d}(xy)\) has exactly \(J\) as its kernel: after splitting it is the dot product on those independent diagonal functions with their positive integer multiplicities. Thus \(J\) is computed by rational linear algebra. Write \(J_B=B\cap J\), and let \(T\subseteq S\) be the image of \(B\); it is also finite étale.

**The finite étale part.** Form the multiplication map and its kernel
\[
              \mu:S\otimes_T S\longrightarrow S,\qquad I=\ker\mu .
\]
The tensor product is a finite rational algebra constructed as the quotient of \(S\otimes_{\mathbb Q}S\) by the linear span of \(st\otimes u-s\otimes tu\), for basis choices of \(s,u\in S,t\in T\). Those relations generate an ideal by commutativity, and the displayed linear span is the entire balanced relation subspace by trilinearity. All tables and \(I\) are obtained by rational elimination and multiplication. An element \(s\in S^\times\) acts invertibly on \(I\) by multiplication by \(s\otimes s^{-1}\). If \(I=0\) omit this factor.

To check its kernel, after scalar extension write \(S\) as the algebra of functions on the finite set \(X\) of its geometric characters. The inclusion \(T\subseteq S\) is pullback along a surjection \(f:X\to Y\) to the characters of \(T\). The balanced product consists of functions on \(X\times_Y X\); multiplication is restriction to the diagonal. Thus \(I\) is the off-diagonal coordinate ideal. On a pair \(x\ne x'\) in a common fibre, the action is multiplication by \(s(x)/s(x')\). All these ratios are 1 precisely when \(s\) is a pulled-back invertible function on \(Y\), that is a unit of \(T\). This identifies the kernel after algebraic closure and hence over \(\mathbb Q\). In particular it uses matched characters above the same point of \(Y\), not arbitrary pairings of separate embeddings. If the fibre sizes are \(m_y\), then \(\dim I=\sum_y m_y(m_y-1)\le d(d-1)\). The argument includes singleton fibres and the zero representation of the trivial quotient.

**The nilpotent part.** The commuting rational Jordan–Chevalley decompositions supply a canonical section \(S\to R\). In fact the semisimple parts of elements of \(R\) are rational polynomials in the elements; they commute, and sums and products of commuting semisimple matrices are semisimple. They therefore form a subalgebra mapping isomorphically onto \(S\), with nilpotent complementary ideal \(J\). The same construction for each element of \(B\) stays in \(B\), since the polynomial is rational. Hence \(B\) is precisely its lifted semisimple part from \(T\), plus \(J_B\). For \(g\in R^\times\) with semisimple lift \(g_s\), write \(u_g=g_s^{-1}g\in1+J\). The finite power series
\[
                     \log u_g=\sum_{h=1}^{d-1}
                          \frac{(-1)^{h+1}}h(u_g-1)^h
\]
is an isomorphism of \(1+J\) with the additive vector group \(J\), with inverse the finite exponential. Commutativity is used in the identity \(\log(u_g u_{g'})=\log u_g+\log u_{g'}\) and in the multiplicative decomposition. Thus \(g\mapsto\log u_g\bmod J_B\) is an additive observation of a multiplicative variable. Its vanishing means exactly \(u_g\in1+J_B\): both finite series stay in \(B\). Encode a class \(w\in J/J_B\) as a square-zero shear matrix on \(\mathbb Q\oplus (J/J_B)\), for example \((a,v)\mapsto(a,v+aw)\); composition adds the classes. Omit this block if the quotient is zero.

Combining the two blocks gives a rational homomorphism \(\Psi:R^\times\to\mathrm{GL}_D\), \(D\le d(d-1)+1+\dim J/J_B\), with kernel \(B^\times\). Indeed the finite étale block requires \(\bar g\in T^\times\), which says precisely that the semisimple lift belongs to \(B^\times\), and the other requires its unipotent part in \(1+J_B\). These identities also hold after extending scalars, giving the stated algebraic representation of the quotient. This represents the quotient, not the ambient exterior action on \(\bigwedge^{\dim U}\mathbb Q^d\).

## 3. Effective calculations and extraction of the exponent lattice

Only \(\Psi(A_i)\) and \(\Psi(g_0)\) need to be written explicitly. All the preceding bounded-dimensional algebras, ideals, tensor products and linear maps use polynomially many rational operations of controlled bit size. Here are details where the bit bound is significant.

A common positive denominator for all input matrices has bit length at most the sum of their entry sizes. Thus all word matrices of lengths at most \(2d^2\) can first be expressed with powers of one denominator and integer entries of polynomial bit length, using the usual matrix norm bound for products. This covers the basis of \(R\) and its multiplication table. Selection of pivots, kernel/image bases, tensor tables, and quotients can all be performed by exact rational elimination on explicit matrices of polynomial dimensions and entry bit lengths; determinant bounds give polynomial sizes for their outputs. Taking an inverse of a known matrix unit likewise has polynomial bit cost. All denominators in this calculation refer only to short algebra operations, not to unknown powers of the generators.

For completeness one can compute the rational semisimple part of each of the \(k+1\) needed input units by a one-element polynomial calculation, with the following explicit bound mechanism. For \(a\in R\), work in \(\mathbb Q[a]\), using its minimal polynomial \(p\) found by linear dependence of \(1,a,\ldots,a^d\). Let \(f=p/\gcd(p,p')\) be its squarefree part. Then \(f(a)\) is nilpotent and \(f'(a)\) is a unit in \(\mathbb Q[a]\). Write \(f(a+z)-f(a)=zG(z)\), where \(G(0)=f'(a)\). This power series has a unique inverse \(z=U(Y)\) near zero. In the truncated algebra one may use the usual formal reversion formula
\[
                     [Y^h]U(Y)=\frac1h[z^{h-1}]G(z)^{-h}.
\]
Alternatively the equations of successive coefficients give the same inverse. Evaluate the terms through \(h=d-1\) at \(Y=-f(a)\). Then \(a+U(-f(a))\) is annihilated by squarefree \(f\) and differs from \(a\) by a nilpotent polynomial in \(a\); it is the semisimple part. In the formula use the truncated binomial expansion of \((G(z)/G(0))^{-h}\) to order \(h-1\). For \(h\le d-1\), each coefficient is a bounded-degree polynomial in the entries of the coefficients of \(G\) and the inverse of \(G(0)\) (using the multiplication table), with at most polynomially many sequential polynomial multiplications, degrees \(O(d)\) in the algebra elements, and logarithmic coefficient sums \(O(d\log(d+1))\) before the algebra products. The inverse of \(G(0)\) is obtained by rational linear algebra. Clearing one denominator for these elements and the fixed multiplication table bounds all powers to order \(O(d)\) and their sizes polynomially: each multiplication increases the log of an absolute norm and the log of the corresponding common denominator by at most the sum of the operand bounds plus a polynomial table bound. One may implement the truncated computations by successive multiplication by fixed polynomials, rather than unrestricted iterated squaring or a general circuit. This proves a polynomial bit bound for this realization of Jordan–Chevalley. Finite \(\log\) uses at most \(d-1\) powers by the same argument.

By (1) the exact transported exponent vectors are the solutions of
\[
          \prod_{i=1}^k \Psi(A_i)^{n_i}=\Psi(g_0).                \tag{2}
\]
Every matrix in (2) is rational, invertible and commutes with all the others; the target comes from the same homomorphism, even though \(g_0\) itself was not assumed generated. The constructive commuting-group membership theorem [BBCIL, Theorem 1.2] returns the exact affine lattice of **all signed integer solutions** in deterministic polynomial bit time. If both blocks of \(\Psi\) are absent it is the trivial homomorphism and every integer vector is a solution. For nonnegative solutions in the invertible case, apply the inequalities \(n_i\ge0\) to the affine lattice only after computing it. In lattice parameters they are a polynomial-size integer linear program; its number of variables is at most \(k\). For fixed \(k\) Lenstra's theorem applies. For variable \(k\) feasible integer linear inequalities admit a certificate of polynomial bit length [P]; this is enough for NP, without evaluating a huge powered matrix.

This is a different use of the ordinary matrix membership theorem from the framed orbit statement [BBCIL, Theorem 1.3]. Framed orbit equality sends each given source column to a particular target column. Testing an invertible change of target basis by brute force would neither give (2) nor ensure polynomial size. Exterior powers do give a conceptually simple alternative, by moving the Plücker line. For fixed subspace dimension or codimension their size can be polynomial. For unrestricted dimension it is binomial—in particular exponential near \(d/2\)—whereas the representation above is polynomial in all dimensions.

## 4. Singular factors and two-sided intersection

For \(n\in\mathbb Z_{\ge0}^k\), partition each exponent into the \(d\) cases \(n_i=0,\ldots,d-1\) and the case \(n_i=d+m_i\) with \(m_i\ge0\). Fix one stratum and let \(H\) be its set of high indices. Put
\[
       W=\bigcap_{i\in H}\operatorname{im} A_i^d,\qquad
       U'=\Big(\prod_{i\in H}A_i^d\Big)
                \Big(\prod_{i\notin H}A_i^{n_i}\Big)U .
\]
For \(H=\varnothing\) use the full ambient space for \(W\). By commutation, \(U'\subseteq W\), and each high-index \(A_i\) preserves every stable image. Its restriction to its own stable image is invertible, and its restriction to the finite-dimensional invariant subspace \(W\) is injective, hence invertible. The image for this stratum is therefore exactly \(\prod_{i\in H}(A_i|_W)^{m_i}U'\). If \(V\not\subseteq W\) or \(\dim U'\ne\dim V\), discard the stratum. Otherwise solve the invertible equality problem on \(W\), then impose \(m_i\ge0\). If \(W=0\), both admissible subspaces are zero and the restrictions give all high exponents. If no indices are high there are no free exponents and one directly checks the subspace equality. All matrices used in this reduction have bounded powers \(d\) and hence polynomial written bit length.

The number of strata is bounded by \((d+1)^k\); for fixed \(k\) the earlier procedures give all their affine lattices and one may test the orthants in polynomial time. With arbitrary \(k\) guess only the stratum and the small certificate for its affine lattice inequalities. This verifies membership in NP. In the cyclic singular case all \(n<d\) are tested directly, and for \(n\ge d\) an affine lattice in one variable intersects the positive half-line, giving either nothing, a singleton, or one progression. This includes cases where the input dimensions differ but the stable image of \(U\) has the required dimension.

The same method treats equality between two unframed image subspaces under separate nonnegative exponent lists, provided the **combined** generator family commutes. After fixing high/low strata on both sides, let \(W_L,W_R\) be their stable ambient images and \(U',V'\) the truncated subspaces. A common final subspace must lie in \(W_L\cap W_R\). The high generators on one side are invertible on its own stable ambient space and preserve that intersection; thus a product takes its truncated subspace into the intersection if and only if the truncated subspace was already there. Discard the other strata and restrict both sides to \(W_L\cap W_R\). Move the second product of invertible factors to the first side with inverse generators and use (2), with the two nonnegative exponent constraints restored in the lattice parameters. This is a genuine statement about collectively commuting families, not arbitrary semigroup intersection.

## 5. Fixed-endpoint hardness with positive stochastic generators

We give an exact-cover reduction for the variable-generator case. Let there be \(h\ge1\) ground elements and a list of nonempty sets (even 3-sets suffice). Choose distinct odd primes \(p_1,\ldots,p_h\) of polynomial magnitude by deterministic sieving, and put \(P=\prod_i p_i\), \(N=1+8hP\). Choose the unique \(c_i\in\{1,\ldots,p_i-1\}\) with \(2c_i(P/p_i)\equiv-1\pmod{p_i}\), and set
\[
                    e_i=2c_i P/p_i,\qquad a_i=\frac{N}{N+e_i}.
\]
The rational \(a_i\) is a unit at 2 because \(N\) and \(N+e_i\) are odd. It is a unit at every labelled prime except \(p_i\), where its valuation is strictly negative: \(N\equiv1\pmod{p_j}\), and \(e_i\equiv0\pmod{p_j}\) for \(j\ne i\). We never need to factor \(N+e_i\) or compute its valuation magnitude. Also \(e_i<2P\) so \(a_i>1-1/(4h)\), and the product \(a=\prod_i a_i>3/4\). A set \(C\) is represented by \(r_C=\prod_{i\in C}a_i\in(3/4,1)\); include one sentinel \(r_0=1/(2a)\in(1/2,2/3)\). All these rationals have polynomial bit length. The product equation
\[
                      r_0^{n_0}\prod_C r_C^{n_C}=1/2             \tag{3}
\]
has a nonnegative integer solution precisely for exact covers. At 2 it requires \(n_0=1\). At \(p_i\) the remaining equality to \(a\) requires \(\sum_{C\ni i}n_C=1\), after division by the one fixed nonzero valuation of \(a_i\). Since each set is nonempty, these conditions force each used exponent to be 1, and every exact cover plainly gives equality of the rationals in (3), including at their other primes.

For \(0<r<1\) use the matrix
\[
                  A(r)=\frac12
                       \begin{pmatrix}1+r&1-r\\1-r&1+r\end{pmatrix}.
\]
These generators commute, are symmetric and doubly stochastic, and are entrywise strictly positive. Their eigenvectors are \(e_+=(1,1)\) and \(e_-=(1,-1)\) with eigenvalues \(1,r\). The initial line \(\langle(1,0)\rangle=\langle e_++e_-\rangle\) maps to \(\langle e_++(\prod r^{n})e_-\rangle\). It equals \(\langle(3,1)\rangle=\langle e_++\tfrac12 e_-\rangle\) exactly under (3). This proves the promised NP-hardness, with no spectral ratio below \(1/2\). The familiar prime-label subset-product encoding of exact cover is not a new hardness theorem for scalar product membership. The even offsets and sentinel implement it here with both endpoint lines fixed, strictly positive normalized matrices, and the spectral constraint.

## 6. Sharp size of the algebraic semisimple representation

For clarity, the representation size is not an algorithmic hardness statement. Let \(K/\mathbb Q\) be a degree-\(d\) field whose normal closure acts as the full symmetric group on its \(d\) embeddings. Realize \(R=K\) in its regular representation on \(\mathbb Q^d\), generated by multiplication by a primitive element. For the line spanned by 1 the unital stabilizer algebra \(B\) is just \(\mathbb Q\): a field element preserves this line exactly when it is rational. Here \(J=0,S=K,T=\mathbb Q\), and the quotient algebraic torus has character lattice
\[
                        \{(v_1,\ldots,v_d)\in\mathbb Z^d:
                                                   \sum_i v_i=0\}
\]
with the natural \(S_d\) action. This is the \(A_{d-1}\) root lattice, not its dual and not the character lattice of the norm-one kernel. By [H, Theorem 3.4 and Table 2 in the arXiv paper], its symmetric rank (least size of an invariant generating set of the character lattice) is \(d(d-1)\), equal to the least dimension of a faithful rational representation of the torus. In this instance the off-diagonal representation of Section 2 uses exactly the \(d(d-1)\) character differences, so attains that established lower bound as an explicit transporter quotient. Such \(S_d\) fields exist in every degree \(d\ge2\); for instance one may prescribe squarefree reduction types \(d\), \((d-1,1)\), and \((2,1,\ldots,1)\) at distinct sufficiently large primes and use coefficient CRT (the degree-2 case is immediate). The first gives irreducibility, the second a transitive stabilizer of a point in the already transitive group, and the third a transposition; 2-transitivity and a transposition generate the full symmetric group. We use this only for existence of the sharp examples, not to generate a field for the algorithm.
