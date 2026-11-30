# The near-diagonal variance of boxed semiprimes at prime moduli

The sequence here is the set of products from two fixed, disjoint prime intervals. We average over prime moduli, not all integer moduli. At the scale where the number of available products is comparable to the number of residue classes, the averaged variance is asymptotic to its diagonal contribution.

## Statement

Fix \(0<a<b<c<d\) and \(B>0\). Write \(Y=X^2\), \(L=\log X\), and
\[
 \mathcal A_X=\{pq:p,q\ {\rm prime},\ aX<p\le bX,\ cX<q\le dX\},\qquad
 M=|\mathcal A_X|\sim (b-a)(d-c)Y/L^2.
\]
Unique factorization and the disjoint boxes make this a set of \(M\) distinct products. Let \(\mathcal P_Q=\{\ell: Q<\ell\le2Q,\ \ell\text{ prime}\}\). Assume \(Y/L^B\le Q\le Y\). For \(\ell\in\mathcal P_Q\) and \(r\in(\mathbb Z/\ell\mathbb Z)^\times\), define
\[
 R_\ell(r)=|\{n\in\mathcal A_X:n\equiv r\bmod\ell\}|,\quad
 V_\ell=\sum_r\left(R_\ell(r)-\frac M{\ell-1}\right)^2,\quad
 C_\ell=\sum_r R_\ell(r)(R_\ell(r)-1).
\]
All products are units for these moduli when \(X\) is large, since \(Q>dX\).

For each fixed \(0<\eta<1\) and \(A>0\), uniformly in this range,
\[
 \sum_{\ell\in\mathcal P_Q} C_\ell
 =M^2\sum_{\ell\in\mathcal P_Q}\frac1{\ell-1}
  +O\left(\frac{YQ}{L^5}(1+Y/Q)^\eta+\frac{Y^2}{L^A}\right).             \tag{1}
\]
The implied constant can depend on the boxes, \(B,\eta,A\). In particular,
\[
 \sum_{\ell\in\mathcal P_Q}V_\ell
 =M|\mathcal P_Q|\bigl(1+O(1/L)\bigr) .                               \tag{2}
\]
In (2) the error constant depends only on the fixed boxes and \(B\). The off-diagonal main term in (1) is an asymptotic whenever \(Q=o(Y)\), in particular when \(Q\asymp M\). For \(Q\asymp Y\) it need not be an asymptotic, but (2) still is.

If \(Q=o(M)\) in the indicated range, almost every pair \((\ell,r)\) with \(\ell\in\mathcal P_Q\) and \(r\ne0\bmod\ell\) is represented. Indeed a missing class contributes at least \((M/(2Q))^2\) to \(V_\ell\), so by (2) the proportion missing is \(O(Q/M)\). If \(Q/M\to\infty\), the proportion represented, instead, is at most \(O(M/Q)\) by counting. At \(Q\asymp M\), the result concerns the second factorial moment, not a Poisson law, an exact coverage proportion, or a statement at every prime modulus.

## Proof

