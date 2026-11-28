# Two-phase weighted energy of uniform integer-product fibres

Fix \(k,m\ge2\) and \(\Gamma\ge0\). Let \(1\le H_1\le\cdots\le H_k\) be arbitrary integers, and let \(X_i\) be independent uniform integers in \([1,H_i]\). Put \(Z=\prod_iX_i\), and let \(R(z)\) be the number of ordered tuples in this box with product \(z\). For every prime \(p\) let \(a_p=\#\{i:p\le H_i\}\), and put
\[
 S(Z)=\sum_{p\mid Z}\log a_p,\quad
 \ell_i=\log\log\max(3,H_i),\quad L=2+\ell_{k-1},\quad
 a(u)=\#\{i:\ell_i\ge u\}.
\]
All logs are natural except the literal \(\log_2\). Define, for integers \(r\ge1\) and \(-\Gamma\le\gamma\le0\),
\[
 C_m(r,\gamma)=r^{m+\gamma}-m(r-1)-1,\qquad
 J_m(r,\gamma)=r^{1+\gamma}-r,
\]
and set both functions to zero at \(r=0\).

**Theorem.** Uniformly over the heights and \(\gamma\in[-\Gamma,0]\),
\[
 \log\mathbb E\big[R(Z)^{m-1}e^{\gamma S(Z)}\big]
 =\int_0^\infty \max\{C_m(a(u),\gamma),J_m(a(u),\gamma)\}\,du
           +O_{k,m,\Gamma}(\log L).                                   \tag{1}
\]
There is no bounded-ratio hypothesis on the heights. Upper and lower bounds allow some heights to stay bounded.

For \(r\ge2\), the first coefficient is at least the second just when
\[
 \gamma\ \ge\ g_m(r)
       :=-1-\frac{\log\big((1+r+\cdots+r^{m-2})/(m-1)\big)}{\log r}.     \tag{2}
\]
This transition is independent of \(r\) for \(m=2\) and is strictly decreasing with \(r\) for \(m\ge3\). Thus on the ordered log-log layers the complete-array phase, if present, begins at zero and ends at one cutoff; larger scales are governed by matching, not just by the complete-array continuation. At common fixed powers the entire coefficient in units of \(\log\log N\) is the maximum at \(r=k\). For instance with \(m=3\) and \(\gamma=-8/5\), layers with three labels favor the complete array and layers with two favor the matching; compare \(3^8<6^5\) and \(2^8>3^5\).

This is a joint tilt with a positive integer power of the fibre and a nonpositive prime weight. It is not a negative power of the fibre, a statement about distinct products, or a method of finding representations. It extends the weighted moment bound that was used in the repository's earlier positive-spectrum theorem; that marginal result alone does not determine the joint transition in (1).

## 1. Exact extremum of a partite support with all labels active

Let \(r\ge2\), \(\mathcal A\subseteq[r]^m\), and suppose every value occurs in every mode. For its incidence matrix, whose column for \(x=(x_1,\ldots,x_m)\) is the concatenation of the \(m\) standard basis vectors with indices \(x_j\), let \(\rho\) be its real rank, and let \(E=|\mathcal A|\). Then
\[
 E\le r\left(1+\frac{\rho-r}{m-1}\right)^{m-1}
 \le r+\frac{r^m-r}{(m-1)(r-1)}(\rho-r).                               \tag{3}
\]
Indeed, the linear rank of these columns equals one plus their affine dimension: all columns have first block sum one. Project their affine span to its first \(j\) blocks. Let \(d_j\) be the increase in dimension at step \(j\). Then \(d_1=r-1\), as all labels occur there, and \(0\le d_j\le r-1\) for every other block, because that block lies in its simplex affine hyperplane. For a fixed prefix of \(j-1\) blocks, the possible projected vertices in block \(j\) lie in an affine subspace of dimension \(d_j\). Any subset of the standard basis is affinely independent, so there are at most \(d_j+1\) possibilities. This bounds \(E\) by \(r\prod_{j>1}(1+d_j)\). Since \(\sum_{j>1}d_j=\rho-r\), AM–GM gives the first inequality; the convex function on the middle of (3) lies below its secant joining \(\rho=r\) to \(\rho=m(r-1)+1\), giving the second.

For any \(t>0\), the maximum of \(tE-\rho\) is therefore exactly
\[
 \max\{ t r^m-[m(r-1)+1],\ tr-r\}.                                    \tag{4}
\]
Both values are realized: the full grid has rank \(m(r-1)+1\) and the diagonal matching rank \(r\). At \(r=1\) the active grid has one cell, so the same conclusion holds. Formula (2) follows by taking \(t=r^\gamma\) and factoring \(r^m-r\). For \(m\ge3\), \(z\mapsto\log((1+e^z+\cdots+e^{(m-2)z})/(m-1))\) is strictly convex, is zero at zero, and therefore its quotient by \(z>0\) strictly increases. This proves the monotonicity asserted in (2).

## 2. Uniform weighted transport bound

Use \(t_p=\max(1,a_p)^\gamma\), \(f(n)=\prod_{p\mid n}t_p\) and
\[
 w(x)=\exp\left(-\sum_{p\le x}(1-t_p)/p\right).
\]
The following elementary independent-box bound will be used with a fixed number \(b\) of variables:
\[
 \sum_{1\le d_j\le x_j,\ 1\le j\le b} f(\prod_j d_j)
                      \ll_{k,m,\Gamma,b} \prod_j x_jw(x_j).         \tag{5}
\]
For clarity, \(\sum_{n\le x} f(n)\log n\le
\sum_{u\le x}f(u)\sum_{p^e\le x/u}e\log p\ll x\sum_{u\le x}f(u)/u\).
Here \(f(p^eu)\le f(u)\); Chebyshev bounds the inner prime-power sum by \(O(x/u)\). Mertens' theorem and the reciprocal Euler product bound give \(\sum_{u\le x}f(u)/u\ll \log(2x)w(x)\). Dividing by \(\log n\ge\tfrac12\log x\) for \(n\ge\sqrt x\) proves \(\sum_{n\le x}f(n)\ll xw(x)\), the smaller \(n\) being absorbed by \(w(x)\gg1/\log(2x)\). Also \(w(X/l)/w(X)\ll_\epsilon l^\epsilon\) for \(X\ge l\ge1\), by bounding the missing Mertens sum and using \(\log(2X)/\log(2X/l)\ll_\epsilon l^\epsilon\).

Since \(t_p\ge k^{-\Gamma}\), use a fixed \(K\ge\max(2,k^\Gamma)\) in
\[
 f(\prod_j d_j)\le\prod_j f(d_j)\prod_{j<j'}K^{\omega(\gcd(d_j,d_{j'}))}.
