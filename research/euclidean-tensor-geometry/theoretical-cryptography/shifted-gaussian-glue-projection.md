# Shifted discrete Gaussian projections: infinite glue, finite orbits and exceptional widths

An orthogonal projection of a lattice Gaussian has a Gaussian-shaped factor times a periodic fiber mass. In the centered case positivity of Fourier coefficients forces exact equality only for orthogonal lattice splitting. Translations change that conclusion: nonsplit finite gluing can give exactly a single Gaussian, sometimes only at an exceptional width. We rule out all infinite gluing at every shift and width, and give a bit-polynomial criterion for equal-length orthogonal fibers at an algebraic dual nome, without enumerating the finite glue group.

All lattices, spaces, translations and widths considered are given. This is a standalone forward equality of probability laws, not a sampling or inverse problem.

## 1. Orthogonal fibers and statements

Let \(E=U\perp W\) be Euclidean, \(\Lambda\subset E\) a full lattice, and suppose the projection \(\Gamma=\pi_W\Lambda\subset W\) is discrete (then it is full in \(W\)). Let \(D=\Lambda\cap U\), a full lattice in \(U\). For \(y\in\Gamma\), the \(U\)-coordinate of any lift of \(y\) determines a well-defined class \(a(y)\in U/D\), and \(a\) is a homomorphism. Call its image \(H\) the glue. For a supplied center \(c=c_U+c_W\) and \(s>0\), let \(G_{s,c}\) on \(\Lambda\) have weights \(e^{-\pi\|x-c\|^2/s^2}\), and write
\[
             \rho_s(D+z)=\sum_{u\in D}e^{-\pi\|u+z\|^2/s^2}.
\]

**Theorem A.** The projection of \(G_{s,c}\) is some single positive-definite discrete Gaussian on \(\Gamma\) if and only if \(\rho_s(D+z)\) is constant on \(-c_U+H\). If so, the projected Gaussian has exactly the nominal center \(c_W\) and the nominal spherical exponent \(\pi/s^2\). In particular, if \(H\) is infinite this never happens, for any lattice shape, center or positive width. If \(\dim U=1\), the only nontrivial finite case that can succeed at any width has \(|H|=2\); in units of the generator of \(D\) its center is \(1/4\) modulo \(1/2\), and then it succeeds at every width.

Now suppose \(D\) has an orthogonal basis of **equal common length** \(\lambda\), put \(r=\dim U\), and express the elements of \(U/D\) by their normalized coordinates in \((\mathbb R/\mathbb Z)^r\). Write \(x\) for the coordinates of \(-c_U\). For \(0<z<1\) take the dual nome \(z=e^{-\pi s^2/\lambda^2}\). Let
\[
            \mathcal M_x(h)=\sum_{i=1}^r
                           \big(\delta_{x_i+h_i}+\delta_{-x_i-h_i}\big).
\tag{1}
\]
Multiplicities at order-two or zero atoms are included.

**Theorem B.** If \(H\) is finite, the projection is exactly Gaussian at **all** widths if and only if \(\mathcal M_x(h)=\mathcal M_x(0)\) for every \(h\in H\). If \(x\) is rational modulo one, the same equivalence holds at a **single** positive width with algebraic dual nome \(z\). If the multiset test fails, exactness at other widths is possible only at finitely many transcendental dual nomes; a rational example with a nonempty exceptional set is given in §6.

When rational \(x\) and a list of rational coordinate generators for \(H\) are given in binary, the multiset test is deterministic polynomial bit time in that input size. In particular no estimate comparable with the numerical \(|H|\) is used. The algebraic nome is promised in the single-width statement, and the algorithm does not need to represent it.

**Theorem C (diagonal cyclic glue).** Suppose \(H\) adds the same \(k/N\) to all \(r\) coordinates, \(N\ge2\). Let \(\nu=\sum_i\delta_{x_i}\), and let \(\check\nu\) be its reflection under \(u\mapsto-u\). On each orbit under the \(N\)-point translation group, the multiset condition says:
- If \(N\) is odd, the positive-coordinate multiplicities are uniform within each orbit.
- If \(N\) is even, on each orbit the sequences for \(\nu,\check\nu\) are each constant within both parity classes of the cyclic indexing, and their alternating sums add to zero.

In particular the least positive number of equal-length coordinates permitting width-universal exactness in this diagonal model is \(N\) for odd \(N\) and \(N/2\) for even \(N\). These values are achieved by rational centers.

## 2. The fiber identity and the infinite-glue obstruction

