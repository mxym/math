# Additive representations by boxed balanced semiprimes

This note gives an unconditional circle-method estimate when **each** prime in a sum of two or three semiprimes is assigned an interval of its own near the square-root scale. The ternary estimate is pointwise, and the binary estimate has an exceptional set. The bounds are uniform in interval endpoints, which permits boxes narrower by any fixed power of a logarithm.

## Statement

Fix \(0<c<C\), let \(H\) be a large positive real number and put \(X=H^2\). For \(i=1,\ldots,k\), where \(k=2\) or \(3\), choose half-open intervals \(I_i,J_i\subset[c,C]\), disjoint from one another within each pair. The endpoints may depend on \(H\). Define
\[
 R_k(n)=
 \sum_{\substack{p_i/H\in I_i,\ q_i/H\in J_i,\ p_i,q_i\ {\rm prime}\\
                   \sum_{i=1}^k p_iq_i=n}}
       \ \prod_{i=1}^k(\log p_i)(\log q_i)
\]
and write \(c_d(n)=\sum_{a\bmod d,\,(a,d)=1}e(an/d)\) for the Ramanujan sum, with \(e(t)=e^{2\pi i t}\). The real densities and singular series are
\[
 g_i(z)=\int_{I_i}1_{J_i}(z/u)\frac{du}{u},\qquad
 \mathcal J_k=g_1*\cdots*g_k,\qquad
 \mathfrak S_k(n)=\prod_{\ell\ {\rm prime}}\left(1+\frac{(-1)^k c_\ell(n)}{(\ell-1)^k}\right).
\]

**Theorem.** For every fixed \(A>0\), for \(k=3\) one has, uniformly for all integers \(1\le n\le 3C^2X\),
\[
 R_k(n)=X^{k-1}\mathfrak S_k(n)\mathcal J_k(n/X)
            +O_{A,c,C}(X^{k-1}(\log X)^{-A}).
 \tag{1}
\]
For \(k=2\) the same formula holds for all but \(O_{A,c,C}(X(\log X)^{-A})\) integers in the same range. In the binary case the exceptional set may depend on the box configuration; its size bound is uniform over configurations.

The factor at \(2\) is \(2\) if \(n\equiv k\pmod 2\) and zero otherwise. In the matching parity \(\mathfrak S_k(n)\) has a positive lower bound independent of \(n\) for both \(k=2,3\). If \(I_i\) and \(J_i\) have respective endpoints \(a_i<b_i\) and \(u_i<v_i\), then \(\mathcal J_k\) is positive on \((\sum_i a_i u_i,\sum_i b_i v_i)\); for fixed boxes it is bounded away from zero on every compact subinterval of that open interval.

**Consequence.** For every fixed \(B>0\), all sufficiently large odd \(n\) have
\[
 n=p_1q_1+p_2q_2+p_3q_3
\]
with six distinct primes, all within relative distance \((\log n)^{-B}\) of \(\sqrt{n/3}\). In fact there are \(\gg_B n^2/(\log n)^{6+5B}\) tuples in suitable labelled, pairwise disjoint boxes there. No unconditional pointwise assertion for two summands is made.

## 1. A uniform minor-arc estimate

