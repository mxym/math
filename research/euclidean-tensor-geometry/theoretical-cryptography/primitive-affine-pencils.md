# Primitive affine integer pencils and the universal near-tight simplex threshold

## 1. Statements

Call an integer matrix \(C\in\mathbb Z^{d\times m}\) primitive if \(C\mathbb Z^m=\mathbb Z^d\). In any integral coordinate system of a Euclidean lattice this is exactly the assertion that its columns generate the full lattice, not merely a finite-index sublattice.

**Affine preservation theorem.** For a given \(B\in\mathbb Z^{d\times m}\), one can choose a constant \(E\in\mathbb Z^{d\times m}\) such that \(tB+E\) is primitive for **every** integer \(t\) if and only if either \(m>d\), or \(m=d\) and \(B\) is singular. In the positive cases there are also fixed complementary rows \(F\in\mathbb Z^{(m-d)\times m}\) for which
\[
           \det\begin{pmatrix}tB+E\\F\end{pmatrix}=\pm1
                       \quad\text{in }\mathbb Z[t].
 \tag{1}
\]
In particular, this completion is valid after any substitution in a commutative \(\mathbb Z\)-algebra. The construction is deterministic and polynomial in the binary input size.

**Geometric threshold.** In any rank-\(d\) Euclidean lattice there are generating lists of length \(d+1\) whose rescaled Gram matrices tend to the regular Parseval simplex Gram \(I_{d+1}-\mathbf1\mathbf1^{\mathsf T}/(d+1)\). This asserts approximate equal length and the prescribed pairwise angles as well as approximate isotropy; no column vanishes in the limit. In dimension \(d\) itself, one can make the frame operator arbitrarily close to a scalar identity in relative operator norm with a length-\(d\) generating list **if and only if** the lattice has an equal-length orthogonal integral basis. Thus the exact number of columns needed for arbitrarily accurate relative isotropy is \(d\) in that exceptional case and \(d+1\) otherwise. On a known positive-definite rational Gram matrix, the \(d+1\) construction is deterministic polynomial bit time in the input and the number of requested precision bits. The approximation is of a given Euclidean geometry, not of parameters inferred from data.

## 2. A fixed staircase with a unit determinant

If \(m<d\), integer generation is impossible by rank. If \(m=d\) and \(B\) is nonsingular, \(\det(tB+E)\) has degree \(d\) with nonzero leading coefficient for every \(E\), and cannot be in \(\{-1,1\}\) at all integers. These are the only obstructions.

Use integer Smith transformations \(U,V\) with \(U B V=D\), where \(U\in\mathrm{GL}_d(\mathbb Z)\), \(V\in\mathrm{GL}_m(\mathbb Z)\), and \(D\) is rectangular diagonal with nonzero entries first. Put \(D'=\begin{pmatrix}D\\0\end{pmatrix}\) of size \(m\times m\), and \(\ell=\min(d+1,m)\). The last diagonal entry of the \(\ell\times\ell\) leading block of \(D'\) is zero in every admissible case. Let \(Q\) be the permutation matrix cycling the first \(\ell\) coordinates and fixing the remainder, with \(Q e_i=e_{i+1}\) for \(i<\ell\) and \(Qe_\ell=e_1\). Then \(Q^{-1}D'\) is a weighted shift on that cycle with at least one zero edge (and identically zero on the other coordinates). It is nilpotent, with \((Q^{-1}D')^\ell=0\). Reordering the cycle starting at a zero edge also makes this nilpotence triangular. In particular
\[
       Q+tD'=Q(I+tQ^{-1}D')