\]
At a prime present in \(s\) variables the overcount is controlled by \(s-1\le\binom{s}{2}\). Expand the pair factors over squarefree divisors \(l_{jj'}\) with coefficient \((K-1)^{\omega(l_{jj'})}\). The resulting variable \(d_j\) must be divisible by the least common multiple \(l_j\) of its incident divisors. Its conditional sum of weights is at most \(C_\epsilon x_jw(x_j)l_j^{-1+\epsilon}\), using \(f(l_jv)\le f(v)\) and the proven one-variable bound; it vanishes when \(x_j<l_j\). For a prime selected on any pair at least two \(l_j\)'s contain it, so the correction Euler product has factors \(1+O(p^{-2+2\epsilon})\) and converges. This proves (5).

The expectation in (1) is the sum over all ordered \(m\) representations of the same product, each weighted by \(f(Z)\), divided by \(\prod_i H_i\). For each prime and each representation, make a list of the coordinate labels repeated by their exponents. The lists have the same length. Zipping them constructs an array of exponents whose one-mode margins are the prescribed exponents; taking the product across primes gives an array of positive integer entries \(d_e\). It determines its ordered tuple by the one-mode products, so summing over all such arrays can only enlarge the expectation.

Define \(J_i=\lfloor\log_2H_i\rfloor\), \(b_e=\lfloor\log_2d_e\rfloor\), and \(Q=\sum_iJ_i-\sum_e b_e\). The dyadic sum in every slice is at most its corresponding \(J_i\), and \(Q\ge0\). Enlarge to the independent boxes \(d_e\le2^{b_e+1}\), and apply (5). The result is bounded by \(C\sum_b 2^{-Q}\prod_e w(2^{b_e+1})\). Complete \(b\) to a nonnegative integer \(B\ge b\) with every margin vector exactly \(J\), by zipping the lists of deficit labels in all modes. For each \(B,Q\), there are at most \((Q+1)^{k^m}\) preimages of a chosen deterministic completion. Also
\[
 \frac{w(2^{b_e+1})}{w(2^{B_e+1})}\ll (B_e+1)/(b_e+1)\le Q+1
\]
by Mertens. Summing \(2^{-Q}\) times the fixed polynomial cost gives a constant times the weighted sum over the exact-margin \(B\).

