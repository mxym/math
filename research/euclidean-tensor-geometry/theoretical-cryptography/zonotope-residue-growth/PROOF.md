# Polynomial corrections to the growth of attainable residue sets

Truncating a coefficient sequence to a real box and reducing modulo a polynomial gives a zonotope. Reducing the integer points in the same box need not give every lattice point of the zonotope. A principal polynomial kernel nevertheless gives an explicit interior margin that removes this obstruction. The resulting comparison computes the polynomial factor accompanying Mahler's exponential rate, including repeated roots on the unit circle.

## 1. Statement

Let \(Q\in\mathbb Z[X]\) be primitive and nonzero, of degree \(d\). For integers \(n\ge1\), \(H\ge0\), let
\[
 S_{n,H}(Q)=\left\{\sum_{j=0}^{n-1}a_jX^j\bmod Q: a_j\in\{0,\ldots,H\}\right\}.
\]
Reduction is in \(\mathbb Q[X]/(Q)\), taking the unique remainder of degree \(<d\). For integer input two remainders agree if and only if the difference is in \(Q\mathbb Z[X]\), by primitivity and Gauss's lemma. Write \(L(Q)=\sum_j|[X^j]Q|\), \(M(Q)=|\operatorname{lc}(Q)|\prod_\lambda\max(1,|\lambda|)^{m_\lambda}\), and
\[
 J(Q)=\sum_{|\lambda|=1}\frac{m_\lambda(m_\lambda+1)}2,
\]
where \(\lambda\) runs over the distinct complex roots of \(Q\) and \(m_\lambda\) is the multiplicity. A complex conjugate pair contributes twice.

**Theorem.** For fixed \(Q\) there are constants \(c_Q,C_Q>0\) and \(n_0(Q)\) such that for \(n\ge n_0(Q)\) and all integers \(H\ge L(Q)+1\),
\[
 c_Q (H-L(Q))^d M(Q)^n n^{J(Q)}
 \ \le |S_{n,H}(Q)|\ \le
 C_Q (H+1)^d M(Q)^n n^{J(Q)}.
 \tag{1}
\]
In particular for any fixed such \(H\), the logarithm of this count is
\(n\log M(Q)+J(Q)\log n+O_{Q,H}(1)\). The result is for a particular coefficient alphabet and its finite trajectory; it is not a new formula for algebraic entropy.

The interior inclusion used in the proof is also constructive. Let \(P_n\) be the rational matrix of reduction, acting on the \(n\) coefficients, and let \(\Lambda_n=P_n\mathbb Z^n\). For \(\tau=L(Q)/2\), if
\[
 y\in\Lambda_n\cap P_n([\tau,H-\tau]^n),
 \tag{2}
\]
then \(y\in S_{n,H}(Q)\). A witness is constructible by rational linear programming, exact lattice membership and coefficient rounding, in time polynomial in the explicit input length and \(n\), also when \(d\) varies. This is an interior certificate, not a membership algorithm on the whole outer zonotope. If the interval in (2) is empty the implication is vacuous.

## 2. Rounding and the residue lattice

