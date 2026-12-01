# A superlogarithmic lower bound for partition-value rank

Research note with a written proof and author checks. This version has not received independent whole-proof review or external peer review. This is partial progress toward the second question of Erdős #1106, not a solution of $F(N)>N$.

## The result

Let $p(n)$ be the ordinary partition function and $P^+(m)$ the largest prime divisor of $m>1$. For all sufficiently large integers $N$, the multiplicative rank of
$
\left\{p(n):N\le n\le N+\lfloor(\log N)^4\rfloor\right\}
$
is
$
 \gg \frac{(\log N)^2}{(\log\log N)^{5/2}}.                       \tag{1}
$
Here multiplicative rank means the dimension over $\mathbb Q$ of the span of their prime-exponent vectors, equivalently the largest size of a multiplicatively independent subfamily. In particular the number $F(X)$ of different primes dividing $\prod_{1\le n\le X}p(n)$ satisfies the same lower order bound for all large $X$. Moreover, the above short interval contains an $n$ with
$
P^+(p(n))\gg \frac{(\log N)^2}{(\log\log N)^{3/2}}.               \tag{2}
$
The last claim concerns a point in every stated interval, not the density-one largest-prime-factor problem.

The mechanism is to reuse powers of one bounded-coefficient shift polynomial with a high-order zero at 1. The benefit of the zero order is paid only once in the coefficient height of the seed, and enables an exponentially large separated digit alphabet at every reuse. A Laplace representation keeps the comparison uniform for all powers of the growing seed.

## 1. Choose a low-height seed with a high-order zero

For an integer $D$ large enough there is a nonzero $Q\in\mathbb Z[z]$ of degree at most $D$, with coefficients in $\{-1,0,1\}$ and constant coefficient $\pm1$, whose exact vanishing order $t$ at 1 satisfies
$
 c_1\sqrt{D/\log(D+1)}\le t\le c_2\sqrt D.                        \tag{3}
$
For the lower bound, encode each subset of $\{0,\dots,D\}$ by its $K$ sums of $\binom{k}{h}$ for $0\le h<K$, taking $K=\lfloor\sqrt{D/(4\log(D+1))}\rfloor$. The total number of possible vectors is at most $\prod_{h<K}(1+\binom{D+1}{h+1})$ by the hockey-stick identity. Its logarithm is at most $K\log 2+\tfrac12K(K+1)\log(D+1)<(D+1)\log 2$ for large $D$. Two subsets collide, and their difference polynomial is nonzero with its first $K$ Taylor coefficients at 1 zero. Divide by its initial monomial to make the constant coefficient $\pm1$, without changing the multiplicity at 1. The upper bound is Borwein–Erdélyi–Kós, Theorem 2.1 at the coefficient parameter $L=1$, since $|Q(0)|=1\ge\max_{k\ge1}|[z^k]Q|$. No lower bound for *integer* seeds is inferred from their real-coefficient construction.

Fix a sufficiently small absolute $c_0>0$, put
$
L=\log N,\ L_2=\log\log N,\quad
D=\lfloor c_0(L/L_2)^2\rfloor,\quad J=\lfloor L^2\rfloor,
$
and choose such a seed. Then $JD\le(\log N)^4$, and (decreasing $c_0$ once in terms of the absolute $c_2$) for all large $N$,
$
 (D+1)^{t+2}\le N^{1/10},\quad JtL=o(\sqrt N),\quad
 t\gg L/L_2^{3/2}.                                              \tag{4}
$
Choose $T$ to be the forward shift on sequences, $(T f)(n)=f(n+1)$. For $1\le j\le J$ let
$
 b_j=Q(T)^j\log p(N),\qquad R_j=\exp(b_j)\in\mathbb Q_{>0}.
$
These rationals involve only the partition values in the target window, with negative exponents allowed. No assumption about the distribution of their prime factors is imposed.

## 2. Match each shift power to its leading Laplace term

Use $y=N-1/24$, $\gamma=\pi\sqrt{2/3}$, $\beta=1/\gamma$. The first Rademacher term gives
$
 \log p(n)=g(n-1/24)+O(e^{-c\sqrt n}),\qquad
 g(y)=\gamma\sqrt y-\log y+\log(1-\beta y^{-1/2})-\log(4\sqrt3). \tag{5}
$
This follows from the explicit main term and error of Cilleruelo–Luca (2.4)–(2.5); dividing their absolute error by their main term absorbs the polynomial factor into the exponential. The bound holds uniformly for all sufficiently large $n$. Thus $\|Q\|_1\le D+1$ implies a combined error $O((D+1)^j e^{-c\sqrt N})$ after applying $Q(T)^j$.

