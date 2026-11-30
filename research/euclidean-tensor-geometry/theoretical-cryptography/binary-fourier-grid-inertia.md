# Exact inertia on a binary-length Fourier grid

This note treats a dense, numerically bounded Laurent degree. It does not give sign determination for arbitrary sparse sums of roots of unity.

## 1. Result and input size

Let
\[
A(z)=\sum_{j=-D}^D A_j z^j,\qquad
A_j\in M_d(\mathbb Q(i)),\qquad A_{-j}=A_j^* .
\]
The matrix coefficients are explicit and \(D\) is charged by its numerical value. No bound on the matrix dimension other than its explicit encoding is imposed. Let \(N\ge1\), \(L\ge0\) and \(a,b\in\mathbb Z\) be binary inputs, and put \(\zeta_N=e^{2\pi i/N}\). For a Hermitian matrix \(H\), write \(\operatorname{in}(H)=(n_+,n_-,n_0)\) for its inertia, counting multiplicities.

**Theorem.** The integer triple
\[
\sum_{0\le k<L}\operatorname{in}\bigl(A(\zeta_N^{\,a k+b})\bigr)
\]
can be computed deterministically in bit complexity polynomial in \(d,D\), the bit length of the coefficients, and the bit lengths of \(N,L,a,b\). Samples are counted with multiplicity, even when a window traverses the same phase several times. No prime factorization of \(N\) is needed. In particular, the case \(L=N,a=1,b=0\) is the exact inertia of the \(Nd\)-dimensional Hermitian block circulant
\[
\sum_{j=-D}^D S_N^j\otimes A_j ,
\]
where \(S_N\) is the cyclic shift. Its Fourier unitary diagonalizes the shift and gives the indicated blocks. More generally, the full sum with step \(a\) gives the inertia for powers \(S_N^{aj}\), with \(b=0\). A rational spectral threshold can be included by subtracting it from \(A_0\) on the diagonal.

## 2. A polynomial whose roots contain all possible changes of inertia

Clear coefficient denominators by multiplying the whole symbol by a positive integer; this preserves inertia. Use the Cayley parameter
\[
z(u)=\frac{1+iu}{1-iu},\qquad u\in\mathbb R .
\]
It traces the unit circle except at \(-1\). Then
\[
B(u)=(1+u^2)^D A(z(u))
     =\sum_{j=-D}^{D}A_j(1+iu)^{D+j}(1-iu)^{D-j}
\]
is polynomial of degree at most \(2D\), and is Hermitian for real \(u\). The real factor \((1+u^2)^D\) is positive, so \(B(u)\) has the desired inertia. Write
\[
P(t,u)=\det(tI-B(u))=\sum_{\nu=0}^d c_\nu(u)t^\nu .
\]
The coefficients \(c_\nu\) lie in \(\mathbb Z[u]\): the construction is over Gaussian integers, and their imaginary parts vanish as polynomials since the characteristic polynomial is real for every real \(u\).

The bidegrees of \(P\) are \((d,2dD)\). All the \(c_\nu\) have polynomial bit sizes and can be constructed in polynomial time. For example, evaluate the determinant on an integer grid sufficient for bivariate interpolation. The grid dimensions, entry bit sizes, determinant bit sizes by the determinant bound, and the bit sizes for rational interpolation are polynomial. Define
\[
e=\min\{\nu:c_\nu\not\equiv0\},\qquad h(u)=c_e(u).
\]
This is well-defined because \(c_d=1\). At any real \(u\) with \(h(u)\ne0\), the multiplicity of the eigenvalue zero is exactly \(e\). The ordered Hermitian eigenvalues are continuous in \(u\); on an open interval where \(h\) is nonzero, none of the nonzero eigenvalues can change sign without a rank drop. Thus the inertia is constant on each component of \(\mathbb R\setminus Z_{\mathbb R}(h)\). This remains valid when the determinant is identically zero; one must use the first non-identically-zero coefficient, not the determinant alone.