For (2), find an integer vector \(a_0\) with \(P_n a_0=y\), and a rational \(a\in[\tau,H-\tau]^n\) with \(P_n a=y\). These are, respectively, integer linear equations without inequalities (clear denominators and use Hermite or Smith normal form) and a rational linear feasibility problem. If \(n\le d\) there is no nonzero kernel; the vectors already agree. Otherwise \(a-a_0\) is a rational polynomial of degree \(<n\) divisible by \(Q\); write \(a-a_0=QB\). Round each coefficient of \(B\) to the nearest integer, obtaining \(B'\). The integral \(a'=a_0+QB'\) has the same remainder and
\[
 \|a'-a\|_\infty\le \tfrac12 L(Q)=\tau,
\]
in coefficient sup norm. Thus \(a'\) lies in the required digit box. Degree is preserved, because \(B'\) has degree at most \(n-1-d\). This is standard basis-coordinate rounding in a lattice; the convolution basis gives the uniform margin by its row sums. For the bit claim one may construct \(P_n\) by repeated multiplication by \(X\) using the companion matrix of the monic rational polynomial \(Q/\operatorname{lc}(Q)\). A common denominator dividing \(|\operatorname{lc}(Q)|^n\) works; each numerator and denominator has bit length polynomial in \(n,d\) and the coefficient bit sizes. Normal form, rational feasibility, polynomial division and the final rounding/verification therefore stay within that bit bound. This construction does not enumerate the image lattice.

We use the standard power basis \(1,X,\ldots,X^{d-1}\) in the real quotient, so \(\Lambda_d=\mathbb Z^d\). Write \(a=|\operatorname{lc}(Q)|\). For \(j\ge d\), the class \(X^j\) has exact order \(a\) modulo the subgroup spanned by \(1,\ldots,X^{j-1}\). Indeed \(aX^j\) is a combination of earlier classes by the leading-term relation. If \(kX^j\) were a combination of earlier classes for positive \(k\), then \(kX^j\) minus that combination would be divisible by \(Q\) over \(\mathbb Q\), and hence by \(Q\) over \(\mathbb Z\) using primitivity. Its leading coefficient \(k\) would be divisible by \(a\). Adding the columns one at a time gives
\[
 [\Lambda_n:\mathbb Z^d]=a^{n-d},\qquad
 \operatorname{covol}(\Lambda_n)=a^{-(n-d)}\qquad(n\ge d).
 \tag{3}
\]

For counting we can assume \(Q(0)\ne0\). In fact, if \(Q=X^k Q_0\) with \(Q_0(0)\ne0\), all the first \(k\) coefficients are independent parts of the observation: two polynomials are congruent only if those coefficients agree, after which congruence of the tails divided by \(X^k\) is exactly modulo \(Q_0\). Thus, for \(n>k\), the count is \((H+1)^k|S_{n-k,H}(Q_0)|\). The Mahler measure, \(J\), and \(L(Q)\) are unchanged. The constant polynomial case is immediate, because a primitive constant is \(1\) or \(-1\).

## 3. From digit support to a continuous volume

Use \(v_j=P_nX^j\) for the remainder vector (independent of \(n>j\)), and \(Z_n=\sum_{j<n}[-1/2,1/2]v_j\), the centered width-one zonotope. Multiplication by \(X\) induces the companion operator \(C\), so \(v_j=C^j v_0\); \(C\) is invertible in the normalized case of this section. In particular \(v_0,\ldots,v_{d-1}\) are the standard vectors.

The lattice \(\Lambda_n\) has a bounded measurable fundamental domain \(E_n\subset[-1/2,1/2]^d\) of volume (3). One can choose it by lexicographically selecting one representative per \(\Lambda_n/\mathbb Z^d\) orbit in the half-open cube \([-1/2,1/2)^d\) viewed as a torus. Translation by \(\Lambda_n\) then tiles \(\mathbb R^d\) up to boundary null sets (or use the same half-open convention throughout). No construction of the tile is required by the witness algorithm.

The union of the tiles at the points of \(S_{n,H}\) is contained in a translate of \((H+1)Z_n\): adding any point of \(E_n\) changes the first \(d\) coefficient parameters by at most \(1/2\) each, and the original coefficient parameters lie in \([0,H]\). Thus
\[
 |S_{n,H}|\operatorname{covol}(\Lambda_n)
 \ \le (H+1)^d \operatorname{vol}(Z_n).
 \tag{4}
\]

For the lower bound fix the first \(d\) coefficient parameters at \(H/2\), and let the remaining parameters vary in \([\tau,H-\tau]\). Their image \(K_n\) is a translate of \((H-L(Q))\,C^d Z_{n-d}\). For every point \(z\in K_n\) its tile representative \(y=z-e\), with \(e\in E_n\), can be obtained by moving the first \(d\) parameters by at most \(1/2\). Since \(H\ge L(Q)+1\), those parameters still lie in \([\tau,H-\tau]\). The lattice point \(y\) therefore belongs to \(S_{n,H}\) by (2). The tiles centred at \(S_{n,H}\) cover \(K_n\). Hence
\[
 (H-L(Q))^d|\det C|^d\operatorname{vol}(Z_{n-d})
 \ \le |S_{n,H}|\operatorname{covol}(\Lambda_n).
 \tag{5}
\]
The threshold in (5) is a sufficient one for this argument, not a claim of an optimal alphabet threshold.

## 4. Growth of the companion zonotope

We prove the fixed-polynomial estimate
\[
 \operatorname{vol}(Z_n)\asymp_Q
 n^{J(Q)}
 \left(\prod_{|\lambda|>1}|\lambda|^{m_\lambda}\right)^n .
 \tag{6}
\]
The notation means comparison by positive constants depending only on \(Q\) for sufficiently large \(n\).

Use the real space of Hermite jet coordinates: at each root \(\lambda\) record \(F^{(k)}(\lambda)/k!\), \(0\le k<m_\lambda\), imposing conjugate symmetry at conjugate roots. This is a real linear isomorphism from the space of remainders by Hermite interpolation. Classify its blocks as stable \((|\lambda|<1)\), middle \((|\lambda|=1)\), and expanding \((|\lambda|>1)\). The coordinate of \(v_j\) in slot \((\lambda,k)\) is \(\binom jk\lambda^{j-k}\) for \(j\ge k\), and zero otherwise.

Leave stable coordinates alone. On the expanding space multiply by the class of \(X^{-(n-1)}\); \(X\) is invertible on these local blocks, including derivatives. On the middle space divide slot \(k\) by \(n^{k+1}\). The absolute real determinant of this normalization is
\[
 n^{-J(Q)}
 \left(\prod_{|\lambda|>1}|\lambda|^{m_\lambda}\right)^{-(n-1)}.
\]
Indeed multiplication by \(X^{-1}\) is triangular on each jet block with diagonal \(\lambda^{-1}\), with each complex pair giving a squared absolute determinant. It remains to prove that the normalized zonotope stays between two fixed balls of positive radii.

Write \(u_j\) for the normalized generators. The support function of the symmetric zonotope is \(\frac12\sum_{j<n}|\langle w,u_j\rangle|\) for a real dual vector \(w\). For the upper bound, the sums of stable projected generator norms are bounded by convergent polynomially weighted geometric series. For the expanding projection reindex \(s=n-1-j\); the normalized slots are the jets of \(X^{-s}\), and again their sums are bounded by such a series. Each middle slot has modulus bounded by \(O_Q(1/n)\) for every \(j\). These facts bound the support function by \(O_Q(\|w\|)\).

For a lower bound, write \(w_s,w_m,w_e\) for the stable, middle and expanding components of \(w\), and use disjoint groups of generators.

- If the stable space has dimension \(d_s>0\), the first \(d_s\) stable projections form a basis, since the classes of the first \(d_s\) powers have independent jets at precisely the stable roots. Their summed absolute pairings are at least \(c_s\|w_s\|\). The normalized projections of these finitely many columns on the other two spaces tend to zero. Their full contribution is therefore at least \(c_s\|w_s\|-o_Q(1)\|w\|\).
- If the expanding space has dimension \(d_e>0\), the last \(d_e\) normalized expanding projections are the jets of \(1,X^{-1},\ldots,X^{-(d_e-1)}\). They form a basis, since multiplying by the invertible class \(X^{d_e-1}\) converts them to the first \(d_e\) usual powers in reverse order. Their stable and middle projections tend to zero, giving a lower bound \(c_e\|w_e\|-o_Q(1)\|w\|\).
- For the middle space use the indices \(n/3\le j\le2n/3\). The sums of the stable and expanding projected norms on this whole set tend to zero by the same geometric estimates. On the middle space, the pairings multiplied by \(n\) have the form
\[
     g_j=\sum_{|\lambda|=1}\lambda^j p_\lambda(j/n)
             +O_Q(\|w_m\|/n),
 \tag{7}
\]
where \(p_\lambda\) is a polynomial of degree \(<m_\lambda\) and its coefficients are fixed invertible linear rescalings of the coordinates of \(w_m\), respecting conjugacy. This follows from \(n^{-k}\binom jk=(j/n)^k/k!+O_Q(1/n)\) uniformly in these indices; the fixed factor \(\lambda^{-k}\) is included in the coefficients. More explicitly a real dual functional on a conjugate pair is twice the real part of an arbitrary complex linear functional on one member, so the paired summands are conjugates. The \(g_j\)'s in (7) are real.

The mean square \(\frac1n\sum_{n/3\le j\le2n/3}|g_j|^2\) converges as a quadratic form in \(w_m\) to
\[
       \sum_{|\lambda|=1}\int_{1/3}^{2/3}|p_\lambda(t)|^2\,dt .
\]
For equal roots this is a Riemann sum. For two distinct roots, the relevant partial sums of \((\lambda\bar\mu)^j\) are bounded by \(2/|1-\lambda\bar\mu|\); summation by parts against the polynomial weight in \(j/n\) gives \(O_Q(\|w_m\|^2/n)\) for its normalized contribution. This needs no independence assumption on the phases. The limiting form is positive definite, since a polynomial vanishing on a nontrivial interval is zero. The bound \(\sup_j|g_j|\le C_Q\|w_m\|\) then implies \(\frac1n\sum |g_j|\ge c_Q\|w_m\|\) (if \(w_m=0\) simply omit the division). Thus the middle group gives at least \(c_m\|w_m\|-o_Q(1)\|w\|\) in the sum of absolute pairings.

Omit any blocks of zero dimension. Summing the nonoverlapping groups makes the support function at least \(c'_Q\|w\|\) for all sufficiently large \(n\). This encloses a fixed ball (by the supporting-halfspace description of a convex body) and concludes (6). Combining (3)–(6), the exponential factor is \(a^n\prod_{|\lambda|>1}|\lambda|^{n m_\lambda}=M(Q)^n\), with the fixed shifts by \(d\) absorbed into the constants. This proves (1).

## 5. Boundaries

The proof uses neither a bound on the degree of a representation beyond the prescribed \(n-1\), nor irreducibility or the absence of unit-circle roots. It is a cardinality statement for a fixed public polynomial as the length grows; the constants are not asserted uniform as distinct moduli approach each other or approach one. The witness algorithm for (2) has the separate stated input-uniform guarantee and cannot certify all points near the boundary of the full zonotope. The argument does not compute arbitrary individual fibre cardinalities, give a limit constant in (1), or solve a general inversion problem.

For example \(Q=(X-1)^2\) has \(J=3\), although \(M=1\). Its two observations are the digit sum and the index-weighted digit sum. For \(Q=(X^2+1)^2\) the conjugates \(i,-i\) both have multiplicity two, hence \(J=6\). For the nonmonic example \(Q=5X^2-6X+5\), both roots \((3\pm4i)/5\) are on the unit circle and are not roots of unity (neither is an algebraic integer). Here \(J=2\), \(M=5\), and for every fixed wide alphabet the count has order \(5^n n^2\). Without the arithmetic contribution (3), archimedean volume alone would give the wrong exponential rate.
