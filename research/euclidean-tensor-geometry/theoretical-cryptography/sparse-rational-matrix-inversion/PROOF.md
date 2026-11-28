# Exact inversion of sparse rational functions on rational matrices

Let \(A\in M_n(\mathbb Q)\) have explicit rational entries, and let \(R(X)=P(X)/Q(X)\) be a nonconstant rational function. The polynomials \(P,Q\in\mathbb Q[X]\) are given as lists of nonzero terms with binary exponents, and \(Q\ne0\). There is no assumption that the displayed numerator and denominator are coprime. An admissible inverse is a rational matrix \(B\) such that \(Q(B)\) is invertible and \(P(B)Q(B)^{-1}=A\). This domain convention uses the displayed denominator; cancelling a common factor could enlarge the domain and is deliberately not done.

**Theorem.** There is a deterministic algorithm, polynomial in the bit length of the input, that computes the number of admissible inverses up to conjugacy by the rational invertible matrices commuting with \(A\). The count is finite. For an index in the range of this count, a representative of the indexed class is computed in polynomial bit time as a rational arithmetic straight-line program. The indexing uses an explicit order on elementary-divisor profiles; the algorithm also ranks such profiles. In particular it decides whether a rational solution exists, for arbitrary \(A\), including repeated eigenvalues and nilpotent parts. No computational bound here presumes a dense expansion of \(P,Q\) or of a composition with either one. The same algorithm decides whether there are infinitely many actual rational solutions; in the finite case it gives their exact number.

For the monomial \(R(X)=X^m\) with positive binary \(m\), representatives can instead be output as ordinary rational matrices in polynomial bit time. For a general sparse polynomial, however, even a unique solution may require exponentially many bits in ordinary rational notation.

The bit model permits rational constants in the straight-line programs, and divisions only by expressions proved nonzero. It does not require evaluation of those programs in polynomial bit time. The output is a class count, not the number of actual matrices in a class. The claims concern abstract rational matrices, not positivity-constrained matrix roots.

## 1. Spectral candidates from a low-degree sparse factorization

Throughout, the elementary divisors of a linear operator over \(\mathbb Q\) specify its rational similarity class. An elementary block of type \((H,k)\) is the cyclic module \(\mathbb Q[X]/(H^k)\) with \(X\) acting by multiplication, where \(H\) is monic irreducible. Factor the characteristic polynomial of \(A\) into monic irreducible polynomials \(f\). For each \(f\), write \(d=\deg f\), let \(E=\mathbb Q[\alpha]\) for \(\alpha=[T]\) in \(\mathbb Q[T]/f\), and let \(c_{f,j}\) be the number of elementary divisors \(f^j\) of \(A\). These counts and a bit-polynomial rational basis realizing the elementary blocks are computed in Section 4.

Find all monic irreducible factors \(h\) over \(E\) of
\[
                       P(X)-\alpha Q(X)
\]
of degree \(s_h\le\lfloor n/d\rfloor\), together with their multiplicities \(e_h\). The expression has polynomial sparse encoding size. It is not the zero polynomial, since \(R\) is nonconstant. The uniform-in-number-field theorem of Lenstra on factors of bounded degree of lacunary polynomials applies, with degree cutoff bounded by \(n\). To match its field presentation exactly, multiply \(\alpha\) by a positive common denominator \(D\) of the coefficients of the monic rational polynomial \(f\). Then \(D^d f(T/D)\) is monic integral with polynomially many bits, and uses the generator \(D\alpha\); converting the coefficient coordinates is polynomial.

For a root \(\beta\) of \(h\) let \(E_h=E[\beta]\). Retain only the factors with \(Q(\beta)\ne0\). This test does not require evaluating a large power in \(E_h\): use the same low-degree factorization for \(Q\) and discard the common factors. For a retained factor, \(\alpha=R(\beta)\in\mathbb Q(\beta)\), so
\[
                  E_h=\mathbb Q(\beta),\qquad [E_h:\mathbb Q]=d s_h.
\]
The minimal polynomial \(H\) of \(\beta\) over \(\mathbb Q\) equals the norm polynomial \(\operatorname{N}_{E/\mathbb Q}(h)\). Indeed the norm is monic of degree \(ds_h\), vanishes at \(\beta\), and that is its degree over \(\mathbb Q\). The norm is computed as the determinant of multiplication by \(h\) on \(E[X]\), of dimension \(d\) over \(\mathbb Q[X]\); its degrees and coefficient bits are polynomial.