Isolate the distinct real roots of \(h\). Evaluate the inertia once at a rational point in each complementary interval, and separately at each isolated root. These evaluations are exact: at a rational point use the signs of the \(c_\nu\); at a real algebraic point use polynomial gcds and isolating intervals to determine the same signs. The polynomial root isolation and sign operations have polynomial bit cost. For example, isolate the squarefree part of the product of the nonzero \(c_\nu\), so every sign at a root is either zero by gcd or agrees with the sign in a sufficiently small interval not containing a root of that coefficient.

For completeness, signs determine inertia without selecting eigenbranches. For the real-rooted polynomial \(P(t,u)\), discard zero coefficients when counting sign variations. Write \(m\) for the least index with \(c_m(u)\ne0\). The positive root count is the number of variations of \(P(t,u)\), and the negative root count is the number for \(P(-t,u)\). Indeed, Descartes' rule gives two upper bounds. For consecutive nonzero terms separated by an exponent gap \(g\), the sum of their variation contributions to the two polynomials is 1 if \(g\) is odd and is either 0 or 2 if \(g\) is even. This sum is at most \(g\). Summed over the nonzero terms, the two variation counts add to at most \(d-m\), which is exactly the sum of the positive and negative counts because all roots are real. The bounds are therefore both equalities.

## 3. Exact comparisons of algebraic boundaries with grid points

Use signed phase representatives
\[
-\lfloor(N-1)/2\rfloor\le r\le \lfloor(N-1)/2\rfloor .
\]
These represent all residues for odd \(N\). For even \(N\), they omit only \(r=N/2\), where \(z=-1\), evaluated directly. On the signed interval the grid parameter \(u_r=\tan(\pi r/N)\) is strictly increasing. Polynomially many real algebraic boundaries partition these signed integer indices, by binary searches for the first index at or above, and first index above, each boundary. The distinction is necessary for exact zero counts.

Here is why each comparison with a root \(\beta\) of \(h\) takes polynomial bit complexity, including a test for equality. Let \(m\ge1\) be the degree of \(h\), and \(H\) an upper bound on its coefficient bit length. If \(\beta=0\) or \(r=0\), comparison with zero is direct. Otherwise set
\[
\gamma=\frac{1+i\beta}{1-i\beta},\qquad
\Lambda=N\log\gamma-2r\log(-1)
\]
with \(\log\gamma=i(2\arctan\beta)\) and \(\log(-1)=i\pi\). The former argument is in \((-\pi,\pi)\), as is \(2\pi r/N\). In particular \(\Lambda=0\) exactly when \(\beta=u_r\).

The field containing \(\gamma\) and \(-1\) has degree at most \(2m\) because it is contained in \(\mathbb Q(i,\beta)\). The logarithmic height of \(\beta\) is bounded by the log Mahler measure of \(h\), hence polynomial in \(m,H\); the usual height bounds for sums, products and inverses give \(h_{\mathrm{Weil}}(\gamma)\le2h_{\mathrm{Weil}}(\beta)+2\log 2\). Both chosen logs have absolute value at most \(\pi\). The complex Baker–Wüstholz lower bound for the nonzero form in **two** logarithms thus gives
\[
|\Lambda|>2^{-Q(m,H,\operatorname{bitlength}(N))}
\]
for an effective polynomial \(Q\). The bound is polynomial in these parameters because the number of logarithms is fixed, the relevant field degree is at most \(2m\), and the integer coefficients have magnitude at most \(N\). The field \(\mathbb Q(\zeta_N)\) and its possibly large degree are not involved in that use of the bound.

As \(d(\tan(\theta/2))/d\theta\ge1/2\) on \((-\pi,\pi)\),
\[
\beta\ne u_r\quad\Longrightarrow\quad
|\beta-u_r|\ge \frac{|\Lambda|}{2N}.
\]
It follows that signed comparison is possible with a polynomial number of certified bits. Approximate each operand to within one eighth of a certified positive separation bound. If their approximate difference has absolute value smaller than half that bound they must be equal; otherwise its sign is decisive. Real root refinement supplies the approximation to \(\beta\), and certified elementary evaluations supply \(u_r\). The denominator \(\cos(\pi r/N)\) has magnitude at least \(\sin(\pi/(2N))\ge1/N\), so these evaluations need only a further \(O(\log(N+1))\) guard bits. In particular this is not an unbounded refinement test that could run forever on a grid hit.

