# Optimal adaptive cyclic-resultant probes for positive expanding roots

## 1. Statements

For a monic polynomial \(F\), the \(k\)-th cyclic resultant is
\[
 R_k(F)=\operatorname{Res}(F,X^k-1)=\prod_{F(\alpha)=0}(\alpha^k-1).
\]
All roots are counted with multiplicity. An integer probe chooses \(k\ge1\) and observes this exact value. The choices are adaptive only if a later index depends on earlier values. This is an observation-count problem, not a claim that a large resultant can be evaluated or read without paying its bit length.

Consider two positive domains, with the number \(d\) of independent roots known:

- ordinary: \(F(X)=\prod_{i=1}^d(X-\lambda_i)\), all \(\lambda_i>1\);
- reciprocal: \(F(X)=\prod_{i=1}^d(X-\lambda_i)(X-\lambda_i^{-1})\), all \(\lambda_i>1\), so the full degree is \(2d\).

**Theorem 1.** Each domain can be identified globally by exactly \(d\) adaptive integer probes. The lower bound is for all real roots in the stated domains, not for just integral or rational coefficients. For \(d\ge3\) a single adaptive round suffices: query 1 and 2, put
\[
 t=\frac{|R_1|^2}{|R_2|},\qquad \rho=\frac{2t}{1+t},\qquad
 K=\left\lceil 2^{100d^3}\rho^{-(2d+5)}\right\rceil,             \tag{1}
\]
and query \(K,2K,\ldots,(d-2)K\). If a lower bound \(\lambda_i\ge L>1\) is known in advance, the same \(d\) indices are nonadaptive, with \(\rho=1-L^{-1}\). For exact rational answers the indices have polynomial bit length in \(d\) and the first two answers; for fixed \(d\), exact algebraic reconstruction is polynomial in the bit length of the whole received transcript.

**Theorem 2.** On the ordinary domain in every odd dimension \(d\ge3\), no \(d\) preassigned probes are globally injective, even if the preassigned exponents may be arbitrary positive real numbers. This is not a statement for the reciprocal domain or for even \(d\). On either domain, for any preassigned distinct positive rates, the same \(d\) rates are injective when all \(\lambda_i\) are sufficiently close to 1 on its right; the threshold can depend on the rates. Thus these local endpoint guarantees do not imply simultaneous global identifiability in the odd ordinary case.

Outside the positive domains we give a separate sharp finite example and an exact reconstruction statement: real monic reciprocal **degree six** polynomials with \(F(1)F(-1)\ne0\) require and are determined by the first six signed cyclic resultants. Over \(\mathbb C\) the sharp initial length in this degree and scope is seven. Section 6 classifies the small fibers; the examples proving sharpness have no roots of unity at all. This resolves only that degree and the printed all-polynomial claim it tests, not the generic consecutive-probe conjecture.

## 2. Positive-root bounds and equal weights

Put \(x_i=\log\lambda_i>0\). In the ordinary case \(R_k>0\), and its normalized log is the sum of the values of
\[
 f_k(x)=\frac1k\log(e^{kx}-1),\qquad
 f'_k(x)=1+g_k(x),\qquad g_k(x)=\frac1{e^{kx}-1}.
\]
For reciprocal pairs the sign of \(R_k\) is always \((-1)^d\). Its normalized log of the absolute value is the sum of
\[
 f_k^*(x)=\frac1k\log\!\left(\frac{(e^{kx}-1)^2}{e^{kx}}\right),
 \qquad (f_k^*)'(x)=1+2g_k(x).
\]
The same formulas define positive-real-rate probes in the ordinary domain, even when \(k\) is not an integer.

In the ordinary case \(t\) in (1) is the product of the numbers \(v_i=(\lambda_i-1)/(\lambda_i+1)\). In the reciprocal case it is the square of that product. Since \(0<v_i<1\), both formulas imply \(0<t<1\) and \(v_i\ge t\) for each \(i\). Thus every candidate matching the first two probes satisfies
\[
 \lambda_i\ge \frac{1+t}{1-t},\qquad
      0<z_i=e^{-x_i}\le 1-\rho.                               \tag{2}
\]
No upper bound on \(\lambda_i\) is required. For \(d=1\), the first probe alone gives \(\lambda_1\) (or \(\lambda_1+\lambda_1^{-1}\) in the reciprocal case). For \(d=2\) the first two probes determine the sum and product: the observed products are \(\prod(\lambda_i\pm1)\) in the ordinary case, and \(\prod(y_i\pm2)\), \(y_i=\lambda_i+\lambda_i^{-1}\), in the reciprocal case. These determine the corresponding two-element multiset.

