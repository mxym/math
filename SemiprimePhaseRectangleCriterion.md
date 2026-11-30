# Four-cycles and the Gaussian limit for semiprime phase sums

The obstruction in this model is the number of complete two-by-two rectangles of selected prime products, not the maximum number of products sharing one prime. The result concerns random phases and, separately, a long time average of a Dirichlet polynomial. It does not concern Gaussian fluctuations of the **number** of semiprimes in a natural short interval.

## 1. Exact criterion

Let \(P_i,Q_i\) be finite disjoint sets of primes and \(G_i\subset P_i\times Q_i\) a simple bipartite graph. Write \(e=e_i=|G_i|>0\), and let \(C_4=C_{4,i}\) count its **unordered** rectangles, that is, choices of two distinct vertices from each side with all four edges present. By unique factorization each edge represents a different integer \(pq\). Put
\[
 Z_i=e^{-1/2}\sum_{(p,q)\in G_i}U_pV_q,
\]
where all phases \(U_p,V_q\) are independent and uniform on the unit circle. The Gaussian in this note is \(G=(N_1+iN_2)/\sqrt2\), with independent standard real normals.

**Theorem.** If \(e_i\to\infty\), then \(Z_i\Rightarrow G\) if and only if \(C_{4,i}/e_i^2\to0\). More precisely, for each fixed \(\xi\in\mathbb C\),
\[
 \left|\mathbb E e^{i\operatorname{Re}(\overline\xi Z_i)}
       -e^{-|\xi|^2/4}\right|
 \ll_\xi (C_{4,i}/e_i^2)^{1/2}+e_i^{-1/6}.
\]
In particular this allows arbitrarily high-degree vertices. A sequence of stars with edge counts tending to infinity is a special case, not an exceptional component.

**Moments and necessity.** Distinct monomials are orthogonal, so \(\mathbb E|Z|^2=1\). In \(\mathbb E|Z|^{2k}\) a term survives exactly if the multisets of left endpoints agree and the multisets of right endpoints agree. Each \(k\)-tuple on one side of the expansion admits at most \((k!)^2\) matching tuples on the other side, hence
\[
 \mathbb E|Z|^{2k}\le (k!)^2\qquad(k\ge1).
\]
At \(k=2\) there are \(2e^2-e\) matches from the same edge multiset. Every other match uses opposite diagonals of a rectangle, with two choices of first diagonal and two orderings of each diagonal. Thus
\[
 \mathbb E|Z|^4=2-\frac1e+\frac{8C_4}{e^2}.
\]
The uniform sixth-moment bound makes the fourth powers uniformly integrable. Therefore weak convergence to \(G\), whose fourth moment is 2, implies \(C_4=o(e^2)\).

**Sufficiency.** Write \(\langle \xi,z\rangle=\operatorname{Re}(\overline\xi z)\). Choose \(0<\eta\le1\) and call a vertex high if its degree exceeds \(\eta e\). Each side has at most \(1/\eta\) high vertices. Remove the high-to-high edges. Their normalized phase sum has \(L^2\) norm at most \(1/(\eta\sqrt e)\) by orthogonality, changing the characteristic function by at most \(|\xi|/(\eta\sqrt e)\).

Write the remaining sum as \(W_C+W_R\), where \(W_C\) consists of all edges with a low column, and \(W_R\) consists of the edges with a high column and a low row. Let \(m_C,m_R\) be their edge counts divided by \(e\). Condition first on all row phases and the high-column phases. Then \(W_R\) is measurable and
\[
 W_C=\sum_{q\ {\rm low}} B_q V_q,\qquad B_q=e^{-1/2}\sum_{p\sim q}U_p.
\]
For a uniform phase \(V\), Taylor expansion in the real variable \(\langle \xi,bV\rangle\), using zero odd moments, gives
\[
 \big|\mathbb E e^{i\langle\xi,bV\rangle}-e^{-|\xi|^2|b|^2/4}\big|
 \ll |\xi|^4|b|^4.
\]
This bound holds also for \(|\xi b|\ge1\) by enlarging the absolute constant. Telescoping the product of characteristic functions is valid since each factor has absolute value at most one. The normalized coefficients satisfy
\[
 \mathbb E\sum_{q\ {\rm low}} |B_q|^4
 \le 2e^{-2}\sum_{q\ {\rm low}}d(q)^2\le2\eta.
\]
Here the fourth moment of a sum of \(d\) independent phases is \(2d^2-d\). Set \(V_C=\sum |B_q|^2\); then \(\mathbb E V_C=m_C\). If \(k(p,p')\) is the number of common low columns of two different rows, orthogonality of \(U_p\overline U_{p'}\) on ordered pairs gives
\[
 \operatorname{Var} V_C=e^{-2}\sum_{p\ne p'}k(p,p')^2
 \le 4C_4/e^2+\eta.
\]
Indeed \(k^2=2\binom{k}{2}+k\): the binomial contribution to the ordered sum is four times the count of rectangles with two low columns, and the linear contribution is \(\sum_{q\ {\rm low}}d(q)(d(q)-1)\). The function \(v\mapsto e^{-|\xi|^2v/4}\) on \(v\ge0\) is Lipschitz. Consequently the conditional characteristic function of \(W_C\) differs from \(e^{-|\xi|^2m_C/4}\) by at most \(O_\xi(\eta+\sqrt{4C_4/e^2+\eta})\) **in mean absolute value**. This estimate remains valid after multiplication by the measurable \(e^{i\langle\xi,W_R\rangle}\).