## 4. Counting visits to the exact sign cells

The searches of §3 convert the open intervals and isolated points from §2 to a disjoint list of integer intervals of signed residues, each labeled by its inertia. Add the exceptional residue for even \(N\); then convert signed intervals to ordinary half-open subintervals of \([0,N)\), splitting at zero as necessary. The list has polynomial size. To count visits of \(ak+b\bmod N\) to \([v,w)\), use
\[
\mathbf 1_{[v,w)}(u\bmod N)
=\left\lfloor\frac{u+N-v}{N}\right\rfloor
 -\left\lfloor\frac{u+N-w}{N}\right\rfloor
\]
for \(0\le v\le w\le N\). Thus each weight in the final sum is a difference of two integer floor sums, with no need to enumerate the sampled window.

For the recursion, let \(F(n;a,b,m)=\sum_{k=0}^{n-1}\lfloor(ak+b)/m\rfloor\), \(m>0\). Dividing \(a,b\) by \(m\) first removes explicit arithmetic-series contributions and leaves \(0\le a,b<m\). Empty sums and \(a=0\) are immediate. Otherwise put \(Y=\lfloor(a(n-1)+b)/m\rfloor\). Counting one contribution for each crossed level \(mj\), \(1\le j\le Y\), gives
\[
F(n;a,b,m)=nY-F(Y;m,m-b+a-1,a).
\]
Indeed the first index crossing level \(mj\) is \(\lceil(mj-b)/a\rceil\). The moduli descend by the Euclidean algorithm, so the recursion is polynomial in bit size. Multiply the count of visits to each interval by its inertia and sum, which proves the theorem.

## 5. Example and checks

For
\[
A(z)=(z+z^{-1})
\begin{pmatrix}1&z^{-1}\\ z&1\end{pmatrix},
\]
the determinant is identically zero, but the rank drops from one to zero at \(z=\pm i\). Those rank drops contribute exact grid samples when \(4\mid N\); the separate \(z=-1\) block has one negative eigenvalue and one zero. This illustrates both the use of the first nonzero coefficient and the need to distinguish an equality from a neighboring interval.

Cross-checks for 240 small symbols included 240 exact Cayley substitutions, 67 identically singular symbols, 49 grid-hit equalities verified by cyclotomic remainders, and 5,654 Fourier blocks compared by independent high-precision Hermitian eigensolves. There were 1,920 arithmetic-window totals compared to explicit periods, including windows of 131-bit length, and 50,000 independent exact floor-sum comparisons.

## 6. Context and scope

The Fourier block-spectrum relation is classical. See for example Ekström, Furci and Serra-Capizzano, [*Exact formulae and matrix-less eigensolvers for block banded symmetric Toeplitz matrices*](https://doi.org/10.1007/s10543-018-0715-z), §3.2, for the Fourier grid of the associated block circulant. The certified algebraic root subroutines are standard; see Sagraloff and Mehlhorn, [*Computing Real Roots of Real Polynomials*](https://arxiv.org/abs/1308.4088). The separation step uses Baker and Wüstholz, [*Logarithmic forms and group varieties*](https://doi.org/10.1515/crll.1993.442.19). A related use of unit-circle power separation from the same theorem is Almagor, Ouaknine and Worrell, [*The Polytope-Collision Problem*](https://doi.org/10.4230/LIPIcs.ICALP.2017.24), Lemma 7. For comparison, Cheng's [*Small sums of roots of unity: polylogarithmic exceptional sets and conditional separation*](https://arxiv.org/abs/2610.27231) studies different separation questions for sparse configurations, not a symbol with one bounded numerical degree.

The point here is exact counting across a binary-length grid by a bounded-degree rank-drop partition and certified boundary comparisons, including arithmetic samples and exact grid hits. The theorem neither lists all eigenvalues nor treats a general sparse high-exponent representation. It also does not extend to non-Hermitian symbols by the stated inertia argument.