We use the following equal-weight consequence of the extended complete Chebyshev property. Suppose \(d\) continuously differentiable observation functions have derivative span with an ordered smooth basis \(b_0,\ldots,b_{d-1}\) whose leading Wronskians never vanish on an interval. Then their sums on \(d\)-element multisets in that interval, with multiplicities, identify the multiset.

Indeed let \(C(x)=\#\{i:x_i\le x\}-\#\{i:y_i\le x\}\) for two distinct competing lists. It is an integer step function, zero before and after the data. If its nonzero signs form \(a\) successive alternating runs, its total variation is at least \(2a\): the first and last run cost at least one each and each opposite pair costs at least two. Its total variation is at most \(2d\), even if some atoms coincide. Thus there are at most \(d-1\) sign changes. A linear combination of the first \(a\) basis functions can be made to change sign exactly at those \(a-1\) transitions: impose the zeros homogeneously at one point in each transition (if the signs jump directly, use the jump point). A nonzero combination exists, and an extended Chebyshev system of length \(a\) permits at most \(a-1\) zeros counted with multiplicity. Therefore these zeros are simple, with no others. The common definition/criterion applies on a compact interval containing the atoms. For completeness, the Wronskian criterion follows by induction: divide by the first nonvanishing function, differentiate, and observe that the leading Wronskians of the new differentiated system are the old ones divided by powers of that first function, using triangular operations on rows and expansion of the constant first column. Rolle's theorem with multiplicities then bounds zeros.

Choose the overall sign of the combination \(b\) so that \(C(x)b(x)\ge0\) and it is positive on a set of positive length. On the other hand, equal sums of the original observation functions imply \(\int C b=0\) for their derivative span. For example, write each observation value as its value at a right endpoint minus the integral of its derivative from the atom to that endpoint and use equal counts, proving the identity also for atoms at either endpoint. This is the contradiction.

## 3. A quantitative Wronskian construction

Here \(d\ge3\), \(0<\rho<1\), \(z=e^{-x}\le1-\rho\), and \(D=d-2\). For \(\eta=1\) or 2, the normalized derivative functions of the proposed probes are \(1+\eta g_k\), \(k=1,2,K,\ldots,DK\). Their span has the ordered basis
\[
  1+\eta g_{DK},\quad g_1-g_{DK},\quad g_2-g_{DK},\quad
       g_K-g_{DK},\ldots,g_{(D-1)K}-g_{DK}.                    \tag{3}
\]
This is an invertible change of basis: take the last probe as the first vector and divide differences of every other probe by \(\eta\). The main point is that all leading Wronskians of (3) are nonzero uniformly on the whole half-line, including in the limit of root lists with nearly equal entries.

We first do the determinant for the model list
\[
                         1,\ g_1,\ g_2,\ g_K,\ldots.           \tag{4}
\]
For its first two Wronskians (with functions in columns and derivative orders in rows) \(W_1=1\) and \(W_2=g'_1=-z/(1-z)^2\). The first three give exactly
\[
                            W_3=-2z^3/(1-z^2)^3.              \tag{5}
\]
Indeed \(g'_2/g'_1=2z/(1+z)^2\) and differentiating uses \(-z\,d/dz\); the determinant is \((g'_1)^2(g'_2/g'_1)'\).

Here are explicit estimates for the remaining determinants. For \(0\le j\le d-1\), the geometric series gives
\[
 g_k^{(j)}=(-k)^j\sum_{\ell\ge1}\ell^j z^{k\ell}.
\]
For \(k=1,2\) it implies \(|g_k^{(j)}|/z^k\le M=2^d d!\rho^{-d}\): use \(\ell^j\le j!\binom{\ell+j-1}{j}\) for \(\ell\ge1\). For \(1\le v\le D\) and \(z^K\le1/2\),
\[
 \frac{g_{vK}^{(j)}}{z^{vK}K^j}=(-v)^j+\epsilon,\qquad
          |\epsilon|\le H_d d^j z^K,\qquad H_d=2^{2d+1}d!.     \tag{6}
\]
For this bound, \(\sum_{\ell\ge2}\ell^j u^{\ell-1}\le
u\,2^j j!/(1-u)^{j+1}\) for \(u\le1/2\), by writing \(\ell=a+2\) and using \(a+2\le2(a+1)\). This yields the stated, looser \(H_d\).

For \(r\ge3\) let \(\ell=r-3\), so the leading \(r\)-determinant includes the columns \(g_{vK}\) for \(1\le v\le \ell\). Factor \(Z_r=z^{3+K\ell(\ell+1)/2}\) from the columns, and let \(s_r=3+4+\cdots+(r-1)\) (zero for \(r=3\)). Expanding the constant column uses row zero. To maximize the total power of \(K\), the two small columns must use rows 1 and 2. This leaves the large columns the rows \(3,\ldots,r-1\), whose leading determinant is
\[
 V_r=\det[(-v)^j]_{3\le j\le r-1,\ 1\le v\le\ell}.
\]
It is a nonzero integer, as follows by factoring out \((-v)^3\) and using the ordinary Vandermonde. An empty determinant is 1. Thus the normalized leading contribution is \(V_rW_3/z^3\), of magnitude at least 2. All other row choices of the two small columns leave at most \(s_r-1\) powers of \(K\).

We bound the error uniformly after dividing by \(Z_rK^{s_r}\). At most \(d!\) terms are used in any determinant. Every small column contributes at most \(M\) after factoring its \(z^k\), and each large column contributes at most \((1+H_d)d^{d-1}\) after factoring its power of \(z\) and its row power of \(K\). For the entries in the top power of \(K\), expansion of the products in (6), or telescoping one factor at a time, leaves an extra factor \(d z^K\) in the error relative to this product bound. Include also the at most \(d!\) lower-power terms.

To pass from (4) to (3), at most one column can be replaced by \(g_{DK}\) in any nonzero multilinear correction, because terms with two replacements have equal columns. There are at most \(d\) corrections, with coefficient at most 2. Replacing any included column increases its \(z\)-exponent by at least \(K-2\): the removed exponent was \(0,1,2\), or at most \((D-1)K\). The total derivative orders in any correction are at most \(s_r+3\), so the correction bound after normalization includes only \(K^3 z^{K-2}\) in place of the extra factor. There are still at most two small columns. For \(r=2\), divide instead by \(z\); the correction has at most one derivative order, so the same error bound below applies with leading normalized value \(g'_1/z\) of magnitude at least 1. The first Wronskian is \(1+\eta g_{DK}>0\).

Combining these determinant-term counts, a common bound for both kinds of error, for all \(2\le r\le d\), is
\[
 2^{30d^3}\rho^{-2d}\left(K^{-1}+K^3 z^{K-2}\right).            \tag{7}
\]
For example the constant from the counts is bounded by
\(8d^2d![(1+H_d)d^{d-1}]^d(2^d d!)^2\le2^{30d^3}\) for \(d\ge3\); this follows already from \(d!\le d^d\) and \(\log_2 d\le d\). Use \(z\le 1-\rho\), \(K\ge4\), and \(e^u\ge u^5/5!\) to get
\[
 K^3 z^{K-2}\le K^3 e^{-K\rho/2}\le \frac{3840}{K^2\rho^5}.
\]
At the \(K\) in (1), \(z^K\le1/2\) and (7) is less than \(1/2\) on the entire interval. In particular the error tends relatively to zero also as \(z\to0\); the separate factors \(z,z^2\) in the small columns and the factor \(z^{K-2}\) in the perturbation cannot be dropped. Equations (5)–(7) now prove nonvanishing of (3). Section 2 proves the positive identification assertion, with either \(\eta\).

## 4. Lower bounds and arithmetic meaning

For the adaptive lower bound use the open connected set \(0<x_1<\cdots<x_d\). There are only countably many finite tuples of integer probe indices. For a fixed tuple of length \(r<d\), its analytic observation map has locally constant maximal rank on an open dense subset: if its maximal rank is positive, any nonzero maximal minor is nonzero off a proper analytic zero set; if its rank is zero the assertion is immediate. Intersect these open dense subsets over all such tuples. The intersection is nonempty by Baire. At a point in it, the tuple of probes actually chosen by any proposed deterministic rule using fewer than \(d\) probes has a positive-dimensional local fiber, by the constant rank theorem. Any competitor with the same values follows the exact same decisions and has the same transcript. This proves the lower bound without assuming smoothness or continuity of the probe-selection rule. It does not establish a dimension lower bound for domains restricted to rational coefficients.

For a rational transcript, the arithmetic to compute (1) uses exponentiation of a rational number to an exponent \(2d+5\) and an integer of bit length \(100d^3+1\). Thus the integer indices in binary have polynomial bit length in \(d\) and the bit lengths of the two answers. The values can be far longer. For \(d\ge3\) the query \(K\) itself occurs. Since \(K\ge\rho^{-2}\), (2) gives
\[
 \log |R_K|\ge dK\rho-2d\log2 \ \ge\ d\sqrt K-2d\log2.
\]
Here \(\log\lambda_i\ge-\log(1-\rho)\ge\rho\) and \(1-\lambda_i^{-K}\ge1/2\), with at most two such factors per root. The bit length of the exact rational answer is at least a constant multiple of its positive log-magnitude. Consequently the numerical indices are polynomially bounded in the full transcript bit length (uniformly, the largest is at most \(d-2\) times \(K\)).

Given the responses, solve the ordinary equations \(\prod_i(\lambda_i^k-1)=R_k\) or the reciprocal equations
\(\prod_i(\lambda_i^k-1)^2=|R_k|\prod_i\lambda_i^k\), together with the order and lower bound on the variables. These are rational polynomial equalities and inequalities, of degree \(O(d\max k)\); the asserted uniqueness fixes the sorted real tuple. Standard exact real algebraic algorithms in fixed dimension output it in a real-univariate representation, or equivalently its polynomial coefficients by adjoining their symmetric definitions. For fixed \(d\), these algorithms are polynomial in the degree and coefficient bit size, so this is polynomial in the received transcript bit length. This is not a polynomial bound in the bit length of a hypothetically given small input polynomial, nor a bound for the cost of generating the exact responses, nor a claim of uniform polynomial time in variable \(d\).

## 5. A preassigned-probe obstruction in odd dimension

In the ordinary case, normalize the log observations by their positive rates and sort any fixed \(d\) rates \(0<t_1<\cdots<t_d\). Repeating a rate reduces the number of independent probes and cannot help; for repeated fixed real rates this follows using the constant rank theorem for that single observation map. In the distinct case the Jacobian with respect to the ordered \(x\)-variables is
\[
 J(x)_{ij}=\frac1{1-e^{-t_i x_j}}.
\]
Take fixed \(0<y_1<\cdots<y_d\). Near zero take \(x_j=\varepsilon y_j\). The Laurent series of \(1/(1-e^{-u})\) has first nonzero exponents
\(-1,0,1,3,5,\ldots\), the first two coefficients positive, and the signs of the others \(+,-,+,-,\ldots\) by the even Bernoulli-number formula. The leading determinant uses precisely the first \(d\) distinct exponents: repeating an exponent gives proportional vectors, and among sets of \(d\) distinct exponents the first set has a strictly smaller sum than any other. Its coefficient is the product of those scalar series coefficients times the two generalized power Vandermonde determinants in the positive increasing \(t_i\) and \(y_j\). These determinants are positive, including when the least exponent is \(-1\). One elementary justification is to view the powers as real exponentials after taking logs; Rolle's theorem gives a nonzero determinant for distinct ordered points, and the sign is its confluent Wronskian sign, the usual positive Vandermonde in the exponents. Hence the near-zero Jacobian sign is \((-1)^{(d-2)(d-3)/2}\).

Far away take \(x_j=T+y_j\) with \(T\to\infty\). Subtract row \(d\) from each earlier row; its leading part is now \(e^{-t_iT}(e^{-t_i y_j})_j\) for row \(i<d\), and the last row tends to the constant vector. Move the last row to the first to see a power Vandermonde with **decreasing** exponents \(0,-t_1,\ldots,-t_{d-1}\). The sign is then \((-1)^{d-1+d(d-1)/2}\). The two signs differ by \((-1)^d\).

An injective smooth map on a connected open subset of \(\mathbb R^d\) cannot have two nonsingular Jacobians of opposite sign. Indeed, connect the two centers by a compact path in the domain and choose a fixed small radius with every closed ball along that path inside the domain. Under injectivity the normalized difference of the image at a sphere point and the image at its center gives a homotopy of sphere maps as the center travels. Their degree is constant, whereas at either nonsingular endpoint, for sufficiently small common radius, linearization gives the sign of that endpoint's Jacobian. This proves Theorem 2 for the ordinary case. It yields global noninjectivity, not a claim that the singular or double-fiber locus is generic.

For the stated near-one positive conclusion, use the same Laurent series at a single \(x\to0^+\) in each initial Wronskian. The leading term again uses the first distinct exponents, and the derivatives of \(x^\alpha\) give the falling-factorial Vandermonde in \(\alpha\) (a family of monic polynomials of the respective row degrees), hence the coefficient is nonzero. In the reciprocal derivative basis \(1+2g_t(x)\), the corresponding initial exponents are \(-1,1,3,\ldots\) with nonzero coefficients; the same argument works. Thus all leading Wronskians are nonzero on a sufficiently short interval \(0<x\le\epsilon\); the equal-weight argument applies, including repeated roots. When the rates are integers an exact threshold can also be found by clearing denominators under \(z=e^{-x}\) and isolating rational-polynomial roots near \(z=1\).

## 6. The six-degree reciprocal boundary

Write \(F(X)=X^3P(X+X^{-1})\) with monic \(P(y)=y^3+A y^2+B y+4s\). This parametrizes every monic reciprocal degree-six \(F\). Assume \(F(1)F(-1)\ne0\). Since \(\deg F\) is even, \(\operatorname{Res}(F,X^m-1)=\prod_{\zeta^m=1}F(\zeta)\). Split into primitive shells. The first four values give
\[
 R_1=P(2),\quad R_2=-P(2)P(-2),\quad
       R_3/R_1=P(-1)^2,\quad R_4/R_2=P(0)^2.
\]
If another monic cubic \(Q\) gives the same first two, it differs by \(u(y^2-4)\). For \(u\ne0\) to preserve the squares, both values at \(-1,0\) must change sign, so \(u=2s\ne0\) and \(P(-1)=3s\), i.e. \(B=A+s-1\). Conversely these conditions give exactly that one distinct mate. In particular, outside a proper hyperplane the four readings are unique already. Hillar's generic degree-six inversion in his *Cyclic Resultants*, §5, has a denominator proportional, on the present nonzero domain, to
\(9P(0)^2-16P(-1)^2\). The opposite sign branch of the zero denominator need not be ambiguous; the calculation here classifies the actual fibers.

On the two-element branch, the fifth primitive shell consists of the square of the norm of \(P\) at the two roots of \(y^2+y-1\). Reduce \(P\) and \(Q\) modulo this quadratic; with \(w=A-1\) the reductions are \((w+4s)+(s+1)y\) and \((w-2s)+(1-s)y\). In this quadratic algebra the norm of \(u+v y\) is \(u^2-uv-v^2\). Their norms differ by \(10s(B-1)\), and their sum is \(2(B^2-B-1+5s^2)\). Therefore the fifth readings still agree if and only if
\[
                       B=1\quad\text{or}\quad B^2-B-1+5s^2=0. \tag{8}
\]
The sixth additionally tests \(P(1)^2\), since its other primitive shells are known and \(P(-1)=3s\ne0\). The sixth agrees exactly when \(B=-1\): the two values at 1 are \(2A+5s\) and \(2A-s\). Over the reals, \(B=-1\) is incompatible with (8). Thus six exact signed readings always suffice.

Over \(\mathbb C\), the only remaining unordered double fiber has \(B=-1\) and \(s^2=-1/5\) (so \(A=-s\)); \(P=y^3-sy^2-y+4s\), with its mate obtained by \(s\mapsto-s\). In the seventh primitive shell use \(y^3+y^2-2y-1\). The multiplication determinant of \(P\) modulo this monic polynomial, after reducing \(s^2=-1/5\), is \(6-77s/5\). The norm of \(Q\) has the opposite sign of \(s\); their squares differ by \(-1848s/5\ne0\). Thus seven readings always suffice. This complex example is torsion-free: for real \(y\in[-2,2]\) the imaginary part \(s(4-y^2)\) is nonzero except at \(\pm2\), where the real value \(y^3-y\) is nonzero. Here by imaginary part we mean the coefficient of the nonzero purely imaginary number \(s\). Every root-of-unity trace is real in \([-2,2]\).

For sharpness over \(\mathbb R\), take integral \(P=y^3+y^2+y+4\), \(Q=y^3+3y^2+y-4\). They agree on their first five readings \((18,36,162,576,288)\), and differ on the sixth. Their irreducibility follows from the rational root test; both have negative discriminant, so neither has any root that can be a root-of-unity trace, whose minimal polynomial is totally real. The still simpler pair \(P=y^3+4\), \(Q=y^3+2y^2-4\) agrees on the nonzero first four \((12,48,108,768)\), and separates at the fifth; the same irreducibility and discriminant argument proves torsion-freeness. These pairs directly disprove the all-polynomial reading of Hillar–Levine, Conjecture 1.2 as printed, even after excluding all roots of unity. They do not disprove a generic reading, and the positive reciprocal result of Theorem 1 uses adaptive rather than the conjectured consecutive probes.
