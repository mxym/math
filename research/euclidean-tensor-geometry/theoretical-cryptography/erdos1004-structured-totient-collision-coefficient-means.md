# Two exact means for the structured totient-collision coefficients

**Research note with author checks. Not externally peer reviewed.** Let $c(h)$ be the nonnegative coefficient in Pollack–Pomerance–Treviño, *Sets of monotonicity for Euler's totient function*, equation (3.2), with $c(h)=0$ for odd $h$. We give exact two-term harmonic and triangular means, and a power-saving linear mean with the essentially sharp error exponent. An application to [Erdős #1004](https://www.erdosproblems.com/1004) is an explicit positive-proportion bound at the previously known endpoint order $(\log x)^2/\log\log x$, not a result above exponent two.

## 1. Background and precise inputs

For $m\ge1$, set $w(m)=\prod_{p\mid m,\ p>2}(p-1)/(p-2)$, and let $\operatorname{rad}(m)$ denote the squarefree kernel. The [Pollack–Pomerance–Treviño paper, equation (3.2) and Theorems 3.1 and 3.3](https://math.dartmouth.edu/~carlp/MonotonePhi.pdf#page=5) gives, for even $h$,
$
c(h)=\sum_{\substack{j\ge1\\\operatorname{rad}(j)=\operatorname{rad}(j+h)}}
\frac{g}{j(j+h)}\,w\!\left(\frac{jh(j+h)}{g^3}\right),
\qquad g=\gcd(j,j+h).
$
The same-radical condition forces $h$ even. The constant bounds the number of Graham–Holt–Pomerance structured collisions; all other collisions have a much smaller uniform bound. This is an upper bound on actual collisions, not a lower bound. A [recent working report for #1004, §2.1](https://www.erdosproblemaday.com/report/1004) already obtains $\sum_{h\le L}c(h)\asymp\log L$ by the same coprime reindexing as below, and its §2.2 already gives a positive proportion of good blocks at the endpoint order. We explicitly credit both. The conclusions below are exact constants, a power-scale mean estimate and an improved explicit positive-proportion constant, not a new log exponent or the first result at this order. The April 29 note on the [problem discussion](https://www.erdosproblems.com/forum/thread/1004) states an almost-all result for $L\log(2L)=o((\log x)^2)$.

## 2. Divisor expansion and convergence

For coprime positive integers $a<b$, put
$
v=b-a,\qquad D=v\operatorname{rad}(ab),\qquad
u=\frac{v\,w(abv)}{ab},\qquad m=\frac uD=\frac{w(abv)}{ab\operatorname{rad}(ab)}.
$
These symbols in a sum over $a,b$ always use that pair. The exact identity is
$
h\,c(h)=\sum_{\substack{a<b,\ (a,b)=1\\D\mid h}}u.
\tag{1}
$
Indeed write $j=ga,\ j+h=gb$; then $h=gv$. The equality of radicals is equivalent to $\operatorname{rad}(ab)\mid g$: since $a,b$ are coprime, every prime in either must be supplied by $g$ on the opposite side. The quotient inside $w$ is $abv$, and $g/(j(j+h))=v/(hab)$. Conversely every pair with $D\mid h$ supplies $g=h/v$ and $j=ga$. The parity is automatic: if both $a,b$ are odd then $v$ is even, and otherwise $\operatorname{rad}(ab)$ is even. This is the same reindexing as the earlier working report, now used to control the full tail rather than just bound the log order.

For every $0\le\sigma<1/2$,
$
\sum_{\substack{a<b\$a,b)=1}}mD^\sigma<\infty.
\tag{2}
$
For each $\epsilon>0$, $w(n)\ll_\epsilon n^\epsilon$: the factor $(p-1)/(p-2)\le p^\epsilon$ for all sufficiently large $p$, and the finitely many remaining factors give a fixed constant. Use $v\le ab$, $\operatorname{rad}(ab)\le ab$, and $\operatorname{rad}(ab)=\operatorname{rad}(a)\operatorname{rad}(b)$ to get
$
mD^\sigma\ll_\epsilon
\frac{(ab)^{-(1-2\sigma-2\epsilon)}}{\operatorname{rad}(a)\operatorname{rad}(b)}.
$
Choose $\epsilon$ so $s=1-2\sigma-2\epsilon>0$. The two independent sums each converge, since
$
S_s=\sum_{n\ge1}\frac{1}{n^s\operatorname{rad}(n)}
=\prod_p\left(1+\frac{1}{p(p^s-1)}\right)<\infty .
$
In particular define absolute constants
$
\mathcal C=\sum_{a<b,(a,b)=1}m>0,\qquad
\mathcal C_0=\sum_{a<b,(a,b)=1}m(\gamma_{\rm E}-\log D),
$
where $\gamma_{\rm E}$ is Euler's constant. Both sums converge absolutely by (2).

## 3. Exact means and sharp scale of the linear-mean loss

For every fixed $0<\sigma<1/2$, as $L\to\infty$,
$
\begin{split}
\sum_{h\le L}h\,c(h)&=\mathcal C L+O_\sigma(L^{1-\sigma}),\\
\sum_{h\le L}c(h)&=\mathcal C\log L+\mathcal C_0+O_\sigma(L^{-\sigma}).
\end{split}
\tag{3}
$
Indeed the first sum equals $\sum u\lfloor L/D\rfloor$, and $0\le L/D-\lfloor L/D\rfloor\le\min(1,L/D)\le(L/D)^{1-\sigma}$; (2) controls the sum of errors. The second sum equals $\sum m H_{\lfloor L/D\rfloor}$, where $H_0=0$. For $D\le L$ the difference between $H_{\lfloor L/D\rfloor}$ and $\log(L/D)+\gamma_{\rm E}$ is $O(D/L)$. For $D>L$ the omitted main term is $O_\sigma((D/L)^\sigma)$. Thus the total error is $O_\sigma(L^{-\sigma}\sum mD^\sigma)$.

The first loss is genuinely at least of square-root order, not just an upper bound from a loose Euler product:
$
\mathcal C L-\sum_{h\le L}h c(h)\gg \sqrt L.
\tag{4}
$
Choose only pairs $a=1,\ b$ squarefree in $[2\sqrt L,3\sqrt L]$. Each has $D=b(b-1)>L$ for large $L$ and $m=w(b(b-1))/b^2\ge1/(9L)$. There are $\gg\sqrt L$ such $b$ by the standard elementary squarefree count (alternatively subtract square multiples using $\sum_{\ell\ge2}\ell^{-2}<1$ and $O(L^{1/4})$ endpoints). For each selected pair the rounding loss is exactly $mL$; all other contributions have the same nonnegative sign. This proves (4). In Dirichlet-series language (1) gives $\sum_h h c(h) h^{-s}=\zeta(s)\sum uD^{-s}$ for $\Re s>1$; (2) shows that the second factor is holomorphic for $\Re s>1/2$. Its nonnegative series diverges at $s=1/2$, already from $a=1,\ b$ squarefree because the summand there is $\gg1/b$. This is a statement about the series abscissa, not a claim of a natural boundary.

For integer $L$, subtracting the two means yields the triangular weighted version
$
\sum_{h<L}(L-h)c(h)
=\mathcal C L\log L+(\mathcal C_0-\mathcal C)L+O_\sigma(L^{1-\sigma}).
\tag{5}
$
There is also an arithmetic-progression version of the first mean. For any fixed $q\ge1$ and residue $r$,
$
\sum_{\substack{h\le L\\h\equiv r\bmod q}}h c(h)
=L\sum_{\substack{a<b,\ (a,b)=1\$D,q)\mid r}}
\frac u{\operatorname{lcm}(D,q)}
+O_\sigma(L^{1-\sigma}).
$
The linear congruences have solutions exactly under the stated divisibility, and an $O(1)$ count error for $D\le L$; for $D>L$ the actual count is zero and the omitted main term at most $L/D$. Summing the same bound used in (3) proves the formula. The error need not depend on $q,r$.

