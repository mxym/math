# Primes in the class of the target with subpower quotient length

Write $L=\log N$. This note uses the following two manuscripts of Karalis and Cleveland.

* [K, *A bilinear estimate at a Goldbach target*, version 4](https://doi.org/10.5281/zenodo.24915629), especially Sections 3–7, 10.1–10.2 and Appendices A and B.
* [R, *One residue class for almost all moduli up to $x^{1-\epsilon}$, and the prime factors of $N-p$*, version 2](https://doi.org/10.5281/zenodo.24891561), especially Theorem 2.5 and its proof.

The results that use K are conditional on its zero hypothesis (a fixed zero-free half-plane $\Re s>\beta_0$, $\beta_0<1$, for the Dirichlet $L$-functions), and use analytic **steps in its proof**, including the model estimate, as inputs. We specify the changes needed in these steps. We do not assume the stated bilinear theorem is already uniform as the length exponents go to zero.

**Proposition 75.** With the above inputs, fix $0<\alpha<1$, $0<\epsilon<\alpha/2$, $A,B>0$. For every sufficiently large even $N$ and every
$$
               N^{1/2}\le Q\le N\exp(-L^\alpha)
$$
all but $O(Q L^{-A})$ of the integers $q\in(Q,2Q]$ prime to $N$ satisfy
$$
 \sum_{\substack{p\in I,\ p\ {\rm prime}\\p\equiv N\bmod q}}\log p
        =\frac{|I|}{\phi(q)}
                   \left(1+O(L^{-\alpha/2+\epsilon})\right)         \tag{1}
$$
simultaneously for all intervals $I\subset[0,N]$ with $|I|\ge N/L^B$. The exceptional set bound is in counting measure. In particular, one can restrict the moduli to primes in the indicated dyad, at the cost of one power of $L$ in the exceptional proportion. The constants can depend on all four parameters and on the analytic inputs.

The range in R, Theorem 1.6 has a fixed power gap from $N$. In (1) the shortest underlying progression can have length on the scale $\exp(L^\alpha)$, with $\alpha$ arbitrarily small and fixed. This requires two changes. First, we save the size of the divisor function of the **target** in the determinant completion estimate. Second, for the quotients with insufficiently many marks we sieve with the **modulus** as the running variable. A pointwise upper sieve on the quotient would lose as much as $L^{1-\alpha}$ in the relative error.

## 1. Removing the large divisor loss in the completions

We use the notation of K, Section 6 in this part only. Let $m_*=\min(U,M_2)$, with $UM_2\ge N$. Let $S$ be squarefree and prime to $N$. In the error term of K, Proposition 6.1 one may replace
$$
              S^4\tau(N)m_*^{-1/10+\epsilon'}
     \quad\text{by}\quad S^4\exp(-c\log m_*/\log L)                 \tag{2}
$$
for an absolute $c>0$, provided $\log m_*\ge L^{\alpha}/5$ and $N$ is sufficiently large. Likewise the line version, Corollary 6.3, holds with the new right side with $S^7$ in place of $S^4$. We will only need $S=\exp(o(\log m_*/\log L))$.

Indeed, in the fixed-coordinate Kloosterman sum estimate (6.4), and the corresponding moving-window step when $M_2<U$, the errors before summing the main terms are $O_{\epsilon'}(UM_2 S^3 m_*^{-1/10+\epsilon'})$ or smaller. Neither has a factor $\tau(N)$. These estimates use only $UM_2\ge N$, the ordering of the two lengths, and coprimality of the shorter coordinate with $N$. Take $\epsilon'=1/100$. It remains to sum, with $m=m_*$, over $x$ in an interval $J\subset[1,16m]$ and one class $x_0\bmod S$,
$$
     1_{(x,N)=1}\prod_{p\mid x,\ p\nmid S}(1-1/p)
       =\sum_{\substack{l\mid x\\(l,S)=1}}\frac{\mu(l)}l
                                   \sum_{e\mid(x,N)}\mu(e).
$$
For each pair $l,e$ with $(l,S)=1$, put $b=[l,e]$. The number of terms with $b\mid x$ differs from $|J|/(bS)$ by $O(\min(1,m/b))$, including when $b>16m$. For $\sigma=1/\log L$ the total error is
$$
 \ll m^{1-\sigma}\sum_{e\mid N}\mu^2(e)\sum_{l\ge1}
         \frac{\mu^2(l)}{l[l,e]^{1-\sigma}}
 \ \ll\ m^{1-\sigma}\prod_{p\mid N}(1+3p^{-1+\sigma})
 \ \ll\ m^{1-\sigma}(\log L)^{O(1)}.                              \tag{3}
$$
Primes off $N$ contribute a bounded product from $p^{-2+\sigma}$. In the last step split at $L^2$, using $p^\sigma\le\exp(2)$ below the split and at most $2L$ primes above it. The principal sum over $l,e$ is the unchanged absolutely convergent Euler product of K, Step 4. This proves (2), also for the summation over $y$ in Step 3′. The line conditions cost at most $S^3$ matrix classes.

## 2. Bilinear estimate down to $\exp(L^\alpha/4)$

Take
$$
 \theta=\alpha/2-\epsilon/2,\qquad \iota=\epsilon/4,\qquad
 \varrho=\alpha/2,\qquad \zeta=3\alpha/4,\qquad z=\exp(L^\zeta).
$$
These are the parameters $(\theta_2,\iota,\varrho,\zeta)$ in K. In particular
$$
 \theta+\iota<\varrho,\qquad \varrho+\theta<\alpha,\qquad
                         \theta<\zeta<\alpha.                       \tag{4}
$$
For any fixed $C_0,D_0>0$, take an admissible family of $k$ prime bands as in K, Definition 2.1, with $k$ and its minimum mark exponent sufficiently large. Thus the mark logarithms are in disjoint intervals $(\lambda_i,2\lambda_i]$, consecutive $\lambda_i$ increasing by factors at least 7, from at least $B_0\log L$ to $\lambda_k\le L^\theta$, and primes dividing $N$ are omitted. Let $\mathcal A$ be the products of one prime from each band. With $\nu(m)=\mu(m)1_{P^-(m)>z}$ we use
$$
 \left|\sum_{\substack{m\sim M_1,n\sim M_2\\mn\in I}}
 \nu(m)1_{(m,N)=1}\beta_n
     \sum_{\substack{a\mid N-mn\\a\in\mathcal A}} c((N-mn)/a)\right|
              \ll N L^{-D_0},                                      \tag{5}
$$
where $I\subset(0,N)$ is an interval, $|\beta_n|\le L^2$ on rough integers coprime to $N$, $|c|\le1$, and
$$
     M_1,M_2\ge\exp(L^\alpha/4),\qquad NL^{-C_0}\le M_1M_2\le N .
$$
The notation $m\sim M$ means $M<m\le2M$. Here and throughout the constants on the exponents of $L$ are fixed independently of $N$.

Here is the transfer from the proof of K, Proposition 10.3(ii). Increase its square saving $E$ first so that $E/2>D_0+5$ and $3A_0-1>C_0+1$, using its parameter choices, then take $k,B_0$ sufficiently large. The scale count in that proposition is $O(L)$, its cofactor norm is bounded for $|c|\le1$, and the harmonic normalization of the bands is bounded above and below for fixed $k$. The following points cover the uses of a lower bound on the lengths.

1. The use of K, Lemma 2.5 on the first coefficient requires only twists $m^{iu}$ with $|u|\le L^{C_1}$, where $C_1$ depends on the constants already chosen. In fact the Perron height in the proof of K, Proposition 10.3(ii) is $L^{2E+4C+34}$ with $C=2$. The integers within relative distance $T^{-1/2}$ of a cut at height $T$ contribute $O(NL^{C+15/2}T^{-1/4})$ by Hölder and the fourth divisor moment as in K, pp. 65–66. This estimate has no minimum dyad length. The remaining major-arc twists are also bounded by a fixed power of $L$. In the proof of Lemma 2.5 in Appendix B the Bonferroni products $e$ have size at most $\exp(O(L^\zeta\log L))=M_1^{o(1)}$. Both the divisor cutoff error and dropping factors of $N$ above $z$ still save every fixed power of $L$. In applying Lemma B.2 on length $M_1/e$, its conductor and height factor is now $(eL^{O(1)})^{O(1)}=M_1^{o(1)}$, and there are $M_1^{o(1)}$ products. A fixed exponent $\beta_2<1$ in that lemma thus gives the required cancellation. The prime sum hypothesis on the lowest band is obtained by K, Lemma 2.3 unchanged.
2. The common-mark estimate, the determinant reduction and the major-arc argument in K, Sections 3–4 use $X=M_1M_2$, the support restrictions and coefficient bounds. In particular character orthogonality in Step 5(b) uses the range of the product, not the shorter length. Use the extensions to $X\ge NL^{-C_0}$ and both signs of the cofactor precisely as in K, Section 10.2. The rough-number upper bounds in (10.5) need only $M_i\ge z^2$. The padding and primitive-vector steps in Section 5 use the inequalities on $Y,z,H$ there, in particular $5Y<z$, and $UM_2=HX\ge N$ by the minimum exponent on the marks. The class size bound uses $X\le N$.
3. In K, Proposition 7.2 the path count gives $\log S+\log W_R=O(L^{\varrho+\theta})$, with $R=\lceil L^\varrho/2\rceil$ and $W_R$ the sum of absolute path weights plus one. The logarithm of the number of indicator boundaries in that proof is $O(L^{\theta+\iota}+\log L)$, by (5.9) and the count on pp. 48–49. We have $m_*=\min(HM_1,M_2)\ge\exp(L^\alpha/4)$. Replace the mesh $m_*^{-1/80}$ by
$$
                   h=\exp(-c\log m_*/(10\log L))
$$
with $c$ from (2). The total errors divided by $UM_2$ include $O(h^{-3}W_R S^7 h^{10})$ from completed cubes and $O(h W_R\exp(O(L^{\theta+\iota}+\log L)))$ from boundary cubes. Indeed the $S=1$ instance bounds the number of points in each cube by $O(UM_2 h^3)$. Both errors are $O(L^{-2ER})$ by the strict gaps in (4), and the one-edge calculation has the same bounds. The model norm and the interpolation have no new length dependence. This is where the second inequality of (4) is needed.

Thus the cited proof gives (5) with the stated lengths. In particular no assertion of uniformity of the original $O_\delta$ constants as $\delta\downarrow0$ is used.

## 3. The typical quotients

Fix a large $C>B+5$, increasing it when needed. Initially work inside $[NL^{-C},N-NL^{-C}]$. Put $P=\exp(L^\alpha)$, $K=N/Q\ge P$. We claim for any fixed $D>0$, taking the parameters of (5) sufficiently large, that
$$
 \sum_{\substack{q\sim Q\\(q,N)=1}}
  \left|\Theta_{\rm typ}(I;q)-\frac{|I|}{\phi(q)}(1-u_q)\right|
                            \ll_D NL^{-D}.                           \tag{6}
$$
Here the typical part counts primes $p$ from (1) for which $\kappa=(N-p)/q$ meets at least $3k$ of the bands
$$
 \mathcal P_j=\{p:e^{\lambda_j}<p\le e^{2\lambda_j},\ p\nmid N\},
 \quad \lambda_j=2^{j-1}B_0\log L,\quad
               1\le j\le J=\left\lfloor\log_2\frac{L^\theta}{B_0\log L}\right\rfloor .
$$
We use $u_q$ of R, (2.3)–(2.4), the probability of fewer than $3k$ hits with independent marks, a mark $\ell$ having probability $1/(\ell-1)$ for $\ell\nmid q$ and $1/\ell$ for $\ell\mid q$. Mertens and $J=O(\log L)$ give
$$
             u_q\ll 2^{-J}(2J)^{3k}= L^{-\theta+o(1)}.             \tag{7}
$$
The same estimate holds for independent mark probabilities $1/\ell$ throughout. Constants including $k$ can be very large but are fixed before $N$ tends to infinity.

For (6) use the proof of R, Theorem 2.5(i), with the following choices.

* In the rough Vaughan identity take $U_0=V_0$ a power of 2 in $(P^{1/3}/2,P^{1/3}]$. For Type II, take the first $3k$ hit bands and activate every third starting at the first. They are separated by factors at least 8 in logarithmic length. With $s_q$ arbitrary unit phases the Ramaré identity of R, Lemma 2.3, gives for each pattern the cofactor coefficient $\sum_{q\sim Q,\ q\mid h,\ (q,N)=1}s_q g_{\rm pattern}(h/q)$, bounded by $\tau(h)$. This is precisely the expansion in R, (3.3). The square-mark error is $O(NL^{-D-10})$ per pattern for sufficiently large $B_0$, by the fourth divisor moments in the proof of R, Proposition 3.1. Truncation at $L^{D+37}$ costs $O(NL^{-D-2})$ there by the second and sixth moments. Apply (5) to the remaining coefficient divided by $L^{D+37}$ with $D_0=2D+50$, $C_0=C+3$. Both dyads exceed $P^{1/4}$ and for every contributing dyad pair $NL^{-C}/4\le M_1M_2\le N$. The $O(L^2)$ choices of dyads and at most $L$ patterns are covered.
* In the Type I counts of R, Lemma 3.3 take sieve level $P^{1/20}$. The ratio with $\log z$ is $L^{\alpha-\zeta}/20$. The fundamental lemma saves every power of $L$, with total additive error $O(P^{1/16})$ for each rough $h\le U_0V_0$, since the inclusion-exclusion (3.5) of R costs at most $L+1$ terms. The additive cost with logarithms is $O(P^{3/4})$ per modulus, summable to $O(NP^{-1/4})$. The large primes of $N$ cost at most $O(L(|I|/(qhz)+1))$ at this step.
* For the evaluation in R, Lemma 3.4 the shortest partial sum used in Proposition 3.5 has endpoint at least $P^{1/7}$. In the contour argument there the exponential saving is $\exp(-c_1\log y/\log z)$ for such an endpoint $y$, with an additional $z^{-1/2}$ term, both multiplied by fixed powers of $L$. This suffices by $\zeta<\alpha$. The principal term is therefore the one in (6). The exceptional prime powers and the repeated large divisor in the second Vaughan term have negligible total contribution by the divisor moment estimates there.

This proves (6). In particular the part with arbitrarily strong savings is the comparison on a restricted set of quotients.

## 4. An upper estimate in the other variable

This part does not use the zero hypothesis. Let $\mathcal E$ be the positive integers missing the typical condition. In any real interval $J_0$ of length $V\ge P/L^{C_2}$, $C_2$ fixed,
$$
                    \#(\mathcal E\cap J_0)\ll V L^{-\theta+o(1)} .  \tag{8}
$$
Indeed one can permit any set of fewer than $3k$ hit bands, requiring the others to be missed. An upper sieve on $J_0$ to level $P^{1/2}$ costs $O(P^{1/2}L)$ per choice and gives the product of $1-1/\ell$ up to a bounded factor. Sum as in (7).

We need a moment estimate for a **prescribed** finite set $\mathcal B\subset[1,2K]$ of integers. Let $\mathcal Q\subset(Q,2Q]$ be an interval of length at most $V_0$ with $Q/L^{C_2}\le V_0\le Q$. Write
$$
        H(q)=\#\{b\in\mathcal B:N-qb\text{ is prime and }
                                          N-qb\ge NL^{-C}\}.
$$
For any fixed positive integer $r$, if $|\mathcal B|\le M_0$ and $M_0\ge L$, then
$$
             \sum_{q\in\mathcal Q} H(q)^r
                 \ll_r V_0 (\log L)^{O_r(1)}(M_0/L)^r.             \tag{9}
$$
To prove this group the tuples in the expansion by their number $s$ of distinct entries. For fixed distinct $b_1,\ldots,b_s$ the forms $N-q b_i$ have $s$ distinct roots at every prime not dividing
$$
              D_b=N\prod_i b_i\prod_{i<j}|b_i-b_j|.
$$
In applying an upper sieve omit primes dividing $D_b$ and primes $\le 2r$. Sieve through $Q^{c_r}$ for a sufficiently small fixed $c_r>0$ and use level $Q^{1/3}$. The forms being counted exceed the sieving primes. The dimension-$s$ upper sieve gives
$$
 \ll_r V_0 L^{-s}\prod_{\ell\mid D_b}(1-1/\ell)^{-s}
                       + Q^{1/3} L^{O_r(1)} .
$$
For example this follows from the fundamental lemma with a large fixed level ratio, since the possible $s^{\omega(d)}$ classes modulo a squarefree $d$ have interval remainders bounded by their number. We used $\log Q\ge L/2$. The product is $(\log L)^{O_r(1)}$ by $D_b\le N^{O_r(1)}$ and the same split as in (3). The additive error is negligible even for $V_0=Q/L^{C_2}$. There are $O_r(M_0^s)$ tuples for each $s$ and $M_0/L\ge1$, proving (9). No assumption of independence of the linear forms enters the proof.

Now let $I$ have length $\lambda N\ge N/(2L^B)$ and lie inside the trimmed range. Divide $(Q,2Q]$ into at most $2/\lambda$ pieces of length at most $\lambda Q$. On each piece all possible quotients $(N-p)/q$ lie in a **common** interval of length at most $2\lambda K$, since changing $p$ moves the quotient by at most $\lambda K$ and changing $q$ does the same. Use (8) on an interval enlarged to length $2\lambda K$. Take for $\mathcal B$ the exceptional positive integers in this interval up to $2K$. In (9) take $V_0=\lambda Q$, $M_0=\lambda K L^{-\theta+\epsilon/8}$ and $C_2=B+3$. As $K\ge P$, this $M_0$ exceeds $L$ and dominates the count for large $N$. Adding over pieces gives
$$
 \sum_{q\sim Q}\left(\frac{\Theta_{\rm exc}(I;q)}{\lambda K}\right)^r
                      \ll_r Q L^{-r(\theta-\epsilon/8)+o(1)}.        \tag{10}
$$
In this formula $\Theta_{\rm exc}$ is the sum with $\log p$ on the exceptional quotients, defined also for $(q,N)>1$. We used $\log p\le L$. In particular, except on $O(Q L^{-A_1})$ moduli, this part is at most $\lambda K L^{-\theta+\epsilon/3}$ for any fixed $A_1$, on taking $r> 6(A_1+1)/\epsilon$.

## 5. Simultaneous intervals

Take a grid of spacing at most $NL^{-C}$ with $O(L^C)$ points between the two trimming boundaries, including both. Use $A_1>A+2C+4$ and take $D>A_1+B+4$ in (6). By Markov, for each grid interval of length at least $N/(2L^B)$ the absolute discrepancy in (6) is $\le \lambda K L^{-\theta}$ outside $O(QL^{-A_1})$ moduli. Equations (7) and (10) then give (1), since $|I|/\phi(q)\ge\lambda K/2$ and $\theta=\alpha/2-\epsilon/2$. Take the union over all grid intervals. Trimming and rounding lose $O((K L^{-C}+1)L)$ by elementary counting of a single class. This is negligible on the scale in (1) as $C>B+5$. This finishes the proof. $\square$

For a given dyad the triangle inequality, (6) and the first moment in (10) give a bound $O(NL^{-\alpha/2+\epsilon})$ for the sum of absolute errors for a fixed long interval. A bound of this order on each dyad does not imply the $o(N/L)$ error summed over **all** moduli in the near-full-level reduction of K, Remark 12.6. In addition, only $\alpha<1/2$ overlaps the endpoint range considered in Remark 12.7. That observation is about a proposed deduction in a preprint. We give a direct signed reduction separately.
