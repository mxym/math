# A logarithmic lower bound on the number of distinct factorials in a perfect power

**Research note with author checks. Not externally peer reviewed.** If $m=n_1<n_2<\cdots<n_r$ are positive integers, $k\ge2$ is an integer, and
$
S=n_1!+\cdots+n_r!
$
is an exact $k$-th power, then for all sufficiently large $m$,
$
r\gg \log m
\tag{1}
$
with an absolute implied constant, **uniformly in $k$**. The argument does not assume a bound on the largest index or on $r$. This is partial progress toward [Erdős #1108](https://www.erdosproblems.com/1108), not finiteness. In particular it does not say anything about Brocard-type solutions whose smallest index stays fixed, and it does not assert (1) for all powerful values.

## 1. Prior results and interval input

[Brindza–Erdős, *On some Diophantine problems involving powers and factorials*, Theorem 1, pp. 2–3 (1991)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6600AEB6CBA4CE2449231E9796E82BDC/S1446788700033255a.pdf/div-class-title-on-some-diophantine-problems-involving-powers-and-factorials-div.pdf#page=2) exclude powerful sums of any fixed number of distinct factorials if all indices are sufficiently large. Their proof freezes primes with $v_p(m!)=1$ by taking $2p$ in a gap between selected indices; one then compares the product of the frozen primes with a normalized prefix sum. Quantifying the one-layer growth gives an order $\log m/\log\log m$ lower bound on the number of summands, as also reported in the [earlier #1108 working report](https://erdosproblemaday.com/day/1108-factorial-powers-brocard). In contrast, for an exact $k$-th power we can use *all* levels of $v_p(m!)$ not divisible by $k$. This improves the scale to $\log m$, but loses the stronger powerful-value scope of the original fixed-length theorem.

For the only short-interval input put $\theta=21/40$. We use the quantitative lower bound at the end of the proof of [Baker–Harman–Pintz, *The difference between consecutive primes, II*, p. 562](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=31), not merely the existence assertion of their headline Theorem 1. Their displayed lower bound is $\pi(x+x^\theta)-\pi(x)\ge (9/100)x^\theta/\log x$ for all sufficiently large $x$. Thus for $x\to\infty$ and $4x^\theta\le h\le x$,
$
\sum_{x<p\le x+h}\log p\gg h
\tag{2}
$
uniformly. For example divide into $\lfloor h/(2x^\theta)\rfloor$ intervals of length $2x^\theta$; each starts at $u\in[x,2x]$ and contains the complete BHP subinterval $(u,u+u^\theta]$, with its prime log sum $\gg x^\theta$. The number of such full intervals is $\gg h/x^\theta$; endpoints are half-open to avoid double counting. No current-best short-prime-interval claim is needed.

## 2. Frozen valuation levels

Fix a prefix through selected index $m+D=n_i$, and define
$
T_D=\frac{n_1!+\cdots+n_i!}{m!}\in\mathbb Z_{>0}.
$
Suppose every remaining index is at least $m+D+H$, with $H$ a positive integer. Let $j\ge2$ and let $p$ be prime with
$
m+D< j p\le m+D+H,\qquad
p^2>m,\quad p>D+H,\quad k\nmid j-1.
\tag{3}
$
The size of $jp-m$ is at most $D+H<p$, so $(j-1)p<m<jp$. Therefore $v_p(m!)=\lfloor m/p\rfloor=j-1$. Every tail factorial divided by $m!$ is a multiple of $p$ because its product includes the new multiple $jp$. If $p\nmid T_D$, the normalized total is a unit modulo $p$, and $v_p(S)=j-1$, incompatible with a $k$-th power. Thus every such $p$ divides $T_D$. Moreover a given $p>D+H$ cannot occur at two different levels $j$ in one interval of width $H$, because the corresponding multiples are at least $p>H$ apart.

For any prefix with $0\le D\le m^{3/4}$, distinctness of the selected indices gives at most $D+1$ terms, and
$
1\le T_D\le (D+1)(m+D)^D,\qquad
\log T_D\le C_0(D+1)\log m
\tag{4}
$
with an absolute $C_0$. This is uniform even when the total number of selected indices has no fixed bound.

## 3. The harmonic sum over scaled prime intervals

Choose $J=\lfloor m^{1/10}\rfloor$, $B=m^{3/5}$, and a sufficiently large absolute $K$ determined at the end. For a given prefix with $D\le m^{3/4}$ which is followed by another index, put
$
H=\big\lceil \max\{B,K(D+1)\}\big\rceil .
\tag{5}
$
Assume for a contradiction that the next index is at least $m+D+H$. Consider, for every $2\le j\le J$ with $k\nmid j-1$, the primes in
$
\left(\frac{m+D}{j},\frac{m+D+H}{j}\right].
$
Uniformly for these $j$, every such $p\gg m^{9/10}$, and $D+H=O_K(m^{3/4})$, so the two size conditions in (3) hold for all sufficiently large $m$. The beginning $x_j=(m+D)/j$ is comparable to $m/j$, and $h_j=H/j=o(x_j)$. Since $H\ge m^{3/5}$, we have
$
\frac{h_j}{x_j^\theta}\gg
m^{3/5-\theta}j^{\theta-1}
\ge m^{3/5-\theta-(1-\theta)/10}
=m^{11/400}.
$
Thus (2) supplies prime log weight $\gg H/j$ at each level, with one absolute constant independent of $K,k,j$. The actual lower cutoff on $m$ may depend on the fixed absolute $K$; it does not depend on $k$. There is no repeated prime between levels, by (3), so all the weights add. The allowed harmonic mass is uniformly large:
$
\sum_{\substack{2\le j\le J\\k\nmid j-1}}\frac1j
\ge \sum_{j=2}^J\frac1j-\frac1k\sum_{1\le a\le J/k}\frac1a
\ge \tfrac12\log J-O(1)
\gg \log m.
$
The first subtracted term bounds the weights of $j=1+ak$ for $a\ge1$, and $1/k\le1/2$. By §2 the prefix must be divisible by their product, so $\log T_D\ge c_0 H\log m$ for a positive absolute $c_0$. Choose $K>C_0/c_0$ in (5). This contradicts (4). Consequently the next gap at any such prefix satisfies $n_{i+1}-n_i<H$.

## 4. Constant-factor growth and the logarithmic lower bound

Write $D_i=n_i-m$. There must exist an index $i$ with $D_i>m^{3/4}$. Otherwise (4) at $D=D_r$ gives $\log(S/m!)=O(m^{3/4}\log m)=o(m)$. But for every prime $p\in(m/2,m]$ one has $v_p(m!)=1$. If $S$ is a $k$-th power with $k\ge2$, each of these primes must divide $S/m!$. Their log product is $\sim m/2$ by the prime number theorem, a contradiction for large $m$.

Let $s$ be the first index with $D_s>m^{3/4}$. The step bound of §3 applies to all steps leading up to and including this crossing, because the **previous** index satisfies $D_i\le m^{3/4}$. With $E_i=D_i+1$ and $B=m^{3/5}$, it gives
$
E_{i+1}\le (K+1)E_i+B+1 .
$
There is an absolute $A>1$ for which $E_{i+1}+B\le A(E_i+B)$ in this range. Iterating with $E_1=1$ yields $m^{3/4}<E_s\le A^{s-1}(1+B)$. Therefore $r\ge s\ge c\log m$ for an absolute $c>0$ and all sufficiently large $m$. This proof is a multilevel extension of the frozen-prime product argument, not a finiteness argument.

## 5. Supplement: a sub-square-root bound for the first gap at fixed $k$

For each fixed integer $k\ge2$, whenever $r\ge2$ and $m$ is sufficiently large one also has
$
n_2-m\ll_k m^\alpha
\tag{6}
$
for an absolute $\alpha<1/2$. This is a separate refinement of the first gap, not used in (1). Use [Ramachandra, *A Note on Numbers with a Large Prime Factor*, Theorem 1 (1969)](https://doi.org/10.1112/jlms/s2-1.1.303), namely an integer $q\in[x,x+x^\alpha]$ with prime factor $p>x^{15/26}$ for each sufficiently large $x$. The original article was identified but its full text was not accessible here; compare the exact statement cited in [Schlage-Puchta, p. 6 after Lemma 14](https://www.mathematik.uni-rostock.de/storages/uni-rostock/Alle_MNF/Mathematik/Strukturlehrstuehle/Algebra/papers/Elliptic.Carmichael.gesendet.pdf#page=6). Set $x=(m+1)/k$, so $m<kq\le m+O_k(m^\alpha)$. This prime $p\le q<m$ eventually, $p^2>m$, and $p>kq-m$. Writing $j=kq/p\in k\mathbb Z$, we have $v_p(m!)=j-1\not\equiv0\bmod k$, as in (3). If $n_2\ge kq$, all tail factorials add a factor of $p$ while $T_0=1$, a contradiction. Hence (6), with the lower threshold and constant allowed to depend on $k$. The earlier one-layer approach already bounds the first gap from a prime $p$ just above $m/2$; here a large prime divisor of a nearby **multiple of $k$** gives the sub-square-root saving.

## 6. Exact finite checks (not used in the proof)

For $10\le m\le1200$, $D=0,3,6,9$, $H=2,5,\ldots,20$, and $2\le j\le15$, independently enumerated primes in the windows of §2 satisfying $p>D+H,\ p^2>m$, prior to the optional $k$-filter. There were 33,348 window parameters, 155,990 prime-window incidences, and 27,656 parameters with more than one occupied level (up to 12 occupied levels). Exact integer checks confirm no interlevel repeated prime, $v_p(m!)=j-1$, and vanishing modulo $p$ of the normalized tail with indices $m+D+H$ and $m+D+H+1$. The normalized prefixes used indices $m$ and $m+D$ when distinct, and exactly 1,399 of the incidences gave a whole normalized sum divisible by $p$, showing why the proof needs to charge primes to the prefix rather than asserting it is automatically a unit. These tests check only the arithmetic mechanism.
