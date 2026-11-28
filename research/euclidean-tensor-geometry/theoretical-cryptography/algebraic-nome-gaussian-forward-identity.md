# Exact heterogeneous Gaussian forward-law equality at an algebraic common nome

Discrete Gaussian sums at a common width admit a simple description by their columns. At unrelated widths this cannot hold in general, even on the binary group. Nevertheless a large class of heterogeneous widths has an exact, bit-polynomial comparison. The arithmetic assumption is on the common **nome** (the base in the integer Gaussian weights), not on a numerical separation between probabilities. A modular-function specialization theorem turns a formal power-series identity into a valid exact test at one specified value.

## 1. Results

Let \(G\) be a finite abelian group in supplied invariant-factor coordinates, with its moduli binary encoded. A forward law is specified by
\[
       X=A+\sum_{i=1}^m x_i Z_i,\qquad
       \Pr[Z_i=k]=\frac{z^{a_i k^2}}{\sum_{\ell\in\mathbb Z}z^{a_i\ell^2}},
       \qquad 0<z<1,
\tag{1}
\]
where \(A,x_i\in G\) and the positive rational labels \(a_i\) are supplied exactly, the \(Z_i\) are independent, and both laws to be compared use the same base \(z\). Real powers of \(z\) mean the positive branch. A zero column has no effect. In the usual precision notation, the precisions of the coefficient Gaussians are \(a_i\log(1/z)\); they may thus be unequal and span a large range.

**Theorem.**
1. If \(z\) is algebraic, two such forward laws agree exactly if and only if their shifts agree and their multisets of pairs
\[
                (a_i,\{x_i,-x_i\}),\qquad x_i\ne0,
\tag{2}
\]
are identical, with multiplicity. This is a deterministic polynomial-bit test by normalization and sorting. It constructs no Fourier table, evaluates no theta constant, and does not factor an integer group order or construct a modular curve.
2. For any fixed pair of specifications whose data in (2) or shifts differ, the set of real \(z\in(0,1)\) at which the laws agree is finite and contains only transcendental numbers. Such a nonempty exceptional set exists, even for the binary group and three terms distributed across the two specifications.
3. For an algebraic \(z\), a law with at least one nonzero column cannot have all algebraic masses. More precisely, a Fourier coefficient at a character nontrivial on any input column has transcendental value. Fourier coefficients at characters trivial on all columns are the usual shift phases.

More generally, fix any finite list of specifications with rational labels and use a common variable \(z\). Any polynomial with algebraic coefficients in finitely many of their point probabilities and Fourier values vanishes at one algebraic base in \((0,1)\) if and only if it vanishes as a function of \(z\). This specialization fact is the shared mechanism behind the theorem, not a statement that different point probabilities are individually algebraically independent.

## 2. Specialization for ratios of theta constants

Clear the denominators of all \(a_i\), using a single positive integer \(D\). Put \(w=z^{1/D}\), and \(m_i=Da_i\in\mathbb Z_{>0}\). At a real base let \(\tau\) be positive imaginary with \(w=e^{\pi i\tau}\). The ordinary modular nome is \(\mathfrak q=e^{2\pi i\tau}=w^2\). In particular \(\mathfrak q\) is algebraic whenever \(z\) is. For rational characteristics write
\[
 \theta_{r,s}(\tau)
   =\sum_{k\in\mathbb Z}
       e^{\pi i(k+r)^2\tau+2\pi i(k+r)s},\qquad
 V_b(\tau)=\frac{\theta_{0,b}(\tau)}{\theta_{0,0}(\tau)} .
\tag{3}
\]
The denominator has no zero in the upper half-plane by the Jacobi product. At a character \(\chi\), with \(\chi(x_i)=e^{2\pi i b_i}\), the Fourier law in (1) is \(\chi(A)\prod_i V_{b_i}(m_i\tau)\). Every \(b_i\) is rational. All phases appearing in Fourier inversion are algebraic.