The resulting \(H\)'s are distinct. For fixed \(\alpha\), any two conjugates \(\beta,\beta'\) under rational Galois action with \(R(\beta)=R(\beta')=\alpha\) are conjugate by an automorphism fixing \(\alpha\), hence have the same factor \(h\) over \(E\). For different \(f\), the image under \(R\) has a different minimal polynomial, so a rational \(H\) cannot occur twice. Conversely the minimal polynomial of any eigenvalue \(\beta\) of an admissible solution is one of the retained \(H\)'s (after moving \(R(\beta)\) to the chosen embedding of \(E\)). This follows because \(\deg_{\mathbb Q}\beta\le n\), \(R(\beta)\) is an eigenvalue of \(A\), and \(\mathbb Q(R(\beta))\subseteq\mathbb Q(\beta)\). Nothing in this calculation expands \(f(R(X))\).

## 2. Exact block transport, including ramified critical points

For a retained \(h\), everything depends on its degree \(s_h\) and its multiplicity \(e=e_h\) in \(P-\alpha Q\). The latter is exactly the vanishing order of \(R(X)-\alpha\) at \(\beta\): \(Q(\beta)\ne0\) and \(h\) is separable in characteristic zero. The multiplicity can be used in binary and capped at \(n+1\) in block computations.

Consider a source elementary block \((H,k)\) with \(d s_h k\le n\). Use the \(\mathbb Q\)-algebra
\[
                       \mathcal R=E_h[Y]/(Y^k),\qquad X=\beta+Y .
\]
Multiplication by \(X\) is a cyclic rational block of type \(H^k\). In fact \(H(\beta+Y)\) has a simple zero in \(Y\), and the minimal polynomial of \(X\) is precisely \(H^k\): any annihilator is divisible by \(H\), and the order in \(Y\) of a polynomial multiple with exact \(H\)-multiplicity \(j\) is exactly \(j\) unless truncated to zero. The matching dimension then gives the cyclic identification.

Because \(Q(\beta+Y)\) is a unit in \(\mathcal R\), the action of \(R(X)\) is multiplication by \(\alpha+\nu\), where \(\nu=Y^e u(Y)\) with \(u\) a unit if \(e<k\), and \(\nu=0\) if \(e\ge k\). If the latter occurs, regard each monomial \(Y^j\), \(0\le j<k\), as a chain of length one. Otherwise, for each \(0\le j<e\), the chain
\[
                  Y^j,\quad \nu Y^j,\quad \ldots,\quad
                        \nu^{\ell_j-1}Y^j,\qquad
                  \ell_j=1+\left\lfloor\frac{k-1-j}{e}\right\rfloor
\]
has least nonzero degrees \(j,j+e,\ldots,j+e(\ell_j-1)\) and then terminates. These degrees are distinct across chains and exhaust \(0,\ldots,k-1\). Thus they form a basis over \(E_h\). Since \([E_h:E]=s_h\), multiplying each chain by the \(E\)-basis \(1,\beta,\ldots,\beta^{s_h-1}\) produces \(s_h\) copies over \(E\). On each such copy, \(f(\alpha+\nu)=\nu\,v(\nu)\) with \(v(0)=f'(\alpha)\ne0\) when \(\nu\ne0\). The copy is an elementary rational block of type \(f^{\ell_j}\): its top element is cyclic with this annihilator, and its dimension matches. The same statement for \(\ell_j=1\) follows directly from scalar multiplication by \(\alpha\).

Write \(k=e q+r\) with \(0\le r<e\). Then one source block contributes exactly
\[
      s_h(e-r)\text{ blocks of size }q\ (q\ge1),\qquad
      s_h r\text{ blocks of size }q+1.                                         \tag{3}
\]
Terms of size zero are omitted; when \(q=0\), this is \(s_h k\) blocks of size one. This formula therefore has at most two *adjacent* nonzero target lengths, whatever \(P,Q\) are. It accounts for critical points, zero eigenvalues, and unramified points in the same rule.

Consider profiles giving the nonnegative multiplicity of every possible source pair \((H,k)\) from Section 1. Conditions (3) and equality of the summed counts to \(c_{f,j}\) are necessary. They are sufficient: assemble the source cyclic blocks and apply \(R\) to the assembled matrix. It is rationally similar to \(A\) by exactly those counts, and the similarity transports the source to a solution. Each profile gives exactly one class under \(C_{\mathrm{GL}_n(\mathbb Q)}(A)\). Different profiles are not even rationally similar. For two rationally similar solutions, any similarity between them intertwines \(R(B)=A\), hence belongs to this centralizer. Thus profile counting counts exactly the stated classes, not matrices or eigenvalue labels.

## 3. Adjacent-support dynamic programming and random access

For each \(f\) separately write \(c_j=c_{f,j}\) for \(1\le j\le n\), and \(c_0=c_{n+1}=0\). Attach each possible source type to its layer \(q=\lfloor k/e\rfloor\) in (3). In layer \(q\) its two-coordinate contribution is \((a,b)\) to lengths \(q,q+1\), setting \(a=0\) when \(q=0\). The coordinates are nonnegative, not both zero; if necessary ignore a type whose single-block contribution already exceeds the corresponding \(c_j\).

For each layer compute \(F_q(a,b)\), the number of choices of nonnegative multiplicities of its types totaling \(a,b\), on the rectangle \(0\le a\le c_q,\ 0\le b\le c_{q+1}\). Start at \((0,0)\) with one choice. For each type, update by convolution against all its multiples in the rectangle. Each type is labelled, so two types with identical contributions are still processed as distinct, but permutations of blocks of that same type are not counted. Every coordinate bound is at most \(n\), since \(A\) is given explicitly.

Form global counts on the path of layers, with last amount \(b_{q-1}\) contributed upward and initial \(b_{-1}=0\). In layer \(q\) use the transfer
\[
                  \text{from } b_{q-1}\text{ to }b_q
                      \quad\text{weighted by } F_q(c_q-b_{q-1},b_q).
\]
Undefined or negative arguments contribute zero. Require terminal \(b_n=0\). These equalities account for every target length once. Multiply the final counts over all \(f\). The number of types is polynomial by the sparse-factor algorithm and \(k\le n\); the number of states, updates and transitions is polynomial. The count's bit length is bounded by the number of types times \(\log_2(n+1)\), because no multiplicity exceeds \(n\).

For explicit rank/unrank order the types by the coefficient lists of their monic irreducible polynomials \(H\) and by \(k\), using a fixed computable total order on rational polynomials, and use lexicographic order on multiplicities. To count completions after a partial profile, subtract its contributions from the target \(c_j\), remove the already assigned types, and rerun the same path count. Negative counts give zero. At each step there are at most \(n+1\) possible values for the next multiplicity. The exact block counts determine the interval of ranks extending a prefix; iterating gives rank and unrank in polynomial time without enumerating profiles of earlier ranks. The local rectangle and path DP are valid even after removing or fixing arbitrary source types.

### Which classes contain infinitely many rational matrices?

The centralizer of \(A\) is a rational vector space of matrix operators, and its invertible part acts by conjugation. If some invertible \(S\) in it does not commute with a solution \(B\), the family
\[
                  (I+tS) B (I+tS)^{-1},\qquad t\in\mathbb Q
\]
is defined outside finitely many values and has infinitely many distinct values. Indeed the derivative at zero is the nonzero commutator \(SB-BS\), so some entry is a nonconstant rational function and has finite fibres. Thus a class is either a singleton or infinite.

The singleton solutions are exactly those in \(\mathbb Q[A]\). One direction is immediate. If \(B\) commutes with every invertible centralizer element, it commutes with all centralizer elements, since for each \(S\) in the linear centralizer \(I+tS\) is invertible for some nonzero rational \(t\). Projections onto the elementary \(A\)-blocks belong to that centralizer, so \(B\) respects each block, and on it commutation with \(A\) means multiplication by a polynomial residue mod \(f^j\). Since \(B\) commutes with all centralizer elements, the residues of two \(f\)-blocks must agree modulo the smaller power: use the canonical reduction map from the longer cyclic block to the shorter, viewed as the corresponding off-diagonal endomorphism commuting with \(A\). This yields one residue per \(f\) at its maximum length; the Chinese remainder theorem combines all of them into one polynomial in \(A\).

To count such polynomial solutions, for each \(f\) let \(j_f\) be its largest block size. The relevant algebra of polynomials in \(A\) on this primary part is \(\mathbb Q[T]/f^{j_f}\), isomorphic to \(E[Z]/Z^{j_f}\) with \(T=\alpha+Z\), by the same separable cyclic argument as in Section 2. An inverse must have constant coefficient \(\beta\in E\) with \(R(\beta)=\alpha\) and no pole, so it is one of the admissible degree-one \(h\)'s. If \(j_f=1\), each such \(\beta\) gives a solution. If \(j_f>1\), the coefficient at \(Z\) forces \(R'(\beta)\ne0\), namely \(e_h=1\). In that case the remaining coefficients of the inverse are determined recursively and uniquely by the same nonzero derivative, since the \(Z^i\) equation is linear in the new coefficient with multiplier \(R'(\beta)\). Thus the singleton count is the product over \(f\) of the admissible degree-one choices, filtered by \(e_h=1\) when \(j_f>1\). Comparing it with the class count decides finiteness and the exact number of actual rational matrices when finite. This does not expand any formal-series coefficient to compute the count.

## 4. Representatives without exponential bit growth in the algorithm

We first construct an explicit elementary-divisor basis of \(A\). For each \(f\) compute its primary space \(M_f=\ker f(A)^n\), restrict \(S=f(A)\) to it, and use \(M_j=\ker S^j\), \(M_0=0\). The quotient
\[
                       M_j/(M_{j-1}+S M_{j+1})
\]
is killed by \(f(A)\) and hence is a vector space over \(E=\mathbb Q[T]/f\), with \(T\) acting by \(A\). Compute its dimension and representatives of an \(E\)-basis by rational nullspaces and greedy rank tests: adding an \(E\)-generator means adding its \(d\) ordinary rational vectors \(v,Av,\ldots,A^{d-1}v\) modulo the denominator space. All computations use powers of \(A\) or \(S\) of polynomially bounded exponents and explicit matrices of polynomial bit length.

The resulting vectors \(v\) have annihilator \(f^j\), and their block Krylov chains \(v,Av,\ldots,A^{dj-1}v\) form a basis for \(M_f\). To verify this without a generic matrix-space search, consider the filtration of \(M_f/S M_f\) by the images of \(M_j\). Since \(M_j\cap S M_f=S M_{j+1}\), the displayed quotients are its successive grades. The selected vectors therefore generate \(M_f/S M_f\), and by nilpotence of \(S\) they generate \(M_f\) as a \(\mathbb Q[T]\)-module. The structure theorem over the PID, or a check on each cyclic summand, gives exactly \(c_{f,j}\) vectors at length \(j\): on a block \(f^\ell\) the quotient has \(E\)-dimension one only if \(\ell=j\). Hence the total stated Krylov length is the dimension of \(M_f\), which proves independence and the explicit companion profile. Assemble all these bases as \(T_A\) and order the target blocks by \(f,j\).

Given a valid counted profile, assemble an explicit rational source matrix \(B_0\) from the algebras \(E_h[Y]/(Y^k)\), using multiplication by \(\beta+Y\). An explicit basis and structure constants can be obtained by the tower \(\mathbb Q[\alpha][\beta]\) in Section 1 and the \(Y\) monomials. The total dimension is \(n\), and their coefficients have polynomial bit length. Each basis element can use the product basis \(\alpha^j\beta^uY^v\); interpretation of \(E_h\) as \(\mathbb Q(\beta)\) does not require computing an extra primitive element.

Compute \(A_0=R(B_0)\) as an arithmetic circuit, by binary powering for each sparse monomial and determinant-based inversion of \(Q(B_0)\). The determinant is nonzero because each \(Q(\beta)\ne0\). For each source summand the proof of Section 2 gives cyclic top vectors for \(A_0\) explicitly as \(\beta^uY^j\), with \(0\le u<s_h\) and \(0\le j<\min(k,e_h)\), using chains of the known lengths \(\ell_j\). Take the ordinary powers of \(A_0\) on those vectors up to their known companion-block lengths \(d\ell_j\). They form a new basis \(T_0\) by Section 2. This construction needs no rank, sign or zero test on values of the potentially very large arithmetic circuit. Put its columns in the same target companion order as \(T_A\), so that \(T_0^{-1}A_0T_0=T_A^{-1} A T_A\).

The selected representative is
\[
                              B=T_A T_0^{-1} B_0 T_0 T_A^{-1}.                       \tag{4}
\]
Its arithmetic circuit size is polynomial. Determinants and inverses here can use polynomial-size circuits with no data-dependent pivoting: for example Newton's determinant identities from the traces of powers use division only by known nonzero integers, and the adjugate uses the same identities on minors. Inverting \(T_0\) divides by its determinant, proved nonzero by the explicit chains. Thus (4) is a rational circuit with all divisions valid. Reuse gates rather than substitute expression trees. The output rational constants other than these computed circuit quantities have polynomial bit length. The identities above verify exactly that \(R(B)=A\) and that \(Q(B)\) is invertible.

## 5. Expanded bit output for powers, and its failure for sparse polynomials

For \(R(X)=X^m\), the expanded representative (4) has polynomial bit length and is computable in polynomial bit time, even with binary \(m\). Here the only potential problem is expansion of a large power in \(A_0=B_0^m\). If a nonzero nontorsion eigenvalue \(\alpha\) occurs in \(A\) and an admissible solution exists, some corresponding \(\beta\) of degree at most \(n\) is nontorsion and satisfies \(\beta^m=\alpha\). The absolute logarithmic height then gives \(h(\alpha)=m h(\beta)\). The bound \(h(\beta)\ge c(n)\) from Lenstra's Proposition 2.2 (quoting the effective height bound) has an inverse polynomial bound, since \(c(n)=2/(n(\log(3n))^3)\) for \(n\ge2\) and \(c(1)=\log 2\). On the other hand \(h(\alpha)\) is bounded by the logarithm of the coefficient sum of the primitive integral minimal polynomial of \(\alpha\), which has polynomial bit length. Thus the integer \(m\), not just its bit length, must be polynomially bounded on these solvable inputs. The selected profile exists before trying to expand anything. When \(m\) is polynomially bounded, the necessary rational matrix powers have polynomial bit lengths.

If all eigenvalues \(\alpha\) of \(A\) are zero or roots of unity, all the chosen \(\beta\)'s are of those forms. Detect torsion among the \(H\)'s by the known degree bound: a primitive root of unity of order \(t\) has degree \(\varphi(t)\), and \(\varphi(t)\ge\sqrt{t/2}\), so \(t\le2n^2\). The cyclotomic polynomials for this range can be produced by explicit polynomial divisions or tested by \(H\mid X^t-1\). In a source block with \(\beta\ne0\) the expansion is exactly
\[
                      (\beta+Y)^m
                        =\sum_{0\le j<k,\ j\le m}\binom{m}{j}\beta^{m-j}Y^j .
\]
Compute the exponents of \(\beta\) modulo \(t\); each binomial coefficient used has \(O(k\log(2+m))\) bits. In a zero-eigenvalue source block the result is \(Y^m\), with immediate truncation to zero if \(m\ge k\). Hence \(A_0\) in these cases also has explicit polynomial-size entries. The remaining short Krylov powers and rational matrices in (4) have polynomial bit bounds by ordinary fraction-free arithmetic and determinant estimates. More generally the expansion can be performed block by block: for a nontorsion \(\beta\) the globally necessary polynomial bound on \(m\) applies; for a torsion or zero block the displayed truncated formulas apply. This treatment does not require a test of equality of exponentially large rational integers.

This stronger output claim fails as soon as general sparse polynomials are allowed. Let
\[
              A=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad
              P_L(X)=X^{D}(X-2),\quad D=2^L,\quad L\ge1,\qquad Q(X)=1 .
\]
The input has length \(O(1+L)\). A solution \(B\) can have only eigenvalues 0 or 2. If both are zero then \(B^2=0\), so \(P_L(B)=0\). If there is one of each then \(B\) is diagonalizable and \(P_L(B)=0\). Hence \(B=2I+N\) with \(N^2=0\). The equation becomes \(2^D N=A\), and there is exactly one solution, \(B=2I+2^{-D}A\). Its reduced denominator \(2^D\) needs \(D+1\) binary digits. This is an output-size obstruction, not a decision lower bound. The repeated-squaring rational circuit for this one solution has polynomial size in \(L\), as the theorem predicts.

The nonconstant assumption excludes the uninformative case \(P=cQ\). This case can also be recognized in the sparse encoding: if \(A\ne cI\) there is no solution, and if \(A=cI\) there are infinitely many distinct scalar conjugacy classes \(\lambda I\) with \(Q(\lambda)\ne0\). If a witness is desired in that case, the low-degree factor algorithm computes all rational roots of \(Q\) and one may choose any small integer outside that finite list.

## 6. Comparison with known inverse criteria

For a target with distinct eigenvalues, \(c_{f,1}=1\) for each irreducible \(f\) that occurs. The criterion here requires at least one admissible degree-one factor over \(\mathbb Q(\alpha)\) per \(f\), which for polynomial \(R\) is equivalent to a degree-\(\deg f\) rational factor of the composition. This is the known irreducible and simple-matrix case, stated explicitly in the cited literature. For a nonderogatory target primary summand of length greater than one, only a degree-one factor over \(\mathbb Q(\alpha)\) with vanishing order one can work. Higher ramification splits one source elementary block into at least two target blocks and cannot make that summand by itself. The result therefore recovers the usual nonvanishing-derivative case and gives the exact transport rule even when the target is derogatory. The scalar low-degree sparse factor algorithm, rational Jordan/companion classification and the elementary power of a nilpotent Jordan block are all prior mechanisms. The bit bound here uses their combination with the adjacent-length two-coordinate count and a witness construction that never branches on a circuit value. It is not a claim to compute or count individual matrices in a positive-dimensional conjugacy class.