For \(W_R\) condition instead on the high-column phases, so the sum is over the independent low-row phases. Each row has degree at most \(\eta e\), even before restriction to this subgraph. The same calculation with sides interchanged bounds the difference of its characteristic function from \(e^{-|\xi|^2m_R/4}\) by \(O_\xi(\eta+\sqrt{4C_4/e^2+\eta})\); its rectangles are among the original rectangles. Thus the two terms need not be independent, but their characteristic functions factor with this error. Finally \(1-m_C-m_R\le \eta^{-2}/e\). Taking \(\eta=e^{-1/3}\) proves the bound and the sufficiency.

## 2. Deterministic phase sums on long time intervals

Let \(X_i\to\infty\) and assume all primes in \(P_i\cup Q_i\) are at most \(B X_i\) for a fixed \(B\). Replace \(U_pV_q\) by \((pq)^{it}\) and write the resulting sum as \(D_i(t)\). If \(t\) is uniform on an interval \([t_i,t_i+T_i]\) and
\[
 \text{for every fixed }A>0,\qquad T_i/X_i^A\longrightarrow\infty,
\]
then the same necessary and sufficient criterion holds for \(D_i(t)\). There is no restriction on the shift \(t_i\).

For fixed nonnegative integers \(r,s\), expand \(D_i^r,D_i^s\) into Dirichlet polynomials. If \(k=\max(r,s)\), their maximum integer index is at most \(\max(1,B^2X_i^2)^k\); the frequencies are the logarithms of these integer indices, and their minimum consecutive spacing is \(\gg_B X_i^{-2k}\) with \(k\) fixed. The Montgomery–Vaughan mean-value estimate, polarized and applied with shifted coefficients, gives
\[
 \frac1{T_i}\int_{t_i}^{t_i+T_i}D_i(t)^r\overline{D_i(t)^s}\,dt
 =\mathbb E Z_i^r\overline{Z_i^s}+O_{r,s,B}(X_i^{2k}/T_i).
\]
The diagonal coefficient pairing is exactly the random-phase mixed moment, since integer equality is equivalent to equality of the prime exponents. The squared \(\ell^2\) norms of the two coefficient vectors are at most \((r!)^2,(s!)^2\), respectively, by the moment bound in Section 1. This proves the quantitative error from the mean-value estimate. For sufficiency, the Haar mixed moments converge by uniform integrability at each fixed order; the transferred moments of each real projection converge to the moment-determinate real Gaussian, and Cramér–Wold gives the complex law. Necessity uses the transferred sixth moment to give uniform integrability and the transferred fourth-moment identity. This argument does not give the full law at a fixed power of \(X_i\).

## 3. Sharp fourth moment for a thinning product strip

Take fixed \(0<a<b<c<d\), with primes in \((aX,bX]\) and \((cX,dX]\) on the two sides. For a fixed \(u>0\), put
\[
 J=[a,b]\cap[u/d,u/c],\qquad L=\int_J \frac{dx}{x},
\]
and assume \(L>0\). Select the edges \(u<pq/X^2\le u+h\) with \(h=h(X)\to0\). For any fixed \(0<\varepsilon<13/30\), in the range \(h\ge X^{-13/30+\varepsilon}\) one has, putting \(K=X/\log X\),
\[
 e\sim K^2 hL,\qquad
 4C_4\sim K^4\frac{2h^3}{3u}L,\qquad
 \mathbb E|Z|^4=2+\left(\frac4{3uL}+o(1)\right)h .
\]
In particular the Gaussian criterion holds. Under the long-time condition in Section 2, the same sharp fourth-moment formula holds for \(D(t)\): its fourth-moment error is \(O(X^4/T)=o(h)\).