We give the needed modular specialization lemma. Any expression \(F(\tau)\) formed by polynomials over \(\overline{\mathbb Q}\) in finitely many \(V_b(m\tau)\), \(b\in\mathbb Q,m\in\mathbb Z_{>0}\), has the following property:
\[
 \text{If }F\not\equiv0\text{ and }F(\tau_0)=0,\quad j(\tau_0)\in\overline{\mathbb Q}.
\tag{4}
\]
First \(V_b\) has a finite orbit under precomposition by \(\mathrm{SL}_2(\mathbb Z)\). Indeed the elementary theta characteristic transformations under \(\tau\mapsto \tau+1\) and \(\tau\mapsto -1/\tau\) are respectively
\[
 \theta_{r,s}(\tau+1)=e^{-\pi i r(r-1)}
                 \theta_{r,s+r-1/2}(\tau),\qquad
 \theta_{r,s}(-1/\tau)=(-i\tau)^{1/2}e^{2\pi i rs}
                 \theta_{s,-r}(\tau).
\tag{5}
\]
The first uses \(k^2\equiv k\bmod2\), and the second is Poisson summation. In a ratio the common square-root factor cancels. Reducing the characteristics modulo integers only contributes a root of unity. Choose a common even denominator \(N\) for the characteristics. The transformations stay in this finite characteristic grid and all multipliers belong to a fixed root-of-unity group of denominator dividing \(2N^2\). Thus there are only finitely many translates. Their Laurent–Puiseux expansions at the cusp have algebraic coefficients and finitely many negative terms (when the denominator of the ratio is not identically zero, as is the case here).

