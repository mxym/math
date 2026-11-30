# A bounded-degree factor budget for separated polynomials

An elementary weighted leading-form argument bounds the *total degree* of all low-degree rational factors of a separated polynomial, independently of the input degrees and heights. A prime-log count then excludes a restricted, readable-factor route to uniform prime-only covers. No factorization algorithm or general lower bound is claimed.

## 1. Degree bound

**Theorem.** Let \(A,B\in\mathbb Q[X]\) be nonconstant, of positive degrees \(D,E\). For any integer \(r\ge1\), the sum of total degrees of the irreducible rational factors of \(A(X)-B(Y)\) of total degree at most \(r\) is at most \(2r^4\). If every irreducible factor has total degree at most \(r\), then \(\max(D,E)\le 2r^3\). Factors may be counted with multiplicities, because in fact this polynomial is squarefree.

**Weighted leading forms.** Write \(g=\gcd(D,E)\), \(a=D/g\), \(b=E/g\), \(M=\max(a,b)\), and give \(X,Y\) weights \(b,a\), respectively. Let \(c,d\) be the leading coefficients of \(A,B\). The highest-weight part is \(cX^{ag}-dY^{bg}\). Weighted leading parts multiply in \(\mathbb Q[X,Y]\). Neither coordinate divides this binomial, so the highest-weight part of each nonconstant factor is divisible by neither \(X\) nor \(Y\). It therefore contains both pure-power endpoints. Their common positive weight is \(abk\) for some integer \(k\ge1\). If \(X^iY^j\) occurs at that weight, then \(bi+aj=abk\), hence \(a\mid i\), \(b\mid j\). Thus, writing \(U=X^a,V=Y^b\), this highest-weight part is a homogeneous binary form \(G(U,V)\) of degree \(k\), with both endpoints nonzero.

Every monomial of the factor has total degree at most \(abk/\min(a,b)=Mk\), and the endpoint of larger ordinary degree attains this bound. The forms \(G(U,V)\) multiply, up to a rational scalar, to \(U^g-\eta V^g\), where \(\eta=d/c\in\mathbb Q^\times\). Their dehomogenizations \(G(U,1)\) have degrees \(k\) and partition the simple complex roots of \(U^g-\eta\), with multiplicities. In particular repeated irreducible factors are impossible. If \(K=\lfloor r/M\rfloor\), then factors of degree at most \(r\) contribute only roots of algebraic degree at most \(K\) over \(\mathbb Q\). For \(K=0\) there are no such factors.

**Small-degree roots of a rational binomial.** Let \(h=\gcd(g,\{v_\ell(\eta):\ell\ \text{prime}\})\), ignoring zero valuations and taking \(h=g\) if all are zero. Put \(g_0=g/h\), and choose \(w\in\mathbb Q_{>0}\) with \(|\eta|=w^h\). If \(\lambda^g=\eta\) and \(e=[\mathbb Q(\lambda):\mathbb Q]\), the field-norm identity gives
\[
 g\,v_\ell\!\bigl(\operatorname{Norm}_{\mathbb Q(\lambda)/\mathbb Q}(\lambda)\bigr)
 =e\,v_\ell(\eta)\quad\text{for every prime }\ell.
\]
It follows that \(g_0\mid e\). Also \(\xi=\lambda^{g_0}/w\) satisfies \(\xi^h=\operatorname{sgn}\eta\). It is a root of unity in \(\mathbb Q(\lambda)\). If \(e\le K\), then its order \(t\) has \(\varphi(t)\le K\) and \(g_0\le K\). The elementary inequality \(\varphi(t)^2\ge t/2\) follows by multiplying the prime-power ratios \(\varphi(\ell^u)^2/\ell^u=\ell^{u-2}(\ell-1)^2\); only \((\ell,u)=(2,1)\) has ratio below one, and its ratio is \(1/2\). Hence \(t\le 2K^2\). There are at most \(2K^3\) roots of unity of these orders and degree at most \(K\), and each has at most \(g_0\le K\) preimages. Thus there are at most \(2K^4\) small-degree roots. This proves the stronger total-degree bound \(2MK^4\le 2r^4\).