Since $Q(1)=0$, all constants in the integral formulas cancel. The elementary integral representations of $\sqrt y,\ \log y$ and the power series for $\log(1-\beta y^{-1/2})$ give
$
 Q(T)^j g(y)=-\int_0^\infty e^{-yu}Q(e^{-u})^j\,W(u)\,du,
 \qquad
 W(u)=\frac{\gamma}{2\sqrt\pi}\,u^{-3/2}-u^{-1}
  +\sum_{m\ge1}\frac{\beta^m u^{m/2-1}}{m\Gamma(m/2)}.           \tag{6}
$
For example, $\sqrt y=(2\sqrt\pi)^{-1}\int_0^\infty(1-e^{-yu})u^{-3/2}du$ and $\log y=\int_0^\infty(e^{-u}-e^{-yu})du/u$. For the last term insert the gamma integral for $y^{-m/2}$; nonnegative termwise integration converges for $y>\beta^2$, then take the finite shifted combination. The resulting (6) is absolutely integrable at zero for $jt\ge1$. The even terms in the displayed series sum to $(e^{\beta^2 u}-1)/(2u)$, and the odd ones are $O(u^{-1/2}e^{2\beta^2u})$ by $\Gamma(k+1/2)\ge\sqrt\pi\,2^{-k}k!$. It follows that $W(u)=\kappa u^{-3/2}(1+O(\sqrt u))$ for $0<u\le1$, $\kappa=\gamma/(2\sqrt\pi)>0$, and $|W(u)|\ll(u^{-3/2}+u^{-1}+u^{-1/2})e^{C u}$ for all $u>0$.

Let $q_h=[v^h]Q(1+v)$, so $q_t$ is a nonzero integer and $|q_h|\le(D+1)D^h$. Write $A=(-1)^t q_t$. For $0<u\le u_0=N^{-1/2}$, the upper nonleading Taylor coefficients after dividing $Q(e^{-u})$ by $(e^{-u}-1)^t$ have absolute sum at most $2(D+1)D^{t+1}u$: use $|e^{-u}-1|\le u$ and $Du_0<1/2$. The same sum relative to $|q_t|$ is no larger, since $|q_t|\ge1$. The factor $(e^{-u}-1)^t/(-u)^t$ differs from 1 by $O(tu)$. By (4), uniformly on this whole interval,
$
 Q(e^{-u})=A u^t(1+O(N^{-2/5})).
$
In particular the sign is fixed there. Raising to powers $j\le J$ preserves relative error $O(JN^{-2/5})=o(1)$. Inserting the small-$u$ form of $W$ makes the part of (6) below $u_0$ equal to
$
 -\kappa A^j \left(\int_0^{u_0}e^{-yu}u^{jt-3/2}\,du\right)(1+o(1)),
$
uniformly in all $j=1,\dots,J$ and in the allowed seeds. No cancellation is used to control this relative error.