Let \(J_*=J_{k-1}\), \(t_i=\log(\min(J_i,J_*)+1)\), and classify \(B\) by
\(u_e=\lfloor\log(\min(B_e,J_*)+1)\rfloor\). Put \(r(s)=\#\{i:t_i\ge s\}\).
There are \(O((1+L)^{k^m})\) patterns. By Mertens on each interval of the step weight, the logarithm of its entry weight is
\[
 \log w(2^{B_e+1})=-\int_0^{u_e}(1-r(s)^\gamma)\,ds+O_{k,m,\Gamma}(1).
\]
This uses that \(\ell_i=\log(J_i+1)+O(1)\); shifting the finitely many endpoints costs \(O(1)\). Clipping all heights at \(H_{k-1}\) leaves every prime weight unchanged, and the integral has no support above \(t_{k-1}\), including for the single possibly oversized cell \(e=(k,\ldots,k)\).

Fix a pattern. In decreasing order of \(u_e\), retain a column of the incidence matrix exactly when it is independent of those previously retained. Prioritize the top cell in ties: if it may exceed \(J_*\), its weight is maximal and it is retained. At every positive layer \(s\), the number retained with \(u_e\ge s\) is the rank \(\rho(s)\) of the full set at that layer. All off-basis coordinates determine the basis coordinates from the fixed margins. Thus the number of arrays of that pattern is at most \(C\exp(\int(E(s)-\rho(s))\,ds)\), where \(E(s)\) counts all cells at that layer. The weighted sum of that pattern is at most \(C\exp(\int(r(s)^\gamma E(s)-\rho(s))\,ds)\).

Away from fixed-width neighborhoods of the \(t_i\), the supported columns at level \(s\) are contained in the active \(r(s)^m\) grid and use every active label in each mode: an active slice has some entry \(\ge J_i/k^{m-1}\), and if \(t_i\) exceeds \(s\) by more than \((m-1)\log k+2\), the cap and floor still leave its logarithm \(\ge s\). Inactive slices have no such entry. Apply (4) at each level. The excluded neighborhoods have total bounded length and uniformly bounded integrands. Replacing \(r(s)\) by \(a(s)\) costs only \(O(1)\) since \(\ell_i\) and the unclipped \(t_i\) differ by \(O(1)\), and all levels with at most one active coordinate contribute zero. The bound on the number of patterns proves the upper half of (1).

## 3. Lower bound: select exactly the complete-phase prime layers

Define \(D_*=\int_{\mathcal I}(a(s)-1)_+\,ds\), where \(\mathcal I\) consists of the layers with \(a(s)\ge2\) and \(C_m(a(s),\gamma)\ge J_m(a(s),\gamma)\). By (2) this is an initial interval up to endpoints, possibly empty. Write \(\lambda_*=|\mathcal I|\). In the prime version select precisely the \(p\) with \(a_p\ge2\) and \(C_m(a_p,\gamma)\ge J_m(a_p,\gamma)\). If this set is nonempty it is the primes up to a height \(H_j\le H_{k-1}\); denote that height by \(p_*\). If the corresponding interval of scales is empty and no \(p\) is selected, put \(p_*=1\). The only discrepancy between \(\lambda_*\) and \(\log\log\max(3,p_*)\) can be a bounded-height endpoint and is \(O(1)\): if the minimal live-count criterion is \(r_0\in[2,k]\), the cutoff height is \(H_{k-r_0+1}\), also when that height equals one. In particular
\[
 D_*=\sum_{i<k}\min(\ell_i,\lambda_*).
\tag{6}
\]
This equality uses that the layer contributes the count of live coordinates other than the last.

Assume \(L\) is large. Compress any height \(H_i\ge L^8\) to \(x_i=\lfloor e^{-1/L}H_i\rfloor\); otherwise \(x_i=H_i\). The compressed event for the original box has probability \(1-O_k(1/L)\), and conditional on it the coordinates are independent uniform to \(x_i\). Put \(h_i=\min(H_i,H_{k-1})\). If \(h_i\ge e^{L^3}\) set
\[
 y_i=\exp\big(L^{-2}\log\lfloor e^{-1/L}h_i\rfloor\big),
\]
and otherwise set \(y_i=1\). The cutoffs are nested, \(y_{k-1}=y_k\le H_{k-1}\), and every coordinate with a nonempty cutoff is compressed. The harmonic mass of omitted primes between \(y_i\) and \(h_i\) is \(O(\log L)\), by Mertens: the log division subtracts \(2\log L\) after taking logs again, and skipping a small height costs at most \(3\log L+O(1)\).

For every prime \(p\le y_k\) let \(B_p\) be the total exponent in its eligible coordinates \(i\) with \(p\le y_i\), and let \(m_p\) denote their number. Put
\[
 S_*=\sum_{p\le y_k}\log a_p\,{\bf1}_{B_p>0},\qquad
 K=\prod_{p\le\min(p_*,y_k)}\binom{B_p+m_p-1}{m_p-1}.
\]
Thus \(K\) counts all reallocations of exponents of eligible **selected** primes only. All other exponents, including those of a prime in its ineligible coordinates, will remain fixed.

By the Kubilius–Tenenbaum estimate for the full finite vector of valuations (Ford, Lemma 2.1), the array \((v_p(X_i):p\le y_i)\) in the compressed model is within
\[
 O((L^2)^{-L^2}+e^{-L^3/3})
\tag{7}
\]
in total variation of independent variables \(G_{ip}\) with distribution \(\Pr(G_{ip}=b)=(1-1/p)p^{-b}\). Indeed a nonempty cutoff has \(\log x_i\gg L^3\) and \(\log x_i/\log y_i\ge L^2\). Use the Ford statement with exponent \(\epsilon=1/2\); empty arrays cost zero. Set a nonnegative weight
\[
 W=e^{\gamma S_*}K^{m-1}.
\]
In the independent model its expectation factors prime by prime, and tilting by it retains conditional uniformity of allocations given the \(B_p\), since a composition has probability proportional to \(p^{-B_p}\). At \(B_p=0\) the local weight is one; at \(B_p=1\) it is \(a_p^\gamma\) times \(m_p^{m-1}\) for a selected prime, and \(a_p^\gamma\) otherwise. The expectations restricted to \(B_p\ge2\) are \(O(p^{-2})\): the local composition count grows at most as \((1+B_p)^{k-1}\), and \(B_p\) is a sum of at most \(k\) geometric variables, giving a fixed polynomial times \(p^{-b}\) for its mass at \(b\). Hence the normalizer \(\mathbb EW\) in this model satisfies
\[
 \log\mathbb EW
 =\int_{\mathcal I}[a(s)^{m+\gamma}-a(s)]\,ds
  +\int_{\mathcal I^c}[a(s)^{1+\gamma}-a(s)]\,ds+O(\log L),             \tag{8}
\]
with zero integrands at \(a=0\). This applies Mertens to the finitely many steps, using
\(m_p=a_p\) except for ranges with total harmonic mass \(O(\log L)\).
Also \(\mathbb EW\ge e^{-O(L)}\), since each local normalizer is at least \(\Pr(B_p=0)=(1-1/p)^{m_p}\).

For each of the first \(k-1\) coordinates, bin the logarithm of its eligible selected-prime part into intervals of width \(1/((k-1)L)\). Let \(F_0\) be the size of the joint bin containing the sampled allocation, among the \(K\) possibilities. Same-bin reallocations keep the total product, change the first \(k-1\) eligible selected-prime logarithms by at most that width, and change the last by their negative sum. Each coordinate that changes had a \(1/L\) log reserve in the original box. Thus \(R(Z)\ge F_0\) on the compressed event. In the independent model under the weight \(W\), the conditional expectation of \(\log(K/F_0)\) given the \(B_p\) is the entropy of the bin vector. By its coordinatewise range count it is at most the sum of
\[
 \log\left(1+(k-1)L\sum_{p\le\min(y_i,p_*)} B_p\log p\right),
                       \qquad i<k .
\]
At a prime the tilted first moment of \(B_p\) is \(O_{k,m,\Gamma}(1/(p-1))\), by the same geometric tail bound, and its normalizer is bounded below by \((1-1/p)^k\ge2^{-k}\). Jensen's inequality and \(\sum_{p\le z}\log p/(p-1)\ll\log(2z)\) give the expected bin cost at most \(D_*+O(\log L)\), by (6).

The preceding weighted normalizer and the expected bin bound transfer from the independent to the integer model. Here is a bound that also works when \(m\) is large and avoids exponential moments of total prime valuations. For any fixed \(v\ge1\), \(W^v\le K^{v(m-1)}\), and
\[
 K^v\le\prod_{i,p\le y_i}(1+v_p(X_i))^{v(k-1)}.
\]
Use \(1+\sum b_i\le\prod(1+b_i)\) in each prime's total. For each nondecreasing function of a valuation, expand it as its value at zero plus nonnegative increments times the indicators \(\{p^j\mid X_i\}\). Expected products of such indicators are at most the corresponding independent geometric probabilities, by the usual divisor count in \([1,x_i]\). Under the geometric model each fixed polynomial moment in a single valuation is \(1+O(1/p)\), so the moments of \(W\) in both models are at most \(\exp(O(L))\). Also \((\sum_{i,p}v_p(X_i))^4\) has expectation \(O_k(L^4)\): distinct-prime mixed moments are dominated by their products of geometric moments, and each positive moment up to four is \(O(1/p)\). As \(|\log(F_0/K)|\le\log K\le(\log k)\sum v_p(X_i)\), Cauchy–Schwarz shows that the second moments needed for \(W\) and \(W\log(F_0/K)\) are at most \(\exp(O(L))\). Combining with (7) and the \(\exp(-O(L))\) lower bound on the model normalizer gives negligible **relative** coupling errors for the normalized expectations. In the compressed integer law tilted by \(W\), denoted \(\mathbb E_W\), we now have (8) and
\[
                     \mathbb E_W\log(F_0/K)\ge-D_*-O(\log L).         \tag{9}
\]

For negative \(\gamma\) it is important to control the omitted prime mass under this same tilted law:
\[
                         \mathbb E_W(S-S_*)=O(\log L).                \tag{10}
\]
The difference is nonnegative and bounded by \((\log k)\sum_i\sum_{y_i<p\le h_i}{\bf1}_{p\mid X_i}\), since a prime dividing \(Z\) but absent from the eligible sum must divide an ineligible coordinate, and weights vanish above \(H_{k-1}\). If \(y_i=1\), \(W\) does not use the coordinate, so the usual probability at most \(1/p\) suffices. Otherwise omit \(p>\sqrt{x_i}\) at deterministic cost at most one per coordinate. For \(y_i<p\le\sqrt{x_i}\), conditional on \(p\mid X_i\), write \(X_i=pV\) with \(V\) uniform up to \(\lfloor x_i/p\rfloor\). All eligible exponents of the \(i\)-th coordinate are unchanged because \(p>y_i\). The new height \(x'_i=\lfloor x_i/p\rfloor\) satisfies \(\log x'_i\ge\tfrac12\log x_i-O(1)\) and \(\log x'_i/\log y_i\ge L^2/3\) for large \(L\). Thus (7) with harmless new constants still gives superexponentially small variation for the **same** eligible cutoffs and independent model. The preceding moment bounds, now with \(x'_i\), also hold uniformly. The ratio of expected \(W\) under this height change to its original expected value is \(1+o(1)\) uniformly, since their geometric reference normalizer is identical and at least \(e^{-O(L)}\). The tilted probability is thus \(O(1/p)\). Summing the omitted harmonic masses proves (10).

Finally use the tilting identity and Jensen in the compressed box:
\[
 \log\mathbb E_c[e^{\gamma S}F_0^{m-1}]
 \ \ge\ \log\mathbb E_c W
  +(m-1)\mathbb E_W\log(F_0/K)+\gamma\mathbb E_W(S-S_*).
\]
With (8)–(10) and the compression probability this is precisely the lower bound of (1). At bounded \(L\), the upper argument is uniform and \(R\ge1\); Jensen on \(e^{\gamma S}\) gives a constant lower bound because \(\mathbb ES\le(\log k)\sum_{i,p\le h_i}1/p=O_k(L)\). This closes all endpoint and bounded-height cases.