The same holds after the positive integer rescaling \(\tau\mapsto m\tau\). For \(\gamma\in\mathrm{SL}_2(\mathbb Z)\) put \(M=\operatorname{diag}(m,1)\gamma\). Integer row operations of determinant one put this matrix of determinant \(m\) in upper triangular form \(\left(\begin{smallmatrix}a&b'\\0&d\end{smallmatrix}\right)\), \(a,d>0,\ ad=m,\ 0\le b'<d\): use the positive gcd of the first column and then reduce the other top entry modulo \(d\). Hence \(V_b(m\,\gamma\tau)\) is one of the finite unscaled translates, evaluated at \((a\tau+b')/d\). There are finitely many triples \((a,b',d)\). Substitution in the Laurent–Puiseux expansion multiplies coefficients only by roots of unity and introduces only rational exponents. Every translate is holomorphic on the upper half-plane, since the defining \(\theta_{0,0}\) has no zeros there and the argument remains in the upper half-plane.

Consequently \(F\) has a finite orbit of holomorphic functions with algebraic Laurent–Puiseux expansions at infinity. The product of those orbit functions is invariant under the full modular group, since the group permutes the orbit. Its expansion at infinity is a Laurent series in integral powers of \(\mathfrak q=e^{2\pi i\tau}\) by invariance under translation, with algebraic coefficients, and finitely many negative terms. Such a function is a polynomial in \(j\) over \(\overline{\mathbb Q}\). For this last step one can successively subtract multiples of powers of \(j=\mathfrak q^{-1}+744+\cdots\) to remove the principal part; the remaining invariant holomorphic function descends to the compact modular curve with no poles, so is constant. The coefficients used in this subtraction, including the final constant, are algebraic. If \(F\not\equiv0\), then no translate vanishes identically and the polynomial is nonzero. At a zero of \(F\) it vanishes, proving (4).

We now use the **Mahler–Manin theorem** of [Barré-Sirieix, Diaz, Gramain and Philibert](https://link.springer.com/article/10.1007/s002220050044): \(\mathfrak q\) and \(j(\tau)\) cannot both be algebraic when \(0<|\mathfrak q|<1\). It also follows from [Nesterenko, *Modular functions and transcendence questions*, Theorem 1](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf): for algebraic \(\mathfrak q\), \(E_2,E_4,E_6\) are algebraically independent, and \(j=1728 E_4^3/(E_4^3-E_6^2)\) cannot be algebraic. Thus (4) rules out a nonzero expression \(F\) vanishing at any algebraic \(z\). Fourier inversion writes each point probability as an algebraic linear combination of the specified theta products, so the same conclusion applies to all polynomial relations in the theorem.

## 3. Reading formal identities without enumerating characters

Fix \(\chi\), and set \(w=e^{\pi i\tau}\). The expansion at the small-nome end is
\[
 V_{b_i}(m_i\tau)
   =1+w^{m_i}\bigl(\chi(x_i)+\chi(-x_i)-2\bigr)
       +O(w^{2m_i}).
\tag{6}
\]
The displayed coefficient comes from the two terms \(k=\pm1\) and the common normalization. For two formally equal laws, constant Fourier coefficients in this expansion, over all \(\chi\), first give \(\chi(A)=\chi(A')\), hence \(A=A'\). Now take the smallest remaining exponent in either list after discarding zero columns. In the difference of the products at that exponent, (6) compares the Fourier transforms of the signed group measures
\[
      \sum_{i:m_i=m}(\delta_{x_i}+\delta_{-x_i}-2\delta_0)
\tag{7}
\]
in the two lists. Equality for every \(\chi\) gives equality of these measures. Their nonzero coordinates give exactly the corresponding unordered-sign multisets, also for nonzero elements of order two, where a term contributes twice at the same element. Remove all matched factors (they are nonzero analytic functions), and repeat through the next exponent. This proves the only-if direction. The converse is immediate because \(Z_i\) at a given label has a symmetric law. The same reasoning shows that if the specifications differ, then at least one character has a formally nonzero difference.

This formal proof uses the full dual only as a mathematical separation argument. For algebraic \(z\) a numerical equality is first forced back to a formal equality by (4). To perform the test one only compares shifts, rational labels, and the canonical representative of each sign pair, e.g. the smaller of the two invariant-factor coordinate lists. Clearing denominators and the resulting value \(z^{1/D}\) are proof devices; the algorithm need not represent that algebraic number, whose degree can be large, or evaluate a single Fourier value.

For the transcendental-value assertion, if \(\chi\) is nontrivial on some column, take the smallest \(m\) at which this happens. A factor trivial at \(\chi\) is identically 1; each active term in the coefficient in (6) is strictly negative real. Hence the product times \(\chi(A)\) is not constant. If its value at an algebraic \(z\) were algebraic, apply the specialization lemma to the difference with that constant to get a contradiction. If every point probability were algebraic, so would be every Fourier value, and some character is nontrivial on any given nonzero element of \(G\). This proves part 3.

## 4. The real exceptional set is finite and can be nonempty

Take a character for which the difference is nonzero as a function. By the proof of (4), any collision across all characters forces \(j(\tau)\) into the finite root set of one nonzero polynomial over \(\overline{\mathbb Q}\). On the positive imaginary axis any value has at most two preimages: on \(\tau=iy\), \(y\ge1\), it lies in the usual fundamental domain where \(j\) separates modular orbits, and \(0<y<1\) is taken to \(y>1\) by inversion \(\tau\mapsto -1/\tau\). Thus the original real \(z\)'s form a finite set, and they are transcendental by the previous argument.

For a collision, take \(G=C_2\), all nonzero columns the generator, with one exponent-2 term in the first law and two exponent-3 terms in the second. Set \(z=e^{-t}\), and let \(\psi(t)\) be the Fourier value of the precision-\(t\) integer Gaussian at the nontrivial binary character. As \(t\to\infty\), \(\psi(t)=1-4e^{-t}+O(e^{-2t})\) by the first two terms of numerator and denominator. As \(t\downarrow0\), Poisson summation gives \(\psi(t)\sim 2e^{-\pi^2/(4t)}\): the two closest half-shifted dual terms dominate, and the denominator's unshifted sum tends to one after removing the same prefactor. Consequently \(\psi(2t)<\psi(3t)^2\) for large \(t\), and \(\psi(2t)>\psi(3t)^2\) for small \(t\). By continuity they agree at some finite positive \(t\). On \(C_2\) this is equality of the laws. The exact crossing requires a transcendental \(z\); no root isolation or transcendence of \(t\) itself is claimed.

## 5. Prior scope

The [common-width forward-law theorem](gaussian-log-harmonic-factorization.md) obtains sign-multiset rigidity for arbitrary single width by first-harmonic domination. It specifically does not classify heterogeneous schedules. The present result uses classical theta transformations and the known \(j\)-nome transcendence theorem, not new transcendence of modular values, to settle heterogeneous rational labels at one algebraic common base. Known algebraic independence results such as [Elsner–Tachiya](https://arxiv.org/abs/1603.04528) concern values of individual scaled standard theta constants; they do not identify whole forward laws on a supplied finite group. The exact specialization claim here is formal-to-value preservation, not independence of a general collection of theta values. Unrelated precision scales and arbitrary exceptional real bases remain outside the decision theorem. All distributions, maps, shifts and widths are supplied; there is no inference from observations or cryptographic security claim.