Write \(L=\log X\) and \(S_i(\alpha)=\sum_{p/H\in I_i,q/H\in J_i}(\log p)(\log q)e(\alpha pq)\). Orthogonality yields
\[
 R_k(n)=\int_{\mathbb R/\mathbb Z}\!\prod_{i=1}^k S_i(\alpha)e(-n\alpha)\,d\alpha.
 \tag{2}
\]
For \(|\alpha-a/d|\le d^{-2}\), \((a,d)=1\), the following estimate holds, with the difference interpreted on the circle:
\[
 |S_i(\alpha)|^2
 \ll_{c,C} H^4L^4\left(d^{-1}+H^{-1}+H^{-1}\log(2d)+H^{-2}d\log(2d)\right).
 \tag{3}
\]
In detail, use coefficients of size at most \(O_{c,C}(L)\) by filling each interval with all integers and inserting the prime indicators in the coefficients. Cauchy–Schwarz in the first variable replaces its coefficients by their squared norm \(O(HL^2)\). In the second inner square, the diagonal contributes \(O(H^2L^2)\) before that norm, and each nonzero difference \(h\) occurs \(O(H)\) times with coefficient products \(O(L^2)\). The unweighted first-variable sum on this difference is \(O_{c,C}(\min(H,\|\alpha h\|^{-1}))\), by the finite geometric series, setting the minimum equal to \(H\) when \(\|\alpha h\|=0\). Thus the Cauchy bound is
\[
 \ll_{c,C} H^2L^4\left(H+\sum_{1\le h\le C_1H}\min(H,\|\alpha h\|^{-1})\right)
\]
for a constant \(C_1\) depending only on the container. When \(d\ge2\), partition the \(h\) range into blocks of length at most \(\lfloor d/2\rfloor\). Distinct phases within a block are separated on the circle by at least \(1/(2d)\): their rational phases differ by at least \(1/d\), and the phase error on their difference is at most \(1/(2d)\). In each block the sum is \(O(H+d\log(2d))\), by ordering distances from zero (only a bounded number at distance below \(1/(2d)\), and \(O(1)\) more per distance bin of width \(1/(2d)\)). There are \(O_{c,C}(H/d+1)\) blocks. Expanding the resulting estimate proves (3). The case \(d=1\) of (3) follows from the trivial estimate.

We may assume \(A\ge1\). Put \(P=L^{10A+100}\) and take the major arcs to be circle intervals \(|\alpha-a/d|\le 2P/X\) about the reduced fractions with \(1\le d\le P\). They are disjoint for large \(X\), since distinct such fractions are separated by at least \(1/P^2\). Dirichlet approximation with \(Q=\lfloor X/P\rfloor\) supplies \(d\le Q\) and \(|\alpha-a/d|\le 1/(dQ)\le d^{-2}\). For any minor-arc point this \(d\) must be \(>P\), because if \(d\le P\) the error is at most \(2P/X\). Hence (3), using \(P<d\le X/P\), implies
\[
 \sup_{\alpha\ {\rm on\ minor\ arcs}} |S_i(\alpha)|
    \ll_{A,c,C} X L^{-5A-45}.
 \tag{4}
\]
Both endpoints of the range for \(d\) are needed: \(d^{-1}<P^{-1}\) and \(d\log(2d)/H^2\ll L/P\).

The disjointness of \(I_i,J_i\) ensures that each integer \(p_iq_i\) occurs at most once in \(S_i\), by uniqueness of the unordered prime pair and then of its orientation. Thus
\[
 \int_0^1 |S_i(\alpha)|^2\,d\alpha \ll_{c,C} X L^4.
 \tag{5}
\]
For \(k=3\), the integral over the minor arcs in (2) is \(O_{A,c,C}(X^2 L^{-A})\) for every \(n\): bound one \(S_i\) by (4) and use Cauchy–Schwarz and (5) on the other two. For \(k=2\), let \(r_{\mathfrak m}(n)\) denote the minor-arc Fourier coefficient of \(S_1S_2\) in (2). Bessel's inequality and (4)–(5) give
\[
 \sum_{n\in\mathbb Z}|r_{\mathfrak m}(n)|^2
 \le \int_{\mathfrak m}|S_1 S_2|^2
 \ll_{A,c,C} X^3 L^{-10A-86}.
\]
Thus \(|r_{\mathfrak m}(n)|\le XL^{-A}\) outside \(O_{A,c,C}(XL^{-A})\) exceptional integers. This is an estimate across \(n\), not a pointwise binary bound.

## 2. Major arcs and the geometry of the boxes

For \(\alpha=a/d+\beta\) on a major arc, no prime in a box divides \(d\) once \(X\) is large, since all those primes are at least \(cH>P\). By the Siegel–Walfisz theorem, for each fixed \(D>0\) and any unit residue \(r\bmod d\),
\[
 \sum_{\substack{p\le y\\p\equiv r\pmod d}}\log p
       =\frac{y}{\varphi(d)}+O_{A,D,c,C}(H L^{-D})
 \qquad(cH\le y\le CH,\ d\le P).
\]
If starting with the von Mangoldt version, prime powers with exponent at least \(2\) cost \(O(H^{1/2}(\log H)^2)\), absorbable here. This form applies at all real endpoints in the container, and subtraction (with at most \(O(\log H)\) for endpoint changes) gives the same uniform error for subintervals. It requires no lower bound on the length of a box.