Write \(e(t)=\exp(2\pi it)\) and fix an integer \(K=\lceil C_0Y/Q\rceil\), with \(C_0>bd-ac+1\). A positive difference \(n-n'\) between two products in \(\mathcal A_X\) divisible by \(\ell\) has the unique form \(k\ell\) with \(1\le k\le K\). Define
\[
 S(\alpha)=\sum_{n\in\mathcal A_X}e(\alpha n),\qquad
 P(\beta)=\sum_{\ell\in\mathcal P_Q}e(\beta\ell).
\]
For each \(k\ge1\) let \(D_k\) be the number of triples \((n,n',\ell)\) with \(n,n'\in\mathcal A_X\), \(\ell\in\mathcal P_Q\) and \(n-n'=k\ell\). Orthogonality gives
\[
 D_k=\int_0^1 |S(\alpha)|^2 P(-k\alpha)\,d\alpha,\qquad
 \sum_{\ell}C_\ell=2\sum_{k\le K}D_k,\qquad
 \int_0^1 |S(\alpha)|^2\,d\alpha=M.                                    \tag{3}
\]
The factor 2 accounts for negative differences and the diagonal is excluded from \(D_k\).

### Uniform arc decomposition

For an arbitrarily large target logarithmic saving, choose \(H\) sufficiently large in terms of it and \(B\), and set \(U=L^{H+B+2}\). Define the major arcs on \(\mathbb R/\mathbb Z\) by \(|\alpha-j/v|\le U/Y\), for each reduced \(j/v\) with \(v\le U\). They are disjoint for large \(X\) and have total measure \(O(U^3/Y)\). Otherwise \(\alpha\) is minor.

If \(\alpha\) is minor, Dirichlet approximation applied to \(-k\alpha\) with cutoff \(\lfloor Q/L^H\rfloor\) gives a reduced \(h/w\) with
\[
 |\!-k\alpha-h/w|\ll L^H/(wQ),\qquad
 |\!-k\alpha-h/w|\le w^{-2},\qquad
 w\le Q/L^H .
\]
If \(w\le L^H\), division by \(k\) would give a rational approximation to \(\alpha\) of reduced denominator at most \(kw\le K L^H<U\), with distance \(O(L^H/(k w Q))\le U/Y\), a contradiction. This remains valid modulo one by using real lifts. Thus \(L^H<w\le Q/L^H\), simultaneously for the approximation chosen for each \(k\le K\). The classical Vaughan estimate for weighted prime exponential sums at length \(z\asymp Q\) is
\[
 \sum_{\ell\le z,\ \ell\ {\rm prime}}(\log\ell)e(\beta\ell)
 \ll (z/\sqrt w+z^{4/5}+\sqrt{zw})(\log z)^4
 \qquad (|\beta-h/w|\le w^{-2},\ w\le z).
\]
Partial summation on \([Q,2Q]\) gives \(P(-k\alpha)\ll_T QL^{-T}\) for any prescribed \(T\), by increasing \(H\). By (3), the minor-arc contribution is \(O_T(YQ L^{-T})\) for each \(k\). No minor-arc bound for the product sum is used.

On a major arc \(\alpha=j/v+\gamma\), put
\[
 I_X(\gamma)=\int_{aX}^{bX}\int_{cX}^{dX}
                 e(\gamma st)\,\frac{ds\,dt}{\log s\,\log t},\qquad
 J_Q(\beta)=\int_Q^{2Q}e(\beta t)\frac{dt}{\log t}.
\]
Siegel–Walfisz and partial summation give, for every fixed \(T>0\),
\[
 \begin{split}
 S(j/v+\gamma)&=\frac{\mu(v)}{\varphi(v)} I_X(\gamma)+O_T(YL^{-T}),\\
 P(-k(j/v+\gamma))&=\frac{c_v(kj)}{\varphi(v)}J_Q(-k\gamma)+O_T(QL^{-T}),  \tag{4}
 \end{split}
\]
where \(c_v(m)=\sum_{s\bmod v,\ (s,v)=1}e(ms/v)\). The constants in (4) can also depend on \(H,B\). For the first equation, fix a prime in the first box and split the second box into residue classes modulo \(v\). The first prime is a unit, and multiplication by it permutes the units, so that their exponential sum is \(c_v(j)=\mu(v)\). Replace the remaining first-box prime sum by its integral without a residue condition. The cost of partial summation is polynomial in \(U\): variation in each individual variable has bound \(O(1+Y|\gamma|)=O(1+U)\). For the second equation the bound is \(O(1+kQ|\gamma|)=O(1+U)\) since \(kQ\ll Y\). The number of reduced residue classes is also polynomial in \(U\). Thus all such factors are absorbed by asking for sufficiently large fixed powers in Siegel–Walfisz, which applies because \(v\le U\), \(X\asymp\) primes in the boxes, and \(\log Q\asymp L\). The integrals with \(1/\log\) are used as written, not replaced by rough constant log weights.

The error integrated over the major arcs is \(O_T(YQ U^3 L^{-T})\), by (4) and the trivial bounds \(O(Y)\), \(O(Q)\) for the corresponding sums or integrals. Summing the principal coefficient over unit \(j\bmod v\) uses \(c_v(kj)=c_v(k)\) and gives
\[
 a_v(k)=\frac{\mu(v)^2 c_v(k)}{\varphi(v)^2}.
\]
For squarefree \(v\), this is multiplicative in \(v\). At a prime \(p\), its value is \(1/(p-1)\) if \(p\mid k\), and \(-1/(p-1)^2\) otherwise. Its absolute tail obeys
\[
 \sum_{v>U}|a_v(k)|\ll (1+k)U^{-1/2},\qquad
 \sum_v|a_v(k)|\ll 1+k.                                                 \tag{5}
\]
Indeed \(\sum_v v^{1/2}|a_v(k)|\) factors as an absolutely convergent product away from primes dividing \(k\), while each exceptional factor \(1+\sqrt p/(p-1)\) is at most \(p\) for \(p\ge3\), with a fixed factor at \(2\).

A direct integration by parts in the second factor variable gives
\[
 |I_X(\gamma)|\ll (Y/L^2)(1+Y|\gamma|)^{-1}.
\]
As \(|J_Q|\ll Q/L\), the integral of \(|I_X|^2 |J_Q(-k\gamma)|\) over \(|\gamma|>U/Y\) is \(O(YQ/(L^5U))\). Extending the integral to the line and the series to all \(v\) using (5) therefore gives, uniformly for \(1\le k\le K\),
\[
 D_k=\mathfrak S(k)\int_{\mathbb R}|I_X(\gamma)|^2 J_Q(-k\gamma)\,d\gamma
         +O_{T'}(YQ L^{-T'})                                          \tag{6}
\]
for every fixed \(T'>0\). The order of choices is first \(H\) large enough for the minor-arc and series-tail errors, then \(T\) large enough for the error in (4) after the factor \(U^3\). Here
\[
 \mathfrak S(k)=\prod_{p\mid k}\left(1+\frac1{p-1}\right)
                \prod_{p\nmid k}\left(1-\frac1{(p-1)^2}\right).          \tag{7}
\]
This is the classical prime-pair singular series as a function of the integer \(k\), including zero for odd \(k\). Its appearance here follows only from the local distribution of a product of two independently uniform units; it does not use a prime-pair asymptotic.

### Averaging the quotient

Define \(w_X(x)=L/\log(Xx)\) on the fixed positive boxes. Let \(f_X\) be the density of the image of \(w_X(x)w_X(y)\,dx\,dy\) on \([a,b]\times[c,d]\) under \((x,y)\mapsto xy\). Explicitly,
\[
 f_X(s)=\int_{[a,b]\cap[s/d,s/c]}w_X(x)w_X(s/x)\,\frac{dx}{x},
\]
interpreted as zero when the interval is empty. It is supported on \([ac,bd]\) and is uniformly Lipschitz: the variable limits are piecewise linear, and the weights and their first derivatives are uniformly bounded on the fixed boxes. Let \(m_X=\int f_X\) and \(F_X(s)=\int f_X(z)f_X(z+s)\,dz\). Then \(F_X\) is even, uniformly Lipschitz, compactly supported, and \(\int_0^\infty F_X(s)\,ds=m_X^2/2\). Fourier inversion of this convolution, using \(I_X(\gamma)=(Y/L^2)\widehat f_X(Y\gamma)\) with the positive-sign convention, gives
\[
 \int_{\mathbb R}|I_X(\gamma)|^2 J_Q(-k\gamma)\,d\gamma
   =\frac Y{L^4}\int_Q^{2Q}F_X(kt/Y)\frac{dt}{\log t}.                 \tag{8}
\]

For completeness (7) has the elementary summatory estimate
\[
 \sum_{1\le k\le z}\mathfrak S(k)=z+O_\eta((1+z)^\eta),\qquad z\ge0.    \tag{9}
\]
Put \(C_2=\prod_{p>2}(1-1/(p-1)^2)\) and let \(g(d)=\prod_{p\mid d}(p-2)^{-1}\) on odd squarefree \(d\), zero otherwise. For even \(k\), (7) equals \(2C_2\sum_{d\mid k}g(d)\). Hence the summatory function is \(2C_2\sum_{d\le z/2}g(d)\lfloor z/(2d)\rfloor\). One has \(g(d)\ll_\eta d^{-1+\eta}\), by comparing \(p/(p-2)\) to \(p^\eta\) outside a fixed finite set. Thus removing the floors and extending the main sum both cost \(O_\eta((1+z)^\eta)\) for \(0<\eta<1\). The leading coefficient is one because
\[
 C_2\sum_d g(d)/d
 =\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)\left(1+\frac1{p(p-2)}\right)=1.
\]
By Abel summation and uniform bounded variation of \(F_X\), for \(t\in[Q,2Q]\) we get
\[
 \sum_{k\le K}\mathfrak S(k)F_X(kt/Y)
  =\frac{Y}{t}\frac{m_X^2}{2}+O_\eta((1+Y/Q)^\eta).
\]
The support of \(F_X\) makes the cutoff \(K\) harmless. Summing (6), applying (8), and using \(KQ\ll Y\), consequently gives
\[
 2\sum_{k\le K}D_k
 =\frac{Y^2m_X^2}{L^4}\int_Q^{2Q}\frac{dt}{t\log t}
 +O\left(\frac{YQ}{L^5}(1+Y/Q)^\eta+\frac{Y^2}{L^A}\right).
\]
Finally the ordinary PNT with arbitrary fixed log-power savings gives
\[
 M=Y m_X/L^2+O_A(YL^{-A}),\qquad
 \sum_{\ell\in\mathcal P_Q}\frac1{\ell-1}
 =\int_Q^{2Q}\frac{dt}{t\log t}+O_A(L^{-A}).
\]
In the second relation, the replacement of \(1/\ell\) by \(1/(\ell-1)\) costs \(O(1/Q)\), and the rest is partial summation. This proves (1). The exact relation \(V_\ell=M+C_\ell-M^2/(\ell-1)\), together with \(M|\mathcal P_Q|\asymp YQ/L^3\), gives the relative error against the diagonal term as
\[
 O\bigl(L^{-2}(1+Y/Q)^\eta+(Y/Q)L^{3-A}\bigr).
\]
Use \(\eta=1/(B+1)\) and \(A>B+4\) to obtain (2). When \(Q=o(Y)\), the relative error in (1) is \(O((Q/Y)(1+Y/Q)^\eta+L^{5-A})=o(1)\) with \(A>5\).

## Precedents and scope

- P. Erdős, A. M. Odlyzko and A. Sárközy, [On the residues of products of prime numbers](https://www.renyi.hu/~p_erdos/1987-22.pdf), introduced the closely related all-residue question. K. Matomäki and J. Teräväinen, [Products of primes in arithmetic progressions](https://arxiv.org/abs/2301.07679), study fixed-modulus coverage with prime factors up to the modulus, rather than an averaged variance with fixed prime-factor boxes on the square-root scale up to logarithmic factors.
- J. B. Friedlander, P. Kurlberg and I. E. Shparlinski, [Products in residue classes](https://arxiv.org/abs/0708.1562), Theorem 1 and §2, give a large-sieve upper bound for the variance of products of two primes \(\le x\), averaged also over prime moduli. In their notation the almost-all coverage consequence uses \(x M^{-1/2}(\log M)^{-3/2}\to\infty\), with \(M\) their modulus scale. Here the boxes are disjoint, the variance is asymptotic, and the count-scale occupancy corollary extends to \(Q=o(X^2/(\log X)^2)\) in the stated logarithmic band. This is an averaged result, not a result for each modulus.
- J. Brüdern and T. D. Wooley, [Sparse variance for primes in arithmetic progression](https://www.math.purdue.edu/~twooley/publ/2011sparse.pdf), §3, is a direct methodological precedent for turning congruent pairs into \(p_2-p_1=h f(k)\) and applying the circle method. Their sampled sequence is the primes, and their sparse moduli are polynomial values.
- O. Klurman, A. P. Mangerel and J. Teräväinen, [Multiplicative functions in short arithmetic progressions](https://arxiv.org/abs/1909.12280), treat different variance questions with prime-modulus exceptional sets and include products-of-three-primes applications. A. J. Harper, [Simple Barban–Davenport–Halberstam type asymptotics for general sequences](https://arxiv.org/abs/2412.19644), gives general integer-modulus variance estimates, including smooth numbers.
- The classical analytic inputs are R. C. Vaughan, [The Hardy–Littlewood method](https://www.cambridge.org/core/books/hardylittlewood-method/5B45E102D5AFAD6FADDD66E4B510E7FA), 2nd ed., Theorem 3.1, and the [Siegel–Walfisz theorem](https://doi.org/10.1007/BF01218882).

No hypothesis about a fixed-shift prime pair or an individual residue class is used.