If all irreducible factors have degree at most \(r\), then all binomial roots have algebraic degree at most \(K\). The map \(\lambda\mapsto\lambda^{g_0}/w\) is onto the roots of \(\xi^h=\operatorname{sgn}\eta\). The latter include a root of order \(h\) when the sign is positive, or \(2h\) when the sign is negative. Thus \(h\le 2K^2\) and \(g\le 2K^3\), giving \(\max(D,E)=Mg\le 2r^3\).

## 2. Obstruction for readable-factor covers

Let \(H\) grow. Suppose that one has \(H^{o(1)}\) templates \(P(X,Y)=A(X)-B(Y)\) with nonconstant \(A,B\in\mathbb Z[X]\). For each template one evaluates at pairs from sets \(I,J\subseteq[-H^C,H^C]\cap\mathbb Z\) for a fixed \(C\ge0\), with \(|I|,|J|\le H^{\beta+o(1)}\) for fixed \(\beta<1/2\). Only pairs with \(P(i,j)\ne0\) count. Make the following specific *readout restriction*:

* Apart from the content of \(P\), the only primes credited to a pair come from the integer values \(F(i,j)\), where \(F\) is a primitive integer representative of a rational irreducible factor of \(P\). Every factor used has total degree at most \(r(H)=H^{o(1)}\) and coefficient bit height at most \(L(H)=H^{o(1)}\). Here bit height is \(\log_2(1+\max |\mathrm{coeff}|)\).
* The positive content of each \(P\) has logarithm at most \(H^{\alpha+o(1)}\) for fixed \(\alpha<1\). All the size bounds are uniform over the templates.

Then these readouts cannot cover all primes in \((H/2,H]\), even if all eligible evaluations are made and their integer prime factors are supplied for free. In fact, the number of primes read in this band is \(o(H/\log H)\).

To see this, fix a template and a valid pair. All \(F(i,j)\) are nonzero, since \(F\) divides \(P\) over \(\mathbb Q\). For \(u=\deg F\), a termwise bound gives
\[
 \log |F(i,j)| \le L(H)\log 2 + C u\log H
                 + \log\binom{u+2}{2}.
\]
By the degree bound and since every \(u\ge1\), the sum of these logarithms at the pair is \(O(r(H)^4(L(H)+\log H))=H^{o(1)}\). For any collection of nonzero integers the sum of log primes in the union of their supports is at most the sum of log absolute values. Accumulating over pairs and templates and counting each template's content once gives a total log prime budget at most \(H^{2\beta+o(1)}+H^{\alpha+o(1)}=o(H)\). But the prime number theorem gives \(\sum_{H/2<p\le H}\log p\sim H/2\). Moreover each prime in the band costs at least \(\log(H/2)\) of the budget.

The result allows arbitrarily high-degree factors to be present in \(P\); it excludes the specified low-degree, low-height readout, not the use of such hidden high-degree factors or of large coefficients, independently prescribed integers, unrestricted difference-factor procedures, or arbitrary sums of progressions. In particular this is not a lower bound for all prime-only covers, nor for integer factorization. The cover reduction it addresses is stated separately in [the uniform prime-only divisor-cover note](FactorUniformPrimeOnlyDivisorCover.md).

## Context and checks

* [Bilu, *Quadratic factors of \(f(x)-g(y)\)* (1999)](https://doi.org/10.4064/aa-90-4-341-355) studies structural classification for a factor of degree at most two.
* [Grenet, *Bounded-degree factors of lacunary multivariate polynomials* (2016)](https://arxiv.org/abs/1412.3570) gives algorithms to find such factors in lacunary inputs, using Newton-polytope arguments.
* [Behajaina, König and Neftin, *The Davenport–Lewis–Schinzel problem on the reducibility of \(f(X)-g(Y)\)* (2026 preprint)](https://arxiv.org/abs/2603.27728) treats reducibility and decomposition of separated polynomials. In the directly compared literature we did not find the same bound or this counting application; this is not a priority claim.

An exact-arithmetic audit checked the weighted leading-form identities, partitions and degree inequalities on 416 bivariate examples, and tested the norm-divisibility and root-count arguments on 432 signed rational binomials. The proof above does not rely on the audit.