For clarity about the oscillatory phase, within each pair of residue classes apply partial summation in the first variable for every fixed value of the second variable. The error at fixed \(v\in[cH,CH]\) is \(O(HL^{-D}(1+|\beta|X))\) because \(u\mapsto e(\beta uv)\) has total variation \(O(|\beta|X)\) across the first interval. Summing this error over the second variable costs at most \(O(HL)\). In the continuous main term integrate over \(u\) after the same partial summation in \(v\), which has the same variation bound at each fixed \(u\). The additional cost of summing over the at most \(P^2\) pairs of residues and of \(1+|\beta|X\le 1+2P\) is a fixed power of \(L\), absorbed by increasing \(D\). Consequently for every \(G>0\),
\[
 S_i(a/d+\beta)=\frac{\mu(d)}{\varphi(d)}X V_i(\beta X)
                         +O_{A,G,c,C}(XL^{-G}),\qquad
 V_i(t)=\int_{I_i}\int_{J_i}e(tuv)\,dv\,du .
 \tag{6}
\]
Here the complete phase sum over unit residue pairs equals \(\varphi(d)c_d(a)=\varphi(d)\mu(d)\): for each fixed unit first coordinate, multiplication permutes the second-coordinate units. Dividing by \(\varphi(d)^2\) gives the coefficient in (6); at \(d=1\) it is \(1\).

The change of variables \(z=uv\) gives \(V_i(t)=\int g_i(z)e(tz)\,dz\). Integration in \(v\) over \(J_i\), using \(u\ge c\), gives \(|V_i(t)|\ll_{c,C}(1+|t|)^{-1}\), uniformly in endpoints. Therefore \(\prod_i V_i(t)\) is integrable, and Fourier inversion gives \(\mathcal J_k\). The interval description of \(g_i\) is also direct: in its interior support it integrates \(1/u\) over
\[
 (a_i,b_i)\ \cap\ (z/v_i,z/u_i).
\]
This overlap has positive length for \(a_i u_i<z<b_i v_i\); changes at individual endpoints have no effect on this real density. Hence the convolution is continuous and positive on the sum of the open intervals.

Use (6) in (2); the total major-arc length is \(O(P^3/X)\). Choosing \(G\) sufficiently large gives an error \(O_{A,c,C}(X^{k-1}L^{-A})\) on multiplying the sums and integrating. By the change of variable \(t=\beta X\), the main term is
\[
 X^{k-1}
 \sum_{d\le P}\frac{\mu(d)^k c_d(n)}{\varphi(d)^k}
 \int_{|t|\le 2P}\prod_i V_i(t)e(-tn/X)\,dt .
 \tag{7}
\]
The error of extending the integral to \(\mathbb R\) is \(O(P^{1-k})\). The factor in front of the integral (apart from \(X^{k-1}\)) is bounded by \(\sum_{d\le P}\varphi(d)^{-1}\ll P^{1/2}\), since \(|c_d(n)|\le \varphi(d)\) and \(\varphi(d)\gg_\epsilon d^{1-\epsilon}\). Thus this extension contributes a negligible \(O_{A,c,C}(X^{k-1}L^{-A})\) error.

## 3. Singular series and the binary tail

For each positive \(n\), the series
\[
 \sum_{d\ge 1}\frac{\mu(d)^k c_d(n)}{\varphi(d)^k}
\]
converges absolutely, by \(|c_d(n)|\le\sum_{h\mid(d,n)}h\le\sum_{h\mid n}h\) and the same elementary totient bound. Its terms are multiplicative in \(d\); only squarefree \(d\) occur, giving exactly \(\mathfrak S_k(n)\). Equivalently its local factor at a prime \(\ell\) is the normalized density of tuples of \(\ell\)-adic units whose products sum to \(n\). At a fixed \(\ell^j\), each product of two independently uniform units is uniform on the units. The probability that the sum of \(k\) such units is \(n\bmod\ell^j\), times \(\ell^j\), is
\[
 \sum_{a\bmod \ell^j} e(-an/\ell^j)
          \left(\frac{c_{\ell^j}(a)}{\varphi(\ell^j)}\right)^k
 = 1+\frac{(-1)^k c_\ell(n)}{(\ell-1)^k}.
\]
The equality follows from \(c_{\ell^j}(a)=0\) unless \(\ell^{j-1}\mid a\), with the nonzero reduced \(a/\ell^{j-1}\) contributing \(-1/(\ell-1)\) after normalization. For an odd \(\ell\), \(c_\ell(n)=\ell-1\) if \(\ell\mid n\), and \(-1\) otherwise. For \(k=2\) and \(k=3\) the factor is always at least \(1-(\ell-1)^{-2}>0\). Their product is bounded below by a positive constant, and \(c_2(n)=(-1)^n\) gives the exact parity factor.