For the tail above $u_0$, use $|Q(e^{-u})|\le D+1$, the bound on $W$, and $y-C\ge N/2$: the error is bounded by $(D+1)^J \mathrm{poly}(N)e^{-c'\sqrt N}$. The gamma-model integral divided by its full value has tail fraction at most $2^{jt-1/2}e^{-y u_0/2}$, by retaining one half of the exponential. Its full magnitude after multiplication by $\kappa |A|^j$ is $\gg N^{-Jt}$ for all relevant $j$, since $|A|\ge1$, $y<N$, and $\Gamma(jt-1/2)$ is bounded below on the positive integer $jt$ family. The tail bounds and the Rademacher error in (5) are therefore relatively $o(1)$ by (4). We obtain the uniform nonvanishing asymptotic
$
 b_j=-\kappa A^j\,\frac{\Gamma(jt-1/2)}{y^{jt-1/2}}(1+o(1)).
                                                                    \tag{7}
$
This estimates the actual discrete combinations, not just derivatives of the main term.

In particular, for large $N$, uniformly in $j<J$,
$
 \frac{|b_{j+1}|}{|b_j|}
 \le 2 |A|\left(\frac{(J+1)t}{y}\right)^t\le N^{-3t/4}.             \tag{8}
$
The first inequality uses the exact t-step gamma identity. For the last use $|A|\le(D+1)D^t$, and that $D,J,t$ are polylogarithmic in $N$; thus the log of the remaining factor per unit $t$ is $O(\log\log N)$ while the denominator contributes $-\log N$. Signs may alternate when $A<0$; (8) suffices.

## 3. Packing rational products forces the rank

Let $B=\lfloor N^{t/2}\rfloor$. All $B^J$ rationals
$
 \prod_{j=1}^J R_j^{d_j},\qquad d_j\in\{0,\dots,B-1\},
$
are distinct. If two vectors first differ at index $j_0$, the difference of logarithms has a main term of absolute size at least $|b_{j_0}|$, and the rest is at most $B|b_{j_0}|\rho/(1-\rho)<|b_{j_0}|/2$ with $\rho=N^{-3t/4}$, by (8).

Let $r$ be the multiplicative rank of the window values. Each prime valuation of $p(N+h)$ is $O(\sqrt N)$ for $0\le h\le JD$ by (5). The sum of the absolute exponents of these original partition values in a displayed rational is bounded by $BJ(D+1)^J$; hence every prime-exponent coordinate of the rational is an integer in $[-M,M]$ with $M=C\sqrt N\,BJ(D+1)^J$. All these vectors lie in the rational rank-$r$ span of the original values. Project onto $r$ pivot coordinates injectively on this span (choose a nonzero $r\times r$ minor from a basis matrix). Thus $B^J\le(2M+1)^r$, giving
$
 r\ge \frac{J\log B}{J\log(D+1)+O(\log B+\log N+\log J)}
 \gg \frac{t\log N}{\log(D+1)}
 \gg \frac{(\log N)^2}{(\log\log N)^{5/2}}.
$
The denominator is dominated by $J\log(D+1)$ since $t=O(L/L_2)$ and $J\asymp L^2$. This lower bound on rank is stronger than a bare support-size count. The latter gives the same lower bound for $F(X)$ by putting $N=\lceil X/2\rceil$ for large $X$. Also, if there are at least $r$ different primes in the window's support, the greatest of them is $\gg r\log r$ by the elementary upper bound on $\pi(x)$. This proves (2).

## Prior art and quick falsification checks

- A. Schinzel and E. Wirsing, [*Multiplicative properties of the partition function*](https://link.springer.com/article/10.1007/BF02837831), Proc. Indian Acad. Sci. Math. Sci. 97 (1987), 297–303, directly studied local multiplicative rank by the ordinary partition asymptotic. The official abstract is accessible; the full PDF was not accessible through the publisher or Academy link checked here. The exact earlier global bound $(1-\epsilon)\log X/\log2$ is quoted in (1.1) of Cilleruelo–Luca below. The present theorem improves that quoted **global lower bound**; it makes no exhaustive historical-priority claim or complete comparison with the interval parameters in the 1987 paper.
- J. Cilleruelo and F. Luca, [*On the largest prime factor of the partition function of n*](https://www.impan.pl/shop/en/publication/transaction/download/product/82357), Acta Arith. 156 (2012), 29–38, prove $P^+(p(n))>\log\log n$ on a density-one set, using their (2.4)–(2.5) plus linear forms in logarithms. Their density-one statement is not improved by (2), a statement of a different quantifier. Their paper supplies the precise analytic input (5). K. Ono [Annals 151 (2000), 293–307](https://arxiv.org/pdf/math/0008140) proves every prime appears somewhere, without the interval-rank assertion. No later direct superlogarithmic rank theorem was found in the targeted search.
- P. Borwein, T. Erdélyi, and G. Kós, [*The multiplicity of the zero at 1 of polynomials with constrained coefficients*](https://people.tamu.edu/~terdelyi/papers-online/zeros12_rev.pdf), Theorem 2.1, is used for the upper multiplicity only. The integer pigeonhole construction of the lower multiplicity is included. Taking a single naïve binomial seed $(1-z)^t$ would make $\log\|Q\|_1=t\log2$ and could not give the gain.
- A finite check evaluated exact partition integers for four low-degree seeds $\prod_{h\in H}(1-z^h)$, $H=(1),(1,2),(1,2,3),(1,2,4)$, with powers 1–4 at $N=2000,10000,30000,100000$. All 64 comparisons of the two huge integer products agreed with the sign of (7). At the smallest $N$, the relative magnitude can depart by more than 5%, so these are only sanity checks, not a claimed numeric cutoff.
- Most important checks: (i) the growing seed's first nonzero Taylor coefficient is an integer, and (4) gives a uniform relative bound before raising to power; (ii) the error after shifting (5) cannot be ignored without multiplying by $(D+1)^j$; (iii) digit choices affect exponents by $B$, and that factor really appears in the valuation-box size; (iv) a rank bound comes from injective coordinate projection, not from mistaking bounded-digit dissociation for linear independence.
