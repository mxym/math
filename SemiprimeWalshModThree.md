# A quarter-degree transition for modulo-three Walsh mass

**Scope.** A finite-dimensional result on the Boolean cube and its consequences for representing two fixed-length integer predicates by real polynomials. Both predicates return a Boolean value on every input in their stated domain. This note concerns recognition and representation only.

## 1. The modular mass theorem

On \(\{0,1\}^m\) use normalized counting measure, write \(w(x)=\sum_{j=1}^m x_j\), and use the orthonormal characters \(W_S(x)=(-1)^{\sum_{j\in S}x_j}\). Let \(\Pi_d\) be orthogonal projection onto the characters with \(|S|\le d\). The degree of a function is the largest \(|S|\) with nonzero Walsh coefficient; this agrees with the degree of its multilinear polynomial.

For every \(\lambda>0\), every residue \(r\bmod 3\) and every (possibly complex) polynomial \(P=\Pi_d P\),
\[
 \left|\mathbb E\bigl[|P|^2\,1_{w\equiv r\bmod3}\bigr]
                -\tfrac13\|P\|_2^2\right|
 \le \tfrac23
  \exp\!\left(2\lambda d-\lambda m
             +m\operatorname{arsinh}\!\left(\tfrac12\sinh\lambda\right)\right)
  \|P\|_2^2.                                                     \tag{1}
\]
In particular, for each fixed \(0<\delta<1/4\), the relative error is \(O(e^{-c_\delta m})\) uniformly whenever \(d\le(1/4-\delta)m\).