**Prime-counting input.** Guth–Maynard, Corollary 1.3, applies at every fixed exponent greater than \(17/30\). In the stated range it implies the following uniform estimate on each fixed compact positive interval for scaled endpoints: every subinterval \(I\) of length \(|I|\le C h\) contains
\[
 \#\{p:p/X\in I\}=K|I|+o(Kh)
\]
uniformly. To obtain it, take the cutoff \(X^{17/30+\varepsilon/2}\) in unscaled length and enclose a shorter interval inside one slightly longer than the cutoff. The cutoff is \(o(hX)\). For intervals longer than \(X^{0.9}\), subdivide into comparable lengths between \(X^{0.9}/2\) and \(X^{0.9}\) so that the upper length condition in the corollary is satisfied; uniform relative errors add. The replacement of \(\log(p)\) by \(\log X\) costs relative \(O(1/\log X)\). Fixed choices of open or closed endpoints cost only \(O(1)=o(Kh)\). For macroscopic weighted sums we use the ordinary prime number theorem.

**Strip and rectangles.** There is a fixed large constant, depending only on the box and \(u\), so that the following holds. Except for \(x=p/X\) within \(O(h)\) of one of the endpoints of \(J\), every row that supports an edge lies in \(J\), and for such a row away from the endpoints its eligible column interval has length \(h/x\) with no clipping. Summing its prime count \(Kh/x+o(Kh)\) gives \(K^2hL+o(K^2h)\). Exceptional rows number \(O(Kh)\) and each has degree \(O(Kh)\), making their total negligible.

Fix an interior row \(x\) further than the chosen constant times \(h\) from the endpoints. A second row \(x'=p'/X\) has common neighbors only when \(|x'-x|=O(h)\); parameterize it by \(x'=x(1+hv/u)\). In the fixed interval \(-2\le v\le2\), the **length** of the common eligible column interval is
\[
 \frac h x(1-|v|)_++O(h^2)
\]
uniformly, with length zero if there is no overlap. For \(x'\ge x\) this follows from the endpoints \(u/x\) and \((u+h)/x'\), clipped to a nonnegative length; for \(x'\le x\) interchange the two rows. Away from the boundary neither row is clipped by the column box. The corresponding prime codegree \(k(p,p')\) is \(Kh(1-|v|)_+/x+o(Kh)\), uniformly. The same short-interval count gives, on every fixed subinterval of \(v\), \(Kh(x/u)\) times its length plus \(o(Kh)\) second-row primes. Approximating the continuous weight \((1-|v|)_+^2\) by fixed finite step functions (then letting the mesh tend to zero) therefore yields, uniformly for interior \(x\),
\[
 \sum_{p'} k(p,p')^2=\frac{2K^3 h^3}{3ux}+o(K^3h^3).
\]
This uses \(\int_{-1}^1(1-|v|)^2\,dv=2/3\). The boundary contribution is \(O(K^4h^4)\): there are \(O(Kh)\) exceptional rows, each has \(O(Kh)\) possible second rows and each codegree is \(O(Kh)\). Summing the displayed formula over \(p\) yields \(K^4(2h^3/(3u))L+o(K^4h^3)\).

Finally this sum counts ordered pairs of rows and ordered pairs of columns with repetitions. Coincident rows contribute \(\sum_p d(p)^2=O(K^3h^2)\); coincident columns contribute at most the same order by the analogous degree bound. Both are \(o(K^4h^3)\) because \(Kh\to\infty\). Each remaining rectangle is counted four times. This proves the formula for \(C_4\). Also \(1/e=o(h)\) because \(K^2h^2\to\infty\); applying the exact fourth-moment identity completes the proof.

## References and scope

- K. Soundararajan and M. W. Xu, [Central limit theorems for random multiplicative functions](https://arxiv.org/abs/2212.06098), Theorem 3.1 and Corollary 3.2: a general Steinhaus criterion combining multiplicative energy and control of the largest-prime-factor classes. A large star centred in the larger prime box need not meet the latter hypothesis, whereas the rectangle criterion treats it.
- B. B. Bhattacharya, S. Das, S. Mukherjee and S. Mukherjee, [Fluctuations of quadratic chaos](https://arxiv.org/abs/2203.02850): real quadratic forms on graphs; their Proposition 1.11(2) in arXiv v2, the four-cycle criterion for Rademacher variables is the closest graph analogue. Here the vertex variables are complex circle phases on two disjoint parts and the exact fourth moment and conditioning proof are for that model.
- A. J. Harper, K. Soundararajan and M. W. Xu, [Distribution of random multiplicative functions in short intervals, with proper normalization](https://arxiv.org/abs/2606.29040): sums over the full integer interval, not the prime products of a bipartite graph.
- H. L. Montgomery and R. C. Vaughan, [Hilbert's inequality](https://doi.org/10.1112/jlms/s2-8.1.73), Corollary 3, for the Dirichlet-polynomial mean-value estimate.
- L. Guth and J. Maynard, [New large value estimates for Dirichlet polynomials](https://arxiv.org/abs/2405.20552), Corollary 1.3, for the pointwise short-interval prime count in the strip.

The rectangle criterion is not a claim about arbitrary complex weights or overlapping prime boxes. Section 3 gives an asymptotic only in the stated width range, with fixed endpoints and a fixed interior product level; it makes no assertion of prime supply in thinner strips.