For \(k=3\), the tail \(d>P\) is \(O(P^{-1/2})\) uniformly in \(n\), by \(|c_d(n)|\le\varphi(d)\) and \(\varphi(d)\gg_\epsilon d^{1-\epsilon}\). For \(k=2\), sum the absolute tails over \(1\le n\le Z:=3C^2X\) and use
\[
 \sum_{1\le n\le Z}|c_d(n)|
 \le \sum_{h\mid d}h\lfloor Z/h\rfloor\le Z\tau(d).
\]
Thus the sum of absolute tails is \(\ll_{c,C} X\sum_{d>P}\tau(d)/\varphi(d)^2\ll X P^{-1/2}\). In the last step use the elementary bounds \(\tau(d)\ll_\epsilon d^\epsilon\) and \(\varphi(d)\gg_\epsilon d^{1-\epsilon}\) with small fixed \(\epsilon\). Markov's inequality bounds the number of tails exceeding \(L^{-A}\) by \(O_{A,c,C}(XL^{-A})\). The uniform boundedness of \(\mathcal J_k\), (7), and the minor-arc estimates now prove (1).

## 4. Six distinct primes in a logarithmically shrinking window

For an odd \(n\), take \(H=\sqrt{n/3}\) and \(\Delta=(\log n)^{-B}\). Choose \(I_i,J_i\) of half-width \(\Delta/100\) centered at \(r_i=1-i\Delta/10\) and \(1/r_i\), respectively, for \(i=1,2,3\). For small \(\Delta\) all six boxes are disjoint in \([1-\Delta,1+\Delta]\). The products of paired centers are \(1\). For \(|z-1|\le\Delta/1000\) and \(|u-r_i|\le\Delta/1000\), one has
\[
 |z/u-1/r_i|\le |z-1|/u+|u-r_i|/(ur_i)<\Delta/100
\]
when \(\Delta\) is small, hence \(g_i(z)\gg\Delta\). In the integral for \(\mathcal J_3(3)\), restrict two coordinates to \(|z_j-1|\le\Delta/4000\); the third coordinate \(3-z_1-z_2\) is then within \(\Delta/1000\) of \(1\). This gives \(\mathcal J_3(3)\gg\Delta^5\). The parity factor is correct and the series is bounded below, so (1) with \(A>5B\) implies \(R_3(n)\gg_B n^2(\log n)^{-5B}\). Each summand has weight \(O((\log n)^6)\), yielding the stated tuple lower bound. The entire argument works with the boxes depending on \(n\) because the ternary error has a uniform constant and no exceptional set.

## Scope and references

This is an application of the circle method to a split quadratic form, not a result for general quadratic forms in four or six prime variables. The more general eight- and nine-variable results of [Green](https://doi.org/10.1007/s00039-025-00727-9) and [Zhao](https://doi.org/10.1017/nmj.2016.23) treat different variable/rank hypotheses. The prime-distribution input here is just the classical Siegel–Walfisz theorem (e.g. [Thorner–Zaman, modern prime-AP refinement](https://doi.org/10.1007/s00209-023-03414-3)); the bilinear estimate and all uses of it are proved above.

A [2025 preprint by Caraccioli Abrego](https://www.preprints.org/manuscript/202510.2442/v1) claims a universal binary result for semiprimes with unrestricted factor scales (allowing prime squares and products involving \(2\)); that claim is not an input to this proof. Its stated theorem does not give the asymptotic with four independently prescribed balanced-prime boxes. Other work on proportional semiprimes, e.g. [Moree–Saad Eddin](https://arxiv.org/abs/1606.07727), studies the count of individual semiprimes rather than these additive representations. The sources compared did not give the exact boxed statement (1); no priority claim is made.