\]
has constant determinant \(\det Q\) and a polynomial inverse, given by the finite geometric sum in the weighted shift. Undo the constant transformations:
\[
       (U^{-1}\oplus I_{m-d})(Q+tD')V^{-1}
       =
       \begin{pmatrix}E+tB\\F\end{pmatrix}.
 \tag{2}
\]
The determinant is a unit in \(\mathbb Z\), as asserted. The complementary rows come entirely from the constant matrix, and remain the same for all \(t\). The first \(d\) inverse columns of (2) give an explicit polynomial right inverse for the rectangular pencil. The computation of \(U,V\) with polynomial-size integer entries is classical [Kannan–Bachem](https://doi.org/10.1137/0208040). Inverting these two integer units and forming the constant matrices is polynomial bit time. One does not need to enumerate parameters, primes, or successful lattice-index tests.

Two consequences and limits:
* For \(m>d\), every rational \(d\times m\) target matrix \(A\) is approximated along a single affine ray of primitive integer matrices. With a common denominator \(s\) and \(B=sA\), (2) gives
\[
       \frac{tB+E}{ts}=A+\frac{E}{ts}\qquad(t=1,2,\dots).
\]
Thus there is a deterministic bit-polynomial procedure to approximate a given rational target in coefficientwise absolute error at most \(2^{-k}\), just by choosing \(t\) sufficiently large. Rational approximation first implies the corresponding density statement for all real targets, including rank-deficient ones. No probability or density estimate is used.
* The proof works over a principal ideal domain with Smith transformations as an existence proof. There is a genuine obstruction to blindly carrying the **fixed complementary rows** formulation to nonprincipal rings. For a nonzero \(1\times2\) row \(B=(a,b)\) over an integral domain, (1) with one constant complementary row is possible exactly when \((a,b)\) is a principal ideal. Indeed the complementary row \((c,d)\) must be unimodular from the constant determinant, and the linear determinant term forces \(ad-bc=0\). Then \((a,b)=\lambda(c,d)\) over the fraction field and \(\lambda\) belongs to the domain by Bezout on \(c,d\); the ideal is principal. Conversely divide by a principal generator, use that unimodular row as the complement, and choose the constant first row by Bezout. This is an obstruction to (1), not a classification of merely pointwise integer generation over arbitrary rings.

## 3. Explicit simplex approximation with one extra column

Let \(V_0\) be any chosen lattice basis map in Euclidean orthonormal coordinates, and \(G=V_0^{\mathsf T}V_0\) its Gram. Write \(T=[\,I_d\mid-\mathbf1\,]\) and \(H=TT^{\mathsf T}=I_d+\mathbf1\mathbf1^{\mathsf T}\). Choose an **upper-triangular** invertible \(R\) such that
\[
                        RHR^{\mathsf T}=G^{-1}.
 \tag{3}
\]
For instance factor both \(G^{-1}\) and \(H\) as \(U U^{\mathsf T}\) with upper-triangular \(U\) by reversing order before an ordinary Cholesky factorization, then take the quotient of the two upper factors. The real \(d\times(d+1)\) frame \(Y=V_0RT\) satisfies \(YY^{\mathsf T}=I_d\). Its kernel is exactly the span of \(\mathbf1\), so
\[
                       Y^{\mathsf T}Y
                       =I_{d+1}-\frac{\mathbf1\mathbf1^{\mathsf T}}{d+1}.
 \tag{4}
\]
In particular each squared norm is \(d/(d+1)\) and each distinct pair inner product is \(-1/(d+1)\).

For a positive integer \(t\), round the entries of \(tR\) on and above the diagonal to integers. Insert ones on the subdiagonal and zeros strictly below it to give \(A_t\). We allow rounding error at most 1 on the upper entries, so approximate evaluation before rounding is sufficient. The rectangle \([\,A_t\mid e_1\,]\) has a unit \(d\times d\) minor on the last column and the first \(d-1\) columns: place the last column first, and the remaining lower square after expansion along it is upper triangular with diagonal 1. Right-multiplying by an integer unit gives a **balanced** generating rectangle
\[
 C_t=[\,A_t\mid e_1\,]\begin{pmatrix}I_d&-\mathbf1\\0&1\end{pmatrix}
     =[\,A_t\mid e_1-A_t\mathbf1\,].
 \tag{5}
\]
By this shared shift the extra column, instead of vanishing after rescaling, tends to the negative sum needed in the simplex. Since \(\|A_t-tR\|_{\mathrm F}\le d\) and \(\|T\|_{\mathrm{op}}=\sqrt{d+1}\),
\[
 \left\|\frac{V_0 C_t}{t}-Y\right\|_{\mathrm{op}}
       \le \delta_t:=\frac{\sqrt{\|G\|_{\mathrm{op}}}\bigl(d\sqrt{d+1}+1\bigr)}{t}.
 \tag{6}
\]
By multiplying out the Grams, both
\(\|(V_0C_t/t)(V_0C_t/t)^{\mathsf T}-I_d\|_{\mathrm{op}}\)
and \(\|(V_0C_t/t)^{\mathsf T}(V_0C_t/t)-Y^{\mathsf T}Y\|_{\mathrm{op}}\) are at most \(2\delta_t+\delta_t^2\). This proves the claimed shape and covariance limit, as well as a direct error bound.

For rational \(G\), choose a rational bound on \(\sqrt{\|G\|_{\mathrm{op}}}\), for instance \(1+d\max |G_{ij}|\), and \(t\) with polynomial bit length to meet a prescribed error \(2^{-k}\). Reverse Cholesky can be evaluated to within \(1/(4t)\) entrywise in polynomial bit time: a common denominator and a row-norm bound give \(\det G\ge2^{-\operatorname{poly}(L)}\) and \(\lambda_{\min}(G)\ge\det G/\|G\|_{\mathrm{op}}^{d-1}\), for input length \(L\). The relevant positive Schur pivots in the two upper factorizations lie between polynomial-bit spectral bounds (a Schur complement is the minimum quadratic energy over the eliminated coordinates). Back substitution and the triangular inverse then use polynomial precision via the usual arithmetic and square-root recurrences, since pivots are bounded away from zero by \(2^{-\operatorname{poly}(L)}\). Evaluate \(R\) to the indicated precision, then round; the exact error is below 1 even at a rounding tie. The integer staircase witness (5) is independent of this approximation.

## 4. Why one cannot generally keep only \(d\) columns

A generating list of exactly \(d\) vectors is an integral basis. The determinant of its real frame operator is the square of the fixed lattice covolume. If there were such bases with relative deviation from a scalar identity tending to zero, their eigenvalue ratios would tend to one. The fixed determinant then forces all singular values to stay bounded and bounded away from zero; eventually, for example, a fixed factor of the covolume to the power \(1/d\) bounds them above. Every column would lie in one fixed bounded ball. A lattice has only finitely many points in that ball, hence only finitely many ordered candidate bases. A basis repeated along a subsequence must already have all its singular values equal. That is exactly an equal-length orthogonal integral basis. The converse is immediate.

For the canonical trace metric on a full cyclotomic ring, every conductor with an odd prime divisor is in the \(d+1\) approximate case: the integral trace Gram has determinant with \(p\)-valuation \(d\,v_p(m)-d/(p-1)\) for odd \(p\mid m\), by the usual cyclotomic discriminant formula (or by the prime-power Gram blocks and tensor product in [the exact companion](cyclotomic-minimum-tight-generators.md)). This valuation is not a multiple of \(d\); a basis with Gram equal to an integer scalar identity would have determinant a \(d\)-th power. Power-of-two fields already have an equal-length orthogonal integral power basis. In particular, in the two-odd-prime cases the much larger **exact** minimal root-frame length from the companion need not survive approximate isotropy, even under the additional approximate simplex Gram requirement. No bound is asserted on an exact integral tight frame at more general conductors, and the approximate frame may be large in absolute norm as the tolerance shrinks.

## 5. Relation to prior constructions and checks

[Maze–Rosenthal–Wagner](https://arxiv.org/abs/1005.3967) give the positive natural density of rectangular unimodular matrices. The affine guarantee (2) is a deterministic constructive statement in each **prescribed direction**, including singular directions; it requires neither density nor a large-prime sieve. [Beelen–van Dooren](https://doi.org/10.1137/0609006) address embedding an input polynomial matrix into a unimodular one via a pencil/staircase; the task here instead fixes only the linear coefficient, chooses the whole constant term over the integers, and requires a constant complementary block. Smith transformations and the nilpotent shift are classical tools. This note isolates the resulting determinant certificate and the sharp Euclidean approximation threshold, not a claim to a new general polynomial-matrix embedding theory.

Run the companion Python 3 verifier with SymPy: it checks generated Smith-pencil identities and exact polynomial constancy, verifies unit minors in the Euclidean construction and tests both signs of the Gram-bound inequalities by exact Sylvester criteria on rational examples. This is a known-lattice geometric construction; it gives no protocol claim, solver for unknown data, or equality of non-Gaussian distributions.