For the Gaussian weight above, orthogonality gives the exact marginal
\[
 \Pr[\pi_W(G_{s,c})=y]\ \propto\
          e^{-\pi\|y-c_W\|^2/s^2}\rho_s(D+a(y)-c_U).
\tag{2}
\]
The fiber factor is a positive continuous function of its torus class, bounded above and away from zero. If the marginal were any positive-definite discrete Gaussian, its log ratio to the displayed nominal Gaussian would be a quadratic polynomial on \(\Gamma\). A quadratic polynomial bounded there must have zero quadratic and linear parts: evaluate it along all integer multiples of every lattice direction and polarize. Thus any exact Gaussian has the nominal parameters and the torus factor is constant on the stated coset. The converse is immediate from (2).

If \(H\) is infinite, its closure in \(U/D\) is a compact subgroup with nontrivial connected identity component, a rational subtorus \(S/(S\cap D)\) with positive-dimensional real tangent space \(S\subset U\). These descriptions are standard for closed subgroups of a finite-dimensional torus (or follow by taking annihilators in the free abelian dual). Constancy on a translate of \(H\) implies constancy on its closure and on the corresponding translate of this subtorus. We show directly that a Gaussian periodization is never constant on any such translate.

Write \(c'\in U\) for the translation and \(L_0=D^*\cap S^\perp\), a full lattice in \(S^\perp\) since \(S\) is rational. Fourier expansion of the periodization, up to a fixed positive factor, is
\(\sum_{\xi\in D^*}e^{-\pi s^2\|\xi\|^2}e^{2\pi i\langle \xi,c'+u\rangle}\) with \(u\in S\). Choose \(w_0\in D^*\) whose restriction to \(S\) is nonzero. At the character of \(S/(S\cap D)\) represented by \(k w_0\), \(k\ne0\), the Fourier coefficient on the subtorus is the sum over the fiber \(kw_0+L_0\). By absolute convergence and orthogonal splitting it equals
\[
 e^{-\pi s^2 k^2\|P_S w_0\|^2}e^{2\pi i k\langle P_Sw_0,P_Sc'\rangle}
                 F(kP_{S^\perp}w_0),
 \qquad
 F(v)=\sum_{\ell\in L_0}e^{-\pi s^2\|v+\ell\|^2}
                       e^{2\pi i\langle v+\ell,P_{S^\perp}c'\rangle}.
\tag{3}
\]
The outer prefactor does not vanish, and \(F\) is continuous and \(L_0\)-periodic. Moreover \(F(0)>0\), by Poisson summation: it is a positive normalization times a shifted Gaussian sum over \(L_0^*\). If \(S^\perp=0\), take \(F=1\). In the remaining cases some nonzero integer multiple of \(P_{S^\perp}w_0\) returns arbitrarily close to zero modulo \(L_0\), by compactness and the pigeonhole principle (this includes a periodic multiple returning exactly). For such a \(k\), \(F(kP_{S^\perp}w_0)\ne0\). The represented character is nonconstant, because its restriction is \(kP_Sw_0\ne0\). This contradicts constancy. No approximation of a near-zero coefficient is involved. For example, for the diagonal circle of the square torus translated by \((1/4,-1/4)\), the first harmonic can cancel in pairs, but the second returns exactly to \(F(0)>0\); it would not suffice to assert a fixed first harmonic stays positive.

For one-dimensional \(D\), let \(q=e^{-\pi s^2/\lambda^2}\), with \(\lambda\) its length. The Gaussian periodization, up to a positive constant, is
\[
 \Theta_q(t)=\sum_{m\in\mathbb Z}q^{m^2}e^{2\pi i m t}.
\]
By [Jacobi's product, DLMF 20.5.9](https://dlmf.nist.gov/20.5.E9), it is strictly decreasing as \(t\) runs from \(0\) to \(1/2\), and even and periodic. Indeed each factor \(1+2q^{2j-1}\cos(2\pi t)+q^{4j-2}\) is positive and strictly decreasing, and the product of the remaining positive factors converges to a positive value; the ratio argument using the first strictly decreasing factor makes strictness immediate. A level set contains at most two circle points. Two points in a translate of the order-two subgroup are antipodes and have the same value exactly at quarter shifts. Together with (2)–(3), this proves Theorem A.

## 3. Formal product rigidity and specialization

For equal orthogonal \(D\), Poisson summation makes the fiber mass, up to a factor independent of \(h\), equal to
\(\prod_{i=1}^r\Theta_z(x_i+h_i)\). Here \(\Theta_z(t)\) denotes the preceding one-dimensional function. By taking the logarithm of the Jacobi product, for the positive real nome \(z\),
\[
 \log\frac{\Theta_z(t)}{\Theta_z(0)}
   =2\sum_{k\ge1}\frac{(-1)^{k+1}}{k}
        \big(\cos(2\pi k t)-1\big)\frac{z^k}{1-z^{2k}}.        \tag{4}
\]
This is absolutely convergent and analytic near \(z=0\); the expansion follows by summing the geometric series for the odd-index factors. In comparing two lists of the same length, a first unequal sum of \(\cos(2\pi k t_i)\) at an index \(k\) produces the first unequal coefficient at \(z^k\) in (4), since all the smaller indexed terms match identically and all the larger ones start later. Thus equal product functions give equal sums at all \(k\ge1\). These are exactly the Fourier coefficients, divided by 2, of the sign-symmetrized finite atom list; the zero coefficient is already the same. Fourier uniqueness for finite measures gives equal signed lists. The reverse implication follows by evenness, or by (4). Apply this to every \(h\) to get the width-universal criterion, which does not itself require rational \(x\).

For rational \(x\) and finite \(H\), every scalar phase is rational modulo one. The exact specialization lemma of [the algebraic-nome companion, §2](https://github.com/mxym/math/blob/7e0a2abcb9c7ed055a207ed7b864954a992e72b6/research/euclidean-tensor-geometry/theoretical-cryptography/algebraic-nome-gaussian-forward-identity.md) applies directly to the difference of the two products after division by \(\Theta_z(0)^r\): they are products of \(V_t(\tau)=\theta_{0,t}(\tau)/\theta_{0,0}(\tau)\) with \(z=e^{\pi i\tau}\), \(\tau\) purely imaginary. That lemma forms a finite modular-orbit product, a polynomial in \(j\) with algebraic coefficients. A nonidentically-zero such difference can only vanish at algebraic \(j(\tau)\), and by [Barré-Sirieix–Diaz–Gramain–Philibert's Mahler–Manin theorem](https://link.springer.com/article/10.1007/s002220050044) this cannot occur with algebraic \(z\) in \((0,1)\). The arithmetic fact being used is about the nome, not that \(s\) is algebraic. Moreover there are finitely many such \(j\)-values for one nonzero difference, and each has at most two preimages on the positive imaginary axis modulo inversion and restriction to the usual fundamental domain. If the multiset test fails, pick one offending \(h\) and use that one difference: every exceptional common width must be among these finitely many, all transcendental dual nomes. This uses the established specialization lemma, not a new transcendence result.

## 4. Bit-polynomial orbit test without enumerating the glue

Let \(S_0\) be the distinct atom set of \(\mathcal M_x(0)\), with its multiplicities. For each coordinate \(i\), its projection \(h\mapsto h_i\) is a cyclic subgroup of order \(d_i\), computed as the lcm of the denominators of that coordinate in the supplied generators (after reducing modulo one). If (1) is constant, every orbit point \(x_i+h_i\) and its negative is in \(S_0\), by nonnegativity of the atomic multiplicities. Therefore \(d_i\le |S_0|\le2r\). Reject immediately if this fails; otherwise enumerate all \(d_i\) orbit values for the coordinate, together with their negatives, and reject if a value is outside \(S_0\). This costs only polynomial arithmetic on the binary rationals even if \(|H|\) is much larger.

It remains to check for each \(y\in S_0\) that
\[
  f_y(h)=\sum_i\left(\mathbf1_{\{h_i=y-x_i\}}+
                     \mathbf1_{\{h_i=-y-x_i\}}\right)
\tag{5}
\]
is constant on \(H\). Any target outside the \(i\)-th cyclic range gives an identically zero indicator. For a target \(a/d_i\) in range its character expansion is
\[
 \mathbf1_{\{h_i=a/d_i\}}=\frac1{d_i}\sum_{k=0}^{d_i-1}
                               e^{-2\pi i k a/d_i}\,\chi_i(h)^k,
       \qquad \chi_i(h)=e^{2\pi i h_i}.
\tag{6}
\]
There are at most \(\sum_i d_i\le2r^2\) possible character keys. Record a key by its rational phase values on the supplied generators. Two keys agree on all \(H\) exactly when these tuple values agree, including when the generators have relations. Each coefficient arriving at a key of order \(d\) is a rational multiple of a \(d\)-th root of unity: its denominator in the phase divides \(d=d_i/\gcd(d_i,k)\). Since \(d\le2r\), coefficient vanishing is an exact test by reducing a polynomial of degree less than \(d\) modulo the \(d\)-th cyclotomic polynomial over \(\mathbb Q\); cyclotomic polynomials of bounded numerical index can be constructed by dividing \(X^d-1\) by its lower-divisor factors. All integer and rational bit sizes here are polynomial in the input length, with no factorization of a binary-encoded \(|H|\). Require all nontrivial coefficients to vanish. Constancy then automatically uses the correct value \(f_y(0)\). This proves Theorem B's algorithm, using only the given torus coordinates of the glue generators. For a supplied rational orthogonal-fiber chart these generators are the \(U\)-coordinates modulo \(D\) of lifts of a basis of \(\Gamma\).

## 5. Minimum coordinate count for diagonal cyclic glue

For a fixed orbit \(O=y_0+\{k/N:k\in\mathbb Z\}\), index its points by \(k\in\mathbb Z/N\). Put \(a_k=\nu(\{y_0+k/N\})\) and \(b_k=\check\nu(\{y_0+k/N\})\). After a shift by \(j/N\), the value of (1) at that point is \(a_{k-j}+b_{k+j}\). Fourier-transform in \(k\). At a nonzero frequency \(l\), constancy with respect to \(j\) says that \(\widehat a(l)e^{-2\pi i lj/N}+\widehat b(l)e^{2\pi i lj/N}\) is constant as a function of \(j\). When \(2l\ne0\bmod N\), the two nonconstant characters differ and both coefficients must vanish. At order two they coincide and just their sum vanishes. This proves both directions of the orbit rule in Theorem C.

For odd \(N\), each occupied orbit must have uniform multiplicities, so \(r\) is a positive multiple of \(N\); choose \(x_i=i/N\), \(i=0,\ldots,N-1\), to attain \(N\). For even \(N\), each occupied orbit contributes a multiple of \(N/2\), since each parity class is constant; the minimum is attained by
\[
                x_i=\frac1{2N}+\frac{2i}{N},
                           \quad i=0,\ldots,N/2-1 .
\]
Their common orbit is self-reflecting, with reflection swapping the two parity classes (\(-2/(2N)=-1/N\) is odd in the orbit indexing), so the two alternating terms cancel. In such an orbit the centers need not be uniformly distributed among all \(N\) points. These examples demonstrate why a conclusion requiring every coordinate to have glue order at most two would be incorrect in higher dimensions.

## 6. A rational exceptional translate

Let \(D=\mathbb Z^3\) and let the glue be generated by \((1/2,1/2,1/2)\); it is realized by adjoining the single lift \((1/2,1/2,1/2,1)\) to \(D\subset\mathbb R^4\) and projecting to the fourth axis. Use \(x=(0,7/20,7/20)\) as the negative-center coordinates. Put \(s\) for the nominal width and \(z=e^{-\pi s^2}\). Comparing \(x\) to its nonzero glue translate, as \(z\downarrow0\) the logarithm of the fiber ratio has leading sign equal to
\[
     1+2\cos(7\pi/10)=1-2\sin(\pi/5)<0,
\]
by the first harmonic. As \(s\downarrow0\) (so \(z\uparrow1\)), a one-site real lattice Gaussian sum is led by its nearest integer, with an \(O(1)\) logarithm after removal of the leading exponential even at ties. For a center \(u\in[0,1/2]\) the leading log ratio between \(u\) and \(u+1/2\) is \(\pi[(1/2-u)^2-u^2]/s^2=\pi(1/4-u)/s^2\). The sum of these coefficients for the three coordinates is \(1/4-1/10-1/10=1/20>0\). By continuity the two fiber masses coincide at some finite intermediate width, and there are only two classes to compare. The multisets differ, since \(0\) is an atom in one and not the other. Theorem B makes this a genuinely exceptional transcendental dual nome. No claim about the transcendence of the width itself follows.

## Prior scope

- [Genise–Micciancio–Peikert–Walter, Theorem 1 and Lemma 7](https://cseweb.ucsd.edu/~daniele/papers/PKC2020.pdf) use the fiber identity for max-log approximation under smoothing, not the exact translated classification here. The independent repository [centered field trace note](field-trace-discrete-gaussian.md) proves exact orthogonal splitting for \(c_U=0\). Formula (2) and the centered result are not claimed as new.
- The added general obstruction is the near-return Fourier fiber in (3), which excludes infinite glue without assuming a maximizing phase. For equal orthogonal fibers the combination of (4)–(6) is an exact finite test using a known modular specialization, with the diagonal-coordinate minimum and the single-width example giving two distinct sharp phenomena. No claim is made for arbitrary shapes at finite glue, unequal orthogonal lengths, or exact decision at an arbitrary transcendental nome.

The companion checker compares the sparse decision to explicit finite closures on small inputs, checks a size-\(2^{64}\) structured test without closure enumeration, verifies the diagonal witnesses and the exceptional example's endpoint signs, and checks the exact return in the square-torus example. These are finite consistency tests.
