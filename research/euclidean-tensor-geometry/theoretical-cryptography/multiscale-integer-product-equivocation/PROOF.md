# Multiscale equivocation of uniform integer products

All logarithms other than \(\log_2\) are natural. Constants depend only on the fixed integer \(k\ge2\). For arbitrary integer heights \(1\le H_1\le\cdots\le H_k\), let \(X_i\) be independent and uniform on \(\{1,\ldots,H_i\}\), let \(Z=\prod_iX_i\), and let \(R(z)\) count the ordered tuples in this same box having product \(z\). Let
\[
 \ell_i=\log\log\max(3,H_i),\quad L=2+\ell_{k-1},\quad
 a(t)=\#\{i:\ell_i\ge t\},\quad a_p=\#\{i:H_i\ge p\}.
\]
Define sums/integrals only for \(t\ge0\), use \(0\log0=0\), and omit primes with \(a_p=0\). Put
\[
 S(Z)=\sum_{p\mid Z}\log a_p,\quad D=\sum_{i<k}\ell_i,\quad
 M=\int_0^\infty a(t)\log a(t)\,dt,\quad
 V=\int_0^\infty a(t)(\log a(t))^2\,dt
\]
(with the zero summand convention also for \(V\)).

**Theorem.** Uniformly in the heights,
\[
 \mathbb E\,|\log R(Z)-S(Z)+D|\ll_k\log L,\qquad
 H(X_1,\ldots,X_k\mid Z)=M-D+O_k(\log L).
\tag{1}
\]
For every sequence of boxes with \(H_{k-1}\to\infty\),
\[
 \frac{\log R(Z)-(M-D)}{\sqrt V}\ \Longrightarrow\ \mathcal N(0,1).
\tag{2}
\]
The leading mean is the layer integral \(\int_0^\infty[a\log a-(a-1)_+]\,dt\). Contributions vanish where only one height is live. There is no restriction on how much larger \(H_k\) is than \(H_{k-1}\), and smaller heights can stay bounded.

For example, let \(H_i=\lfloor\exp((\log N)^{\alpha_i})\rfloor\), \(0<\alpha_1\le\cdots\le\alpha_k\) fixed, and \(\alpha_0=0\). On \((\alpha_{j-1},\alpha_j]\) put \(m_j=k-j+1\). The leading coefficients of the mean and the Gaussian variance scale, in units of \(\log\log N\), are
\[
 \sum_j(\alpha_j-\alpha_{j-1})(m_j\log m_j-m_j+1),
 \qquad \sum_j(\alpha_j-\alpha_{j-1})m_j(\log m_j)^2.
\]
These specialize to \(k\log k-k+1\) and \(k(\log k)^2\) for fixed positive power boxes \(H_i=\lfloor N^{h_i}\rfloor\). For \(k=2\) the leading coefficients are controlled entirely by the smaller height.