## 4. Explicit positive proportion of pairwise distinct totients

A convenient rigorous upper bound on $\mathcal C$ is $64/3$. For $p\ge7$,
$\log((p-1)/(p-2))\le1/(p-2)\le(\log p)/8$; the last inequality holds at 7 and $(p-2)\log p$ is increasing. The $p=3,5$ factors together are at most $8/3$, so $w(n)\le(8/3)n^{1/8}$. In the sum for $\mathcal C$ use $v\le ab$, then $w(abv)\le(8/3)(ab)^{1/4}$, and obtain
$
\mathcal C\le(4/3)S_{3/4}^2
$
by dropping coprimality and bounding the strict half-plane sum by half the square. In the Euler product, the factors at 2 and 3 are strictly less than $7/4$ and $19/15$, respectively (raise the lower bounds $2^{3/4}>5/3$, $3^{3/4}>9/4$ to the fourth power). The log of the remaining product is at most
$
\frac32\sum_{\substack{m\ge5\\m\ \mathrm{odd}}}m^{-7/4}
\le\frac32\bigl(5^{-7/4}+\tfrac23 5^{-3/4}\bigr)
<\frac{13}{30},
$
because $5^{3/4}>3$ and because a decreasing sum on the odd progression is bounded by its first term and integral. Therefore the product tail is $<30/17$, using $e^v\le(1-v)^{-1}$ for $0<v<1$, and $S_{3/4}<133/34<4$. This gives the stated bound on $\mathcal C$.

Use the convention $C_2$ exactly as in Pollack–Pomerance–Treviño (in particular $C_2\le2$). Take $L=\lfloor \delta(\log x)^2/\log\log x\rfloor$ for any fixed $\delta>0$. A collision at distance $h<L$ can spoil at most $L-h$ blocks starting at integers $n\le x$. The cited Theorem 3.1 bounds the total nonstructured contribution by $O(xL^2/\exp((\log x)^{1/3}+o(1)))=o(x)$; its uniform $h$-range covers all $h<L$. Theorem 3.3 applies to the even structured gaps uniformly, by taking its $\epsilon(X)=1/\sqrt{\log X}$ at $X=x+L$; the odd structured contribution is zero. Using (5), the upper proportion of spoiled starts is therefore
$
\limsup_{x\to\infty}\frac1x\#\{\text{spoiled }n\le x\}
\le 32 C_2\mathcal C\,\delta .
$
Here $X/x\to1$, $\log X/\log x\to1$, and $\log L\sim2\log\log x$, which account for the constant. In particular $\delta=1/3000$ yields a bound $<1/2$ because $32\cdot 2\cdot(64/3)/3000<1/2$. Thus for all sufficiently large $x$, at least $x/2$ starts have all $L$ totients distinct for this explicit $\delta$. This is an improvement of the explicit constant at an earlier order, not a sharp threshold for actual collisions or an upper result.

## 5. Exact finite consistency check

For every $1\le h\le120$, truncate the original sum to $1\le j\le1000$. Compare to the coprime-pair divisor expansion truncated with the counterpart $a h/(b-a)\le1000$. All 120 rational sums agree exactly, comprising 282 contributions in the original indexing. This verifies the placement of $\operatorname{rad}(ab)$, the odd gaps, the $v/h$ factor, and the singular factor, without sampling collisions or making a statement about the true collision asymptotic.