The constant \(1/4\) is sharp as a limiting threshold: for every fixed \(0<\delta<1/4\), integer \(d\ge(1/4+\delta)m\), and any specified \(r\), for sufficiently large \(m\) there is a nonzero real \(P=\Pi_d P\) for which
\[
 \frac{\mathbb E[|P|^2\,1_{w\equiv r\bmod3}]}{\|P\|_2^2}
       =O(e^{-c'_\delta m}).                                   \tag{2}
\]
The constants are independent of \(r\); the statements do not locate the critical window around \(d=m/4\).

The theorem applies unchanged with \(w\) replaced modulo 3 by an affine form \(b+\sum_j a_j x_j\) with all \(a_j\equiv\pm1\bmod3\). For \(a_j=-1\), replace \(x_j\) by \(1-x_j\), adjusting the constant. Coordinate complements only multiply Walsh coefficients by signs, preserving degrees, supports and norms. In particular the form may be an integer written in binary with any set of bits fixed in advance: \(2^j\equiv(-1)^j\bmod3\) for both low and high positions.

### 1.1. Compression bound

Let \(D\) denote multiplication by \(e^{2\pi i w/3}\). In the one-coordinate Walsh basis \((1,(-1)^x)\), multiplication by \(e^{i\theta x}\) is
\[
 e^{i\theta/2}
 \begin{pmatrix}
 \cos(\theta/2)&-i\sin(\theta/2)\\
 -i\sin(\theta/2)&\cos(\theta/2)
 \end{pmatrix}.
\]
Let \(K\) act diagonally on Walsh coefficients by \(K W_S=|S| W_S\). Then
\[
 \|\Pi_d D\Pi_d\|
 \le e^{2\lambda d}\|e^{-\lambda K}D e^{-\lambda K}\|,
\]
by inserting \(e^{\lambda K}\Pi_d\) on both sides. The middle operator is a tensor product of one-coordinate matrices. Ignoring a scalar of absolute value one, each is \(e^{-\lambda} B\), where
\[
 B=
 \begin{pmatrix}
 c e^\lambda &-i s\\
 -i s &c e^{-\lambda}
 \end{pmatrix},\qquad c=1/2,\quad s=\sqrt3/2 .
\]
Indeed \(e^{-\lambda K}\) acts as \(\operatorname{diag}(1,e^{-\lambda})\) per coordinate. The matrix \(B\) has determinant 1 and \(\operatorname{tr}(B^*B)=2+4c^2\sinh^2\lambda\). Its two singular values are therefore \(\exp(\pm\operatorname{arsinh}(c\sinh\lambda))\). The operator norm of the tensor product is the product of the coordinate norms. The opposite phase has the same estimate, either by the adjoint or by changing \(s\) to \(-s\). Expanding \(1_{w\equiv r}\) as the sum of the constant and the two phases divided by 3 proves (1). Since \(\operatorname{arsinh}(\sinh\lambda/2)=\lambda/2+O(\lambda^3)\) as \(\lambda\to0\), a sufficiently small fixed \(\lambda>0\) depending on \(\delta\) makes the exponent at most \(-c_\delta m\) below the stated threshold.

### 1.2. A real sharpness witness

For the half phase \(g(x)=e^{i\pi(w(x)-r)/3}\), the Walsh coefficient of \(g\) at \(S\) has absolute square
\[
 (1/4)^{|S|}(3/4)^{m-|S|}.
\]
This follows by tensoring \((1+e^{i\theta})/2\) and \((1-e^{i\theta})/2\) with \(\theta=\pi/3\); their squared magnitudes are \(\cos^2(\theta/2)\) and \(\sin^2(\theta/2)\), respectively. The opposite half phase has the same squared magnitudes. Thus for \(G(x)=\sin(\pi(w(x)-r)/3)\), the triangle inequality applied to \(G=(g-\bar g)/(2i)\) gives
\[
 \|(I-\Pi_d)G\|_2^2
    \le \Pr\{\operatorname{Bin}(m,1/4)>d\}.
\]
This is a tail **bound** for \(G\), not an assertion that the real sine itself has binomial energy. We have \(\|G\|_2^2=1/2+O(2^{-m})\), since the squared sine equals \((1-\cos(2\pi(w-r)/3))/2\) and the mean of the full phase has absolute value \(2^{-m}\). Also \(G=0\) on \(w\equiv r\bmod3\). The real projection \(P=\Pi_d G\) therefore has exponentially small squared mass on that residue and norm bounded away from zero, by Hoeffding's inequality on the indicated binomial tail. This proves (2).

## 2. Boolean functions supported off one residue

Let \(f:\{0,1\}^m\to\{0,1\}\), with density \(\mu=\mathbb E f>0\), vanish on one residue \(w\equiv r\bmod3\), or on an equivalent signed form as above.

### 2.1. Exact degree

The full phase \(D_r(x)=e^{2\pi i(w(x)-r)/3}\) has binomial squared Walsh mass at degree \(j\): it is
\(\Pr\{\operatorname{Bin}(m,3/4)=j\}\). This is the same one-coordinate calculation as before, now with \(\theta=2\pi/3\). Overall constants and the signs from complements have no effect on the squared magnitudes. On the other two residues \(\Re D_r=-1/2\), whence \(|\langle f,D_r\rangle|\ge\mu/2\). If \(f=\Pi_d f\) and \(d\le 3m/4\), Parseval, Cauchy–Schwarz and the lower binomial tail give
\[
 \mu/2\ \le\ \sqrt\mu\,\|\Pi_d D_r\|_2
       \ \le\ \sqrt\mu\,e^{-(3m/4-d)^2/m}.
\]
Consequently
\[
 \deg(f)\ \ge\ 3m/4-\sqrt{m\log(2/\sqrt\mu)}.                  \tag{3}
\]
The statement is automatic if \(d>3m/4\). This is a lower bound, not an exact evaluation of the degree.

### 2.2. Constant pointwise error

Fix \(0<\epsilon_0<1/2\), and suppose \(P\) is real and \(|P(x)-f(x)|\le\epsilon_0\) at **every** point of the cube. First note that no polynomial \(Q\) of degree at most \(m/8\) can have pointwise error at most \(\sqrt\mu/8\), for sufficiently large \(m\) independent of \(\mu\). Such a \(Q\) would have \(\|Q\|_2^2\ge(7/8)^2\mu\), whereas its squared mass on the excluded residue is at most \(\mu/64\). But (1) with fixed \(\delta=1/8\) makes that mass at least \(\|Q\|_2^2/4\).

For the amplification step, \(L=(P+\epsilon_0)/(1+2\epsilon_0)\) is in \([0,1]\) at each cube point. On negative points \(L\le 2\epsilon_0/(1+2\epsilon_0)<1/2\); on positive points \(L\ge1/(1+2\epsilon_0)>1/2\). For odd \(k\), compose \(L\) with the univariate polynomial \(\sum_{j>k/2}\binom{k}{j}t^j(1-t)^{k-j}\). Hoeffding's inequality bounds its pointwise error by \(e^{-c_{\epsilon_0} k}\). We may choose \(k=O_{\epsilon_0}(\log(2/\mu))\) to make this at most \(\sqrt\mu/8\). The composition's degree, after multilinearizing on the cube, is at most \(k\deg P\). It follows that
\[
 \deg_{\epsilon_0}(f)\ \ge\
 \frac{c_{\epsilon_0}m}{\log(2/\mu)}                         \tag{4}
\]
for all sufficiently large \(m\). In (4), \(\deg_{\epsilon_0}\) means uniform, two-sided pointwise approximation, not approximation for an input sampled uniformly without conditioning.

### 2.3. Walsh sparsity (degree unrestricted)

Write \(s(P)=|\{S:\widehat P(S)\ne0\}|\). For \(Q\) with \(s\) terms,
\[
 |\langle |Q|^2,D_r\rangle|
 \le \bigl(\sqrt3/2\bigr)^m\|\widehat Q\|_1^2
 \le \bigl(\sqrt3/2\bigr)^m s\|Q\|_2^2.
\]
The first step uses the largest absolute Walsh coefficient of the full phase and the convolution formula for \(|Q|^2\) on the cube. Hence relative modular equidistribution regulates the squared mass if \(s\le(2/\sqrt3)^m/8\), and the same \(\sqrt\mu/8\) error contradiction applies. For the amplified polynomial in §2.2 the support is contained in the \(k\)-fold sumset of \(\operatorname{supp}\widehat P\cup\{\varnothing\}\) in the binary vector space, and thus has size at most \((s(P)+1)^k\). This gives \(\log(s(P)+1)\ge c_{\epsilon_0}m/\log(2/\mu)\) at fixed pointwise error. In the exact Boolean case, the direct bound \(\mu/2\le (\sqrt3/2)^m\|\widehat f\|_1\), before squaring the polynomial, gives the stronger \(s(f)\ge(\mu/4)(4/3)^m\) by Parseval.

## 3. Application to two integer predicates

Fix integer \(n\), with inputs all integers in \([2^{n-1},2^n)\). The leading one is not a variable. All asymptotics are for sufficiently large \(n\).

- **Ordinary semiprime recognition:** accept exactly products of two primes, allowing equal primes. Restrict the least significant bit to 0; this gives a lower bound for any representation of the full predicate. The remaining \(m=n-2\) variable bits parameterize \(N=2q\) with \(2^{n-2}\le q<2^{n-1}\). On this subcube acceptance is precisely the primality of \(q\); it is incompatible with \(3\mid N\) for large \(n\). Its density on this subcube is \(\asymp1/n\) by the prime number theorem. Degree and Walsh support size cannot increase upon restricting the input: each character either becomes a character on fewer coordinates, up to a sign, or combines with another such term.
- **Balanced semiprime recognition:** put \(H=2^{n/2}\), and accept precisely the products of two distinct primes in \([3H/4,H)\). No accepted input is divisible by 3. With the leading bit fixed, \(m=n-1\). The density is \(\gg n^{-2}\): independently choose one prime from \((.80H,.85H)\) and one from \((.90H,.95H)\), using the prime number theorem on these fixed-ratio intervals. All products lie in \((H^2/2,H^2)\); unique factorization and disjoint intervals ensure distinct products for distinct pairs.

Thus both full predicates have exact real degree at least \(3n/4-O(\sqrt{n\log n})\) and fixed-error pointwise approximate degree \(\Omega_{\epsilon_0}(n/\log n)\). An exact representation of either predicate has \(\gg n^{-2}(4/3)^{n-2}\) nonzero Walsh coefficients, and for fixed error \(\epsilon_0\) every approximant has at least \(\exp(\Omega_{\epsilon_0}(n/\log n))\) such coefficients. The results are not lower bounds for arbitrary circuits or for computations that access the entire integer in one operation; they do not assert any corresponding bounds for weaker average-error models or a tight constant-error degree.

## 4. Relation to prior work

[Ivanisvili, Klein and Vershynin, *Covering the hypercube, the uncertainty principle, and an interpolation formula*](https://arxiv.org/abs/2310.13277) already study polynomial testing on weight classes divisible by a modulus; their interpolation theorem for degrees below the floor of the number of variables divided by the modulus gives an exact-vanishing obstruction without a density assumption. That is distinct from normalized squared-mass bounds and a matching approximate concentration example at the scale in §1. [Polyanskiy and Samorodnitsky, *Improved log-Sobolev inequalities, hypercontractivity and uncertainty principle on the hypercube*](https://arxiv.org/abs/1606.07491) prove sharp cube uncertainty by measuring ordinary support size versus Walsh Hamming-ball concentration; a single residue class here has constant density and the problem uses its specific modular structure. [Bourgain, *Prescribing the binary digits of primes II*](https://arxiv.org/abs/1307.0398) and [*On the Fourier–Walsh spectrum of the Möbius function*](https://arxiv.org/abs/1112.1423) concern digit constraints and arithmetical Fourier–Walsh spectra, respectively; the arguments above use no cancellation theorem about the particular prime products. The real polynomial representation model is classical; see [Beals, Buhrman, Cleve, Mosca and de Wolf, *Quantum lower bounds by polynomials*](https://arxiv.org/abs/quant-ph/9802049). None of these comparisons is a claim of priority for the quarter-degree statement or the corollaries.