**Theorem (positive information spectrum).** For every fixed \(\Theta<\infty\), uniformly for \(0\le\theta\le\Theta\) and all heights,
\[
 \log\mathbb E R(Z)^\theta
   = A_\theta-\theta D+O_{k,\Theta}(\log L),\qquad
 A_\theta=\int_0^\infty a(t)(a(t)^\theta-1)\,dt.
\tag{P}
\]
At \(a=0\) interpret the integrand as zero. For \(\theta>0\), the left side equals \(\theta(\log\prod H_i-H_{1+\theta}(Z))\), where \(H_b\) is Rényi entropy of order \(b\). In a common fixed-power box, the logarithmic exponent on \(\log N\) is \(k(k^\theta-1)-\theta(k-1)\). More generally, suppose \(H_{k-1}\to\infty\) and the capped ratios \(\min(\ell_i,\ell_{k-1})/L\to b_i\) exist. Put \(a_\infty(u)=\#\{i:b_i\ge u\}\) and
\[
 \Lambda(\theta)=\int_0^1[a_\infty(a_\infty^\theta-1)-\theta(a_\infty-1)_+]\,du.
\]
For every \(x>\Lambda'(0)\),
\[
 \lim \frac1L\log\Pr(\log R(Z)\ge xL)
 =-\sup_{\theta\ge0}\{\theta x-\Lambda(\theta)\}.
\tag{LD}
\]
These moment statements are for fixed positive powers of \(R\), not powers growing with the box. No claim is made about the negative-power or left-tail spectrum.

## 1. Elementary prime estimates and a tilted mean bound

The prime estimates used below are Chebyshev's \(\sum_{p\le x}\log p\ll x\), Mertens' \(\sum_{p\le x}1/p=\log\log x+O(1)\) for \(x\ge2\), and \(\sum_{p\le x}\log p/(p-1)\ll\log(2x)\) (partial summation of Chebyshev). At a bounded endpoint replace \(x\) by \(\max(3,x)\) at cost \(O(1)\). All prime functions depending only on \(a_p\) are step functions with at most \(k\) breakpoints. In particular,
\[
 \sum_{p\le H_k}\frac{a_p\log a_p}{p}=M+O_k(1),\qquad
 \sum_{p\le H_k}\frac{a_p(\log a_p)^2}{p}=V+O_k(1).
\tag{3}
\]
Here and below one can cap every \(H_i\) at \(H_{k-1}\) in these weighted sums and integrals since the weights vanish for \(a_p\le1\) and \(a(t)\le1\). For the same reason \(M=O_k(L)\), \(D=O_k(L)\), and \(V\asymp_k L\) as \(H_{k-1}\to\infty\). Replacing \(\Pr(p\mid X_i)=\lfloor H_i/p\rfloor/H_i\) by \(1/p\) over \(p\le H_i\) costs at most \(\pi(H_i)/H_i\le1\) per row. A prime counted in two rows incurs total expected error at most \({k\choose2}\sum_p p^{-2}\) in replacing the sum of indicators by the union. Hence \(\mathbb E S(Z)=M+O_k(1)\).

Let \(f(n)=\prod_{p\mid n} t_p\), \(t_p=1/\max(1,a_p)\), and
\[
 w(x)=\exp\left(-\sum_{p\le x}\frac{1-t_p}{p}\right).
\]
For all \(x\ge1\),
\[
 \sum_{n\le x} f(n)\ll xw(x).
\tag{4}
\]
Indeed, on writing \(\log n=\sum_{p^b\parallel n} b\log p\), positivity and \(f(p^bm)\le f(m)\) for \(p\nmid m\) bound \(\sum_{n\le x}f(n)\log n\) by \(\sum_{m\le x} f(m)\sum_{p^b\le x/m} b\log p\ll x\sum_{m\le x}f(m)/m\). The inner Chebyshev bound follows from the \(b=1\) term and \(O(\sqrt{x/m}\,(\log(2x/m))^2)\) for the rest. The outer reciprocal sum is bounded by \(\prod_{p\le x}(1+t_p/(p-1))\ll\log(2x) w(x)\), by Mertens and the convergent square-error expansion, uniformly in the \(t_p\) in \([0,1]\). Use \(\log n\ge\tfrac12\log x\) for \(n\ge\sqrt{x}\); the at most \(\sqrt{x}\) other terms are absorbed since \(w(x)\gg1/\log(2x)\). Bounded \(x\) is harmless. Also for \(X\ge l\ge1\),
\[
 \frac{w(X/l)}{w(X)}\ll\frac{\log(2X)}{\log(2X/l)}
 \ll_\epsilon l^\epsilon ,
\tag{5}
\]
using \(0\le1-t_p\le1\) and \(\log(2X)=\log(2X/l)+\log l\).

We will use the following box version, with \(d_1,\ldots,d_m\) all independent summation variables and \(m\) fixed:
\[
 \sum_{1\le d_h\le x_h\ (1\le h\le m)} f\Big(\prod_h d_h\Big)
 \ll_{k,m} \prod_h x_h w(x_h).
\tag{6}
\]
To see this, \(t_p\ge1/k\) and \(s-1\le {s\choose2}\) for \(s\ge1\) give the termwise bound by
\[
 \prod_h f(d_h)\prod_{h<j} k^{\omega(\gcd(d_h,d_j))}.
\]
Each pair factor equals \(\sum_{r\mid\gcd(d_h,d_j)}\mu^2(r)(k-1)^{\omega(r)}\). For the chosen squarefree pair divisors \(r_{hj}\), let \(l_h\) be the lcm of the divisors on edges incident to \(h\). If \(l_h>x_h\) the term vanishes. Otherwise \(\sum_{d\le x_h,l_h\mid d} f(d)\le\sum_{b\le x_h/l_h} f(b)\) since \(f(l_h b)\le f(b)\) also for noncoprime \(b\). By (4)–(5) the cost is at most \(C_\epsilon x_h w(x_h) l_h^{-1+\epsilon}\). For a fixed prime the selected pairs are a graph with at least two incident vertices whenever it is nonempty. The sum over pair divisors thus converges by an Euler product \( \prod_p(1+O_{k,m}(p^{-2+2\epsilon}))\) for \(0<\epsilon<1/2\). This proves (6).

## 2. Tilted weighted energy: the transport tree

We prove
\[
 \mathbb E[R(Z)e^{-S(Z)}]\ll_k \exp(-D)(1+L)^{k^2}.
\tag{7}
\]
Each pair of representations of an equal product admits a positive integer matrix \((d_{ij})_{i,j\le k}\) with the first tuple as row products and the second as column products: for each prime distribute its common total exponent in a nonnegative integer matrix with the prescribed row and column sums (the greedy matching of supplies and demands suffices). Such a matrix determines its pair. Counting all matrices can only increase the weighted pair sum. The weight is \(f(\prod_{ij}d_{ij})\).

Put \(b_{ij}=\lfloor\log_2 d_{ij}\rfloor\), \(J_i=\lfloor\log_2 H_i\rfloor\), and let \(Q=\sum_i J_i-\sum_{ij}b_{ij}\). The dyadic margins of \(b\) are bounded by \(J_i\), so \(Q\) is a nonnegative integer. Applying (6) to the enlarged independent boxes \(d_{ij}\le2^{b_{ij}+1}\), dividing by \(\prod H_i\ge2^{\sum J_i}\), proves that the left side of (7) is at most
\[
 C_k\sum_b 2^{-Q}\prod_{ij} w(2^{b_{ij}+1}).
\tag{8}
\]
Complete \(b\) to a matrix \(B\ge b\) with both margins exactly \(J_i\) by choosing a nonnegative deficit matrix with row/column sums equal to the existing deficits. The sum of its entries is \(Q\). Choose one completion deterministically. Given \(B,Q\), at most \((Q+1)^{k^2}\) matrices \(b\) can map to it because each entry differs by an integer between 0 and \(Q\). Moreover Mertens and \(0\le1-t_p\le1\) imply, entrywise,
\[
 w(2^{b+1})/w(2^{B+1})\ll (B+1)/(b+1)\le Q+1.
\]
Thus (8) is bounded by a constant times the exact-margin sum
\[
 \sum_{B:\,B\mathbf1=B^\top\mathbf1=J}\ \prod_{ij} w(2^{B_{ij}+1}).
\tag{9}
\]

Set \(J_*=J_{k-1}\), and cap all entries at \(J_*\) for purposes of classifying their sizes only. All entries except possibly \((k,k)\) already satisfy this bound. Write
\[
 u_{ij}=\lfloor\log(\min(B_{ij},J_*)+1)\rfloor,\qquad
 t_i=\log(\min(J_i,J_*)+1).
\]
Use \(r(s)=\#\{i:t_i\ge s\}\), and write \(q(s)=1-1/r(s)\) for \(r(s)\ge1\), zero otherwise. For every entry, uniformly in the heights,
\[
 \log w(2^{B_{ij}+1})=-\int_0^{u_{ij}} q(s)\,ds+O_k(1).
\tag{10}
\]
Without the cap, this follows by applying Mertens on the at most \(k+1\) intervals of constant \(1-t_p\): the endpoint \(\log\log(2^{B_{ij}+1})=\log(B_{ij}+1)+\log\log2\) differs by a constant from the uncapped entry log, and \(\ell_i\) and \(\log(J_i+1)\) differ by absolute constants. Shifting one of the finitely many breakpoints by an absolute amount changes the integral by \(O_k(1)\); bounded endpoints satisfy the same assertion. Capping thresholds beyond \(t_{k-1}\) only discards regions with zero weight; clipping and flooring the entry has bounded effect, since the capped integral has no support past \(t_{k-1}\).

There are at most \(C_k(1+L)^{k^2}\) patterns \(u\), as \(\log(J_*+1)=\ell_{k-1}+O(1)\). Fix one realized pattern. On the complete bipartite graph with \(k\) row and \(k\) column vertices run Kruskal in decreasing \(u_{ij}\), giving priority in ties to \((k,k)\). In the resulting tree \(T\), at every positive level \(s\) the number of tree edges with \(u_{ij}\ge s\) is the rank \(r_G(s)\) of the graph of all edges at level \(s\) (its number of vertices minus its number of components, counting isolated vertices). This is because the accepted edges at that point form a maximal forest. If the top entry may exceed \(J_*\), its pattern weight is maximal, the priority includes it in the tree, and no non-tree entry is unclipped. More formally: if \(u_{kk}=\lfloor\log(J_*+1)\rfloor\), it is processed first and included, whether or not it actually exceeds \(J_*\); if not, it cannot exceed \(J_*\). Given all off-tree entries of \(B\), the tree entries are unique for the specified margins: the difference of two completions is supported on a tree with zero margins and vanishes by leaf removal. Every off-tree entry has at most \(C e^{u_{ij}}\) choices. If \(E(s)\) is the number of edges at level \(s\), the number of matrices of this pattern is at most
\[
 C_k\exp\Big(\sum_{(i,j)\notin T}u_{ij}\Big)
 =C_k\exp\Big(\int_0^\infty(E(s)-r_G(s))\,ds\Big).
\tag{11}
\]
Multiplying this by the weight (10) gives a contribution at most a constant times \(\exp(\int(E(s)/r(s)-r_G(s))ds)\) where \(r(s)\ge1\). The integrand is taken as zero wherever \(r(s)=0\): then no edge has weight at that level. This cancellation is the point of choosing a spanning tree simultaneously maximal at each scale.

Outside intervals of a fixed width depending only on \(k\) about the finitely many \(t_i\), the threshold graph has precisely \(r=r(s)\) active row vertices and \(r\) active column vertices, all nonisolated. Indeed, if \(t_i<s\), no entry in that row or column reaches level \(s\), by the cap and the margin. If \(t_i\ge s+\log(2k)+2\), some row entry and some column entry is at least \(J_i/k\), so each has capped value plus one at least \((\min(J_i,J_*)+1)/k\), enough after flooring its logarithm. Let \(c\) be the number of active components. Write their row and column sizes as \(x_j,y_j\), both positive, summing separately to \(r\). Then
\[
 E(s)\le\sum_{j=1}^c x_j y_j
 \le (r-c+1)^2+c-1\le r(r-c+1).
\]
For the middle inequality use \(\sum (x_j-1)(y_j-1)\le(r-c)^2\); the last follows from the nonnegative difference \((c-1)(r-c)\). The rank \(r_G=2r-c\) gives \(E/r-r_G\le-(r-1)\). The excluded intervals have total bounded length and all integrands are bounded in terms of \(k\), even with merged thresholds. Hence each pattern's weighted contribution is at most \(C_k\exp(-\int_0^\infty(r(s)-1)_+\,ds)\). That integral equals \(\sum_{i<k}t_i=D+O_k(1)\). Summing (11) proves (7).

## 3. Lower bound by a nested pool of small primes

We specify cutoffs so no comparability assumption is needed. Write \(\eta=1/L\) and suppose \(L\) is large (otherwise the upper and trivial lower estimates suffice). For \(H_i\ge L^8\) let \(x_i=\lfloor e^{-\eta}H_i\rfloor\); let \(x_i=H_i\) otherwise. The event that each \(X_i\le x_i\) has probability \(1-O_k(1/L)\), and conditional on it the coordinates are independent uniform. Put \(h_i=\min(H_i,H_{k-1})\). For \(h_i\ge L^8\), set
\(y_i=\exp(\log(\lfloor e^{-\eta}h_i\rfloor)/L^2)\) if this is at least 2; otherwise set \(y_i=1\). Also set \(y_i=1\) when \(h_i<L^8\). These cutoffs are nondecreasing, \(y_k=y_{k-1}\le H_{k-1}\), and every coordinate with a nonempty cutoff is compressed. At a prime \(p\le y_k\) retain only coordinates satisfying \(p\le y_i\) as eligible; all other prime exponents remain fixed.

The Kubilius estimate (Ford Lemma 2.1, quoting Tenenbaum) for the entire vector \((v_p(X_i))_{p\le y_i}\) compares it to independent variables \(G_{i,p}\) with
\(\Pr(G_{i,p}=b)=(1-1/p)p^{-b}\). For nonempty cutoffs we have \(u_i=\log x_i/\log y_i\ge L^2\) and \(x_i\ge L^8/2\), so the total variation distance is \(O_k(L^{-4}+ (L^2)^{-L^2})\) (use the lemma with \(\epsilon=1/2\)). This holds in both the compressed and uncompressed box, since its coordinate height in the latter is at least \(x_i\). Empty vectors cost zero.

For each eligible prime let \(A_p=\{i:p\le y_i\}\), \(m_p=|A_p|\), and let \(B_p\) be the total eligible exponent. Under the independent model, conditional on all \(B_p\), the allocations across eligible coordinates are independent across primes and uniform among the \(\binom{B_p+m_p-1}{m_p-1}\) ordered compositions: their joint mass is a fixed factor times \(p^{-B_p}\). Let \(K\) be the product of those composition counts. Uniformly for \(1\le m\le k\), \(\Pr(B_p=1)=m/p+O_k(p^{-2})\), and \(\mathbb E[B_p{\bf1}_{B_p\ge2}]=O_k(p^{-2})\) by the second factorial moment of the geometric variables. Since \(\binom{b+m-1}{m-1}\le m^b\), it follows that
\[
 \mathbb E\log K=\sum_{p\le y_k}\frac{m_p\log m_p}{p}+O_k(1)=M+O_k(\log L).
\tag{12}
\]
For the last equality cap the original prime ranges at \(H_{k-1}\). For each index, replacing \(\min(H_i,H_{k-1})\) by \(y_i\) removes prime reciprocal mass \(O(\log L)\): compression changes \(\log\log\) by \(O(1)\), division of the log by \(L^2\) subtracts \(2\log L\), and a skipped range, if any, has \(\log\log\) at most \(2\log L+O(1)\) by the skip criteria (or at most \(\log(8\log L)\) for the small-height skip). The function \(m\log m\) on \(\{0,\ldots,k\}\) has bounded increments. Now use (3).

Given all \(B_p\), partition the allocations into cells by binning, for each of the first \(k-1\) coordinates, the logarithm of its eligible-prime part with bin width \(\delta=\eta/(k-1)\). Every same-cell allocation changes those logarithms by at most \(\delta\); the change in the last coordinate is their negative sum, hence has magnitude at most \(\eta\). Coordinates without an eligible prime do not move at all. Let \(F\) be the size of the cell containing the sampled allocation. In the compressed integer box, keeping all ineligible prime exponents fixed, each same-cell allocation is a genuine tuple in the original box: every coordinate that may move is at most \(x_i\le e^{-\eta}H_i\) before the change. The overall product is fixed. Thus \(R(Z)\ge F\) on the compressed event.

In the independent model, uniformity conditional on the \(B_p\) gives
\[
 \mathbb E[\log F\mid(B_p)]=\log K-H(\text{bin indices}\mid(B_p)).
\]
For coordinate \(i<k\), its eligible log mass is at most \(W_i=\sum_{p\le y_i}B_p\log p\); the entropy of the bin index is at most \(\log(1+W_i/\delta)\), since it is in a set of \(\lfloor W_i/\delta\rfloor+1\) points. Jensen and \(\mathbb E W_i\le k\sum_{p\le y_i}\log p/(p-1)\ll_k\log(2y_i)\) show that its expected cost is at most \(\ell_i+O_k(\log L)\), including empty cutoffs. Therefore \(\mathbb E\log F\ge M-D-O_k(\log L)\).

This expectation transfers to the compressed integer model with error \(O_k(1)\). Indeed \(0\le\log F\le\log K\le(\log k)\sum_{i,p\le y_i}v_p\), or the corresponding geometric expression. Both sums have second moments \(O_k(L^2)\). For the integer model expand \(v_p(n)=\sum_{b\ge1}{\bf1}_{p^b\mid n}\) and use divisibility probability at most \(p^{-b}\) and, for different primes, at most the reciprocal of their product of powers. For the geometric model the same bounds are immediate. All cutoffs are at most \(H_{k-1}\), so the sums of the \(O(1/p)\) bounds are \(O(L)\). A coupling attaining total variation and Cauchy–Schwarz give the stated transfer. Since \(M,D=O_k(L)\) and the compression event costs probability \(O_k(1/L)\), nonnegativity of \(\log R\) on its complement yields
\[
 \mathbb E\log R(Z)\ge M-D-O_k(\log L).
\tag{13}
\]

## 4. Logarithmic residual and the limit law

Put \(T=\log R(Z)-S(Z)+D\). From (7), \(\mathbb E e^T\ll_k(1+L)^{k^2}\); thus \(\mathbb E T_+\le\log(1+\mathbb E e^T)=O_k(\log L)\) by Jensen. Equations (3), (13) give \(\mathbb E T\ge-O_k(\log L)\), so also \(\mathbb E T_-=O_k(\log L)\). This proves the first assertion of (1). Conditional on \(Z\) the original tuple is uniform in its fibre; then \(\mathbb E\log R\) is the stated entropy and (3) proves the second assertion. When \(L\) is bounded, (7) already bounds \(\mathbb E T_+\), and \(\log R\ge0\), \(\mathbb E S=O_k(L)\) bound \(\mathbb E T_-\), without any compression.

For (2), first approximate \(S\) by \(\sum_{i,p\le H_i}\log a_p\,{\bf1}_{p\mid X_i}\) in \(L^1\) at cost \(O_k(1)\) by the duplicate bound. Truncate to the same \(p\le y_i\) at expected cost \(O_k(\log L)\) by the reciprocal-range estimate in (12). In the uncompressed box the truncated vector is coupled to the independent geometric array with error probability \(O_k(L^{-4})\). In that array the sum is a sum of independent weighted Bernoulli variables of success probability \(1/p\), weights bounded by \(\log k\). Its mean is \(M+O_k(\log L)\), and variance \(V+O_k(\log L)\): compare the full prime sums (3), remove the same ranges and use the convergent \(p^{-2}\) error. Since \(V\asymp_k L\to\infty\), Lindeberg is immediate from bounded weights. Coupling, Markov's inequality and \(\log L=o(\sqrt V)\) give the limit for \((S-M)/\sqrt V\); the residual in (1) has \(L^1\) cost \(O_k(\log L)\) and gives (2).

## 5. Higher transport rank and the positive spectrum

Let \(m\ge2\) be fixed, and take \(m-2\le\theta\le m-1\); denote \(\gamma=\theta-(m-1)\in[-1,0]\). We first show
\[
 \log \mathbb E[R(Z)^{m-1}e^{\gamma S(Z)}]
       \le A_\theta-(m-1)D+O_{k,m}(\log L).
\tag{14}
\]
Replace the prime weight in (4)–(6) by \(t_p=\max(1,a_p)^\gamma\), still in \([1/k,1]\) with all the same uniform estimates. Each ordered \(m\)-tuple of representations of the same \(z\) admits a \(k\times\cdots\times k\) positive integer array \((d_{i_1,\ldots,i_m})\) whose products over each fixed coordinate in a mode are the factors in the corresponding representation. At each prime, for every mode list each index as many times as its desired exponent; the \(m\) lists have the same length, and zipping them gives a simultaneous nonnegative array of exponents. A positive integer array determines its ordered tuple of representations. Hence the normalized weighted count of the arrays upper bounds the expectation in (14).

In dyadic log coordinates \(b\), each of the \(m\) margin vectors is bounded by \(J=(J_i)\). The total deficit \(Q\) is the same in each mode. The nonnegative integer completion, the at most \((Q+1)^{k^m}\) preimages, and the entrywise factor \(O(Q+1)\) all follow exactly as in (8)–(9); simultaneous deficit transport uses the same list argument. After summing \(2^{-Q}\) times a fixed polynomial, the upper bound is a constant times the weighted sum over arrays \(B\) with all margin vectors \(J\). Cap each entry at \(J_{k-1}\) for its size pattern \(u_e\) as before; only \(e=(k,\ldots,k)\) can exceed this cap in the original array. For \(r(s)=\#\{i:t_i\ge s\}\) using the capped margin logs from Section 2, the log of each entry's weight is
\[
 -\int_0^{u_e}(1-r(s)^\gamma)\,ds+O_{k,m}(1)
\]
(on the integral's support \(r(s)\ge1\)). This uses the same piecewise Mertens comparison, since the weights are zero in the exponent wherever \(r\le1\).

The columns of the mode-incidence matrix are indexed by cells \(e\); each column has one 1 in the designated row of each mode. Process cells in decreasing \(u_e\), retaining a column if it is independent of those already kept over \(\mathbb R\), with the top cell first in ties. At each threshold the retained columns at or above it span all columns at or above that threshold, so their number equals the rank \(d_G(s)\). The potentially unclipped top cell is always retained when its pattern weight is maximal (it is the first nonzero column). The values outside this column basis uniquely determine those inside it for the fixed margins, by independence. Consequently a pattern has at most
\[
 C_{k,m}\exp\!\left(\int_0^\infty(E(s)-d_G(s))\,ds\right)
\]
possible arrays, where \(E(s)\) counts all cells above threshold. Multiplication by the prime weights leaves the integrand \(r(s)^\gamma E(s)-d_G(s)\). The number of size patterns is at most \(C_{k,m}(1+L)^{k^m}\).

Outside fixed-width neighborhoods of the finitely many \(t_i\), the selected columns have exactly \(r=r(s)\) active vertices in each mode. To prove this, no entry involving an index with \(t_i<s\) can be present, while an active slice with \(t_i\ge s+(m-1)\log k+2\) has some entry at least \(J_i/k^{m-1}\); capping it at \(J_{k-1}\) and flooring its logarithm still leaves it at the threshold. For \(m=2\) use the graph estimate of Section 2. In this case the full grid has \(r^2\) cells and full rank \(2r-1\), and that estimate gives \(r^2-E\ge r(2r-1-d_G)\).

For \(m\ge3\), consider the \(r^m\)-point full active grid. The full row space \(W\) of its incidence matrix consists of functions of the form constant plus a sum of centered functions of the individual coordinates. Those centered subspaces are mutually orthogonal under the uniform measure, and \(D_0=\dim W=m(r-1)+1\). Restriction to the selected \(E\) columns has rank \(d_G\); let \(U\subset W\) be its kernel, of dimension \(D_0-d_G\). In Euclidean coordinates on the grid, the orthogonal projector onto \(W\) has constant diagonal \(D_0/r^m\), by invariance under independent coordinate-value permutations and by trace. The projector onto \(U\) is positive-semidefinite bounded above by this projector and has zero diagonal at every selected cell (all its functions vanish at those cells). Taking traces gives
\[
 r^m-E\ge (D_0-d_G)\frac{r^m}{D_0}\ge r(D_0-d_G).
\tag{15}
\]
The last step uses \(r^{m-1}\ge1+m(r-1)\) for integer \(r\ge1,m\ge3\), by the binomial expansion with the quadratic term, or equality at \(r=1\). This is a rank inequality for arbitrary selection patterns, without any hypergraph connectivity assumption.

In either case, \(t=r^\gamma\ge1/r\) implies
\[
 r^\gamma E-d_G\le r^{m+\gamma}-[m(r-1)+1]
  =r(r^\theta-1)-(m-1)(r-1).
\]
Use zero when there is no active coordinate. Integrating, the bounded exceptional widths cost only \(O_{k,m}(1)\) and replacing \(r(s)\) by \(a(s)\) changes only \(O_k(1)\) in the integral over its nonzero range: we have clipped only the largest height, where the integrand originally vanished, and moved the other endpoints by bounded amounts. The count of patterns proves (14).

We also have
\[
 \log\mathbb E e^{\theta S}\le A_\theta+O_{k,\Theta}(1).
\tag{16}
\]
At \(\theta\ge0\) the union indicator at a prime may be bounded by the sum across rows. In each row expand \(\prod_{p\le H_i}(1+(a_p^\theta-1){\bf1}_{p\mid X_i})\), using divisibility probability at most \(1/\prod p\) for each monomial, to upper bound the expectation by the Euler product \(\prod_{p\le H_i}(1+(a_p^\theta-1)/p)\). Taking logs and summing over rows then gives (16) by \(\log(1+u)\le u\) and the step-function Mertens comparison.

For \(\theta>0\) choose \(m=\lceil\theta\rceil+1\). With \(s=\theta/(m-1)\in(0,1]\), apply Hölder to
\[
 R^\theta=(R^{m-1}e^{\gamma S})^s (e^{\theta S})^{1-s}.
\]
The exponential factors cancel since \(s\gamma+(1-s)\theta=0\). Use (14) and (16); at \(s=1\) use (14) directly. This gives the upper bound in (P); the case \(\theta=0\) is immediate. Up to \(\Theta\) only finitely many \(m\) occur.

For the lower bound, use the compression of Section 3 but only enable \(y_i\) when the capped height \(h_i\ge \exp(L^3)\), using the same formula there (empty remains empty). Relative to the older cutoff, the extra excluded ranges have \(\log\log h_i\le3\log L\); still the sum of excluded reciprocal-prime masses at each height is only \(O(\log L)\). In the compressed box the full eligible valuation array and the independent geometric model are now at total variation distance \(O_k((L^2)^{-L^2}+e^{-L^3/3})\), as \(x_i\ge e^{L^3}/2\) in any nonempty coordinate. Use \(S_*=\sum_{p\le y_k}\log a_p\,{\bf1}_{B_p>0}\) for the aggregate eligible exponents \(B_p\), and weight the compressed law by \(W_\theta=e^{\theta S_*}\). In the geometric model,
\[
 Z_\theta:=\mathbb E W_\theta
   =\prod_{p\le y_k}\bigl[1+(a_p^\theta-1)(1-(1-1/p)^{m_p})\bigr],
 \qquad \log Z_\theta=A_\theta+O_{k,\Theta}(\log L).
\tag{17}
\]
Use the second-order bound in \(1/p\) for every bounded \(a_p^\theta\) factor, then the cutoff estimate in (12). Under the normalized weight in that model the \(B_p\) remain independent, and conditional on them the allocations are still uniform. Each tilted \(\mathbb E B_p\ll_{k,\Theta}1/(p-1)\) and each \(\mathbb E[B_p{\bf1}_{B_p\ge2}]\ll_{k,\Theta}1/p^2\), since the weight at one prime is at most \(k^\Theta\) and its normalizer at least one. Thus the bin cost has the same expected upper bound \(D+O_{k,\Theta}(\log L)\). When \(B_p=1\) the difference between \(\log K\) and \(S_*\) at that prime is \(\log m_p-\log a_p\); the total tilted contribution from \(m_p\ne a_p\) is \(O_{k,\Theta}(\log L)\) by the cutoff estimate, since the event \(B_p=1\) has probability \(O_{k,\Theta}(1/p)\). Higher exponents cost \(O_{k,\Theta}(1)\) in total. Hence in the tilted geometric model
\[
 \mathbb E_\theta(\log F-S_*)\ge -D-O_{k,\Theta}(\log L).
\tag{18}
\]

Both (17)–(18) transfer to the compressed integer model. To justify unbounded weights, in both models \(W_\theta\le k^{\Theta\sum_{i,p\le y_i}{\bf1}_{v_p>0}}\), and every fixed moment of this upper bound is \(\exp(O_{k,\Theta}(L))\) by the positive Euler product expansion of (16) (with \(a_p^\theta\) replaced by a fixed constant), or by independence for the geometric model. Furthermore \(|\log F-S_*|\) is bounded by a constant times \(\sum_{i,p\le y_i}v_p\), whose fourth moment is \(O_k(L^4)\): the mixed moments from distinct primes are bounded by their products of geometric moments, using the divisibility bound for any combination of prime powers, and each positive moment of order at most four is \(O(1/p)\) at one prime. Thus the second moments of \(W_\theta\) and \(W_\theta(\log F-S_*)\) are \(\exp(O_{k,\Theta}(L))\) by Cauchy–Schwarz. The coupling error is superexponentially smaller, so their expectations differ by \(\exp(-\Omega(L^2\log L))\). Since \(Z_\theta\ge1\) and the absolute weighted expectations are at most \(\exp(O_{k,\Theta}(L))\), taking the normalized ratio preserves this negligible error.

Write \(\mathbb E_c\) for compressed expectation and \(\widetilde{\mathbb E}_\theta\) for its normalized tilt. By Jensen,
\[
 \log\mathbb E_c F^\theta
 =\log\mathbb E_c W_\theta+\log\widetilde{\mathbb E}_\theta
                  \exp(\theta(\log F-S_*))
 \ge A_\theta-\theta D-O_{k,\Theta}(\log L).
\]
Since \(R\ge F\) on the compressed event of probability \(1-O_k(1/L)\), this proves the lower bound in (P). Bounded \(L\) is immediate from \(R\ge1\) and the already uniform upper bound. The identity with Rényi entropy follows by \(\Pr(Z=z)=R(z)/\prod_i H_i\).

Finally normalize by \(L\) in (P) and use the capped ratio convergence to get the limiting log moment generating function \(\Lambda\) for every fixed \(\theta\ge0\). Since \(b_{k-1}=b_k=1\), \(\Lambda''(\theta)>0\) and \(\Lambda'(\theta)\to\infty\) as \(\theta\to\infty\). For each \(x>\Lambda'(0)\) there is a unique \(\theta_x>0\) with \(\Lambda'(\theta_x)=x\); Chernoff gives \(\limsup\) in (LD) at that value. Under the probability tilted by \(R^\theta\), for every \(\theta>0\), \(\log R/L\to\Lambda'(\theta)\) in probability: apply Chernoff with fixed sufficiently small positive and negative shifts around \(\theta\), staying in \([0,\infty)\), and use differentiability. Take a tilt \(\theta'>\theta_x\) and a narrow interval of this limiting tilted mass entirely above \(x\). Returning to the original measure on that interval gives the lower bound \(\Lambda(\theta')-\theta'(\Lambda'(\theta')+\varepsilon)\). Let the interval shrink and \(\theta'\downarrow\theta_x\). This proves the claimed whole fixed right-tail spectrum.

The statement is solely about the sampled distribution and its finite observation fibres. It gives no algorithm for finding a representation, no estimate for the number of distinct products and no computational hardness statement.
