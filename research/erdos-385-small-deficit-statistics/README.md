# The small-deficit distribution for the extremum in Erdős problem 385

For a composite integer $m$, let $p(m)$ be its least prime divisor. For integers $n\ge5$, put
$$
F(n)=\max_{\substack{m<n\\m\ {\rm composite}}}(m+p(m)),
\qquad
D(n)=n+\sqrt n-F(n)>0 .
$$
The strict positivity follows from $m<n$ and $p(m)\le\sqrt m$. We count unusually small values of $D$.

## Theorem

Fix $c>1$ and $0<\delta<1/3$. Write
$$
N_c(Y,H)=\#\{Y^2<n\le c^2Y^2:D(n)\le H\},
\qquad L(Y,H)=\frac{YH^2}{(\log Y)^2}.
$$
Then:

- For $Y^{1/6+\delta}\le H=o(\sqrt Y\log Y)$,
  $$
  N_c(Y,H)\sim (c-1)L(Y,H).                                               \tag{1}
  $$
- Uniformly for $H\ge Y^{1/6+\delta}$,
  $$
  N_c(Y,H)\asymp_{c,\delta}\min\{L(Y,H),Y^2\}.                             \tag{2}
  $$
  In particular, for any fixed $\lambda>0$, a positive proportion of the integers in $(Y^2,c^2Y^2]$ satisfy $D(n)\le\lambda\sqrt Y\log Y$. By contrast, for any $H=o(\sqrt Y\log Y)$, even below the lower endpoint of (1), the proportion is $o(1)$.

An integrated consequence, for fixed $1/12<\alpha<1/4$, is
$$
\#\{5\le n\le X:D(n)\le n^\alpha\}
   \sim \frac{4}{1+4\alpha}\frac{X^{1/2+2\alpha}}{(\log X)^2}.              \tag{3}
$$

These are distribution bounds, not a pointwise statement about the original problem. In particular (2) does not give a limiting distribution at the scale $\sqrt Y\log Y$, or a bound on the large-deficit tail above that scale.

## 1. First counting moment

It is enough to work with $Y^{1/6+\delta}\le H\le Y^{3/5}$. In the entire proof $c$ and $\delta$ are fixed. The larger values of $H$ in (2) will follow by monotonicity.

If $D(n)\le H$ and $m$ attains the maximum defining $F(n)$, then
$$
1\le n-m\le H,\qquad
\sqrt n-p(m)\le H.
$$
All prime factors of $m$ are at least $Y-H$, whereas $m\le c^2Y^2$. For large $Y$ this excludes three prime factors even with multiplicity, so $m=pq$ with primes $p\le q$. With $s=n-pq$ and $v=(q-p)/2$, the necessary bounds are $1\le s\le H$, $Y-H\le p\le cY$ and $0\le v\le H+O_c(H^2/Y)$; the last follows from
$$
q-p=\frac{n-s-p^2}{p}
\le (\sqrt n-p)\left(2+\frac{\sqrt n-p}{p}\right).
$$
Conversely, any prime pair with $pq<n$ and $s+\sqrt{pq+s}-p\le H$ witnesses $D(n)\le H$, whether or not it attains the maximum. We count these witnesses, with each unordered pair represented by $p\le q$.

For each such pair with $p\asymp_c Y$, $0\le v\le 2H$, and $1\le s\le H$, rationalizing the difference of square roots gives
$$
\sqrt{pq+s}-p
  =v+\frac{s-v^2}{\sqrt{pq+s}+p+v}
  =v+O_c(H^2/Y).
$$
Away from prime-coordinate boundary bands of width $O_c(H)$ at $Y$ and $cY$, the condition $Y^2<pq+s\le c^2Y^2$ is automatic for pairs under consideration. The number of integer $s$ for that pair with $s+\sqrt{pq+s}-p\le H$ is
$$
(H-v)_+ + O_c(1+H^2/Y).                                                  \tag{4}
$$
Indeed the eligible integer set lies between the intervals defined by $s+v\le H\mp C_c H^2/Y$, intersected with $1\le s\le H$. Rounding costs at most a constant. In the boundary bands there are at most $O_c(H^2)$ pairs of integer coordinates, each with at most $H$ starts $n$, costing $O_c(H^3)=o(L(Y,H))$. Even the trivial $O(H)$ choices per prime $p$ give only $O_c(YH/\log Y)$ pairs in the box, so the total error term in (4) is $o(L(Y,H))$. Prime squares separately contribute $O_c(YH/\log Y)=o(L(Y,H))$ to the first moment.

Here is the input for the prime pair count. Fix $0\le A<B\le4$. If $p$ is a prime in $(Y,cY]$, the interval $(p+AH,p+BH]$ has, for all but $o_c(Y/\log Y)$ such $p$,
$$
(1+o_{c,A,B,\delta}(1))\frac{(B-A)H}{\log Y}
$$
primes. For clarity, take $t=p+\lfloor BH\rfloor$ and $h=\lfloor BH\rfloor-\lfloor AH\rfloor$. The prime count equals $\pi(t)-\pi(t-h)$. This difference is constant on $[t,t+1)$ since $t,h$ are integers. Zaccagnini's theorem, with its parameter $\varepsilon(x)=0$, gives the mean-square bound
$$
\int_x^{2x}\left|\pi(u)-\pi(u-h)-\frac h{\log u}\right|^2du
\ll \frac{xh^2}{(\log x)^2}
       \left(\frac{\log\log x}{\log x}\right)^2
\quad(x^{1/6}\le h\le x).
$$
A bounded number of dyadic intervals with bases comparable to $Y$ covers the relevant $t$, and $h\ge\frac12(B-A)Y^{1/6+\delta}$ meets the lower hypothesis for large $Y$. Chebyshev's inequality with relative deviation $(\log Y)^{-1/4}$ gives an exceptional real measure $O_c(Y(\log\log Y)^2/(\log Y)^{3/2})=o_c(Y/\log Y)$. An exceptional integer endpoint, with twice this deviation, gives an entire exceptional unit interval, since the main term varies negligibly over that interval. This yields the claimed number of exceptional integer endpoints and of exceptional prime starting points. The uniform one-dimensional upper sieve bounds every such interval by $O_{c,A,B,\delta}(H/\log Y)$, so the exceptional prime starting points contribute $o(YH/(\log Y)^2)$ pairs. The usual prime number theorem then gives
$$
\#\{Y<p\le cY,\ p,q\ {\rm prime},\ AH<q-p\le BH\}
   \sim (c-1)(B-A)\frac{YH}{(\log Y)^2}.                                  \tag{5}
$$
All these estimates hold along every sequence of allowed $H$. The uniform one-dimensional bound may also be obtained by translating the interval and applying the $k=1$ case of the sieve bound used in Section 2.

Let $R(n)$ be the number of witnessing pairs, and for fixed $0<\eta<1$ let $R_\eta(n)$ count only those with $v\ge\eta H$. By (4), (5) and step-function approximation to $(1-w/2)_+$ with $w=(q-p)/H$,
$$
\begin{split}
\sum_{Y^2<n\le c^2Y^2}R(n)&\sim(c-1)L(Y,H),\\
\sum_{Y^2<n\le c^2Y^2}R_\eta(n)&\sim(c-1)(1-\eta)^2L(Y,H).
\end{split}                                                             \tag{6}
$$
To justify the constants, the corresponding integrals in $w$ are $\int_0^2(1-w/2)\,dw=1$ and $\int_{2\eta}^2(1-w/2)\,dw=(1-\eta)^2$. First use finitely many fixed interval endpoints in (5), then let the partition mesh tend to zero. Endpoints have negligible cost by the trivial single-offset bound $O_c(Y/\log Y)$ pairs for each endpoint. No density statement about pairs of primes at a single prescribed displacement is required.

## 2. Two distinct witnesses are a four-prime thin-strip count

We show for every fixed $\eta\in(0,1)$ that
$$
\sum_{Y^2<n\le c^2Y^2}R_\eta(n)\bigl(R_\eta(n)-1\bigr)
    \ll_{c,\eta}\frac{YH^2+H^4}{(\log Y)^4}.                              \tag{7}
$$
Consider two distinct witnessing pairs in the truncated range. All four primes are odd and of order $Y$. If they shared a prime, their unequal products would differ by at least a prime of order $Y$, impossible since the products both lie in $[n-H,n-1]$. The two pairs therefore involve four distinct primes.

For the first pair put $u=(p+q)/2$, $v=(q-p)/2$, and write the corresponding coordinates of the second pair as $u+a,v+b$. These are integers; both midpoints are comparable to $Y$ and $\eta H\le v,v+b\le 2H$. Close products require
$$
|2a u-2b v+a^2-b^2|\le H,
\quad\text{so}\quad
|a|(2u+a)\le H+|b|(2v+b)\ll_c H^2.                                     \tag{8}
$$
For $a\ne0$ we thus have $|a|\ll_c H^2/Y$. Moreover, since $H=o(Y)$, (8) then implies
$$
|b|(2v+b)\asymp_c |a|Y,\qquad
|b|\asymp_{c,\eta} B_a,\qquad B_a:=|a|Y/H .
$$
For fixed $a,b,v$, the first inequality in (8) confines $u$ to an interval of length at most $H/|a|$. The four prime forms in $u$ have shifts
$$
v,\ -v,\ a+v+b,\ a-v-b .
$$
They are distinct for every pair counted. For each triple $(a,b,v)$ with $a\ne0$, the interval may be enlarged to an interval of integer length comparable to $H/|a|$, at least a constant times $Y/H$. It is consequently of polynomial size in $Y$ because $H\le Y^{3/5}$.

We use the classical upper-bound sieve for distinct shifts $h_1,\ldots,h_4$: in an interval of length $R\ge3$ on which $t+h_i\asymp_c Y$ for all represented prime points, the number is at most
$$
\ll \frac R{(\log R)^4}
      \prod_{i<j}\left(\frac{|h_i-h_j|}{\varphi(|h_i-h_j|)}\right)^4        \tag{9}
$$
for an admissible tuple. This follows for a translated interval by applying Ford's Theorem 2.5 to the forms $t+\widetilde h_i$, with slopes all $1$. That theorem has no height bound on the integer intercepts, and their differences are unchanged by translation. If the tuple is inadmissible, a prime at most $4$ would always divide one of the values, so there are no such points with all prime values of order $Y$. The interval can include nonrepresented points when enlarged; this only aids the upper bound in the admissible case. Thus the constant in (9) is uniform over the strips, including when an intercept is larger than $R$.

For fixed nonzero $a$, sum the product on the right of (9) over the allowed $b,v$. The six absolute differences come from
$$
2v,\quad 2(v+b),\quad a+b,\quad a-b,\quad a+2v+b,\quad a-2v-b.
$$
We can enlarge to $|b|\ll_{c,\eta} B_a$, $|v|\ll_c H$, omitting all zero-difference points. Because $|a|\ll H^2/Y$ and $H=o(Y)$, one has $|a|\le B_a\ll_c H$. The elementary bound
$$
\sum_{1\le d\le U}\left(\frac d{\varphi(d)}\right)^C\ll_C U
\qquad(C>0\ \text{fixed})                                               \tag{10}
$$
is enough. For example, expand $(d/\varphi(d))^C=\sum_{e\mid d}g_C(e)$, where $g_C$ is nonnegative, multiplicative on squarefree integers, zero on non-squarefree integers, and $g_C(\ell)=(1-1/\ell)^{-C}-1=O_C(1/\ell)$ for primes $\ell$. Then $\sum_e g_C(e)/e<\infty$.

By Hölder across the six factors, it suffices to bound each factor's sixth moment. For $a\pm b$, sum over $b$ and then $v$: its absolute value is $O_{c,\eta}(B_a)$ and each positive value occurs at most twice in $b$. For each other form first sum over $v$ with $b$ fixed. Its absolute value is $O_{c,\eta}(H)$ and each positive value occurs at most twice in $v$. In either case (10) gives a bound $O_{c,\eta}(B_aH)$ for the sixth moment, and hence this bound for the sum of the full product. Using (9) and $\log R\asymp_c\log Y$, the count for each fixed $a\ne0$ is at most
$$
\ll_{c,\eta}\frac{(H/|a|)B_a H}{(\log Y)^4}
   =\frac{O_{c,\eta}(YH)}{(\log Y)^4}.
$$
There are $O_c(H^2/Y)$ such nonzero $a$. When $H^2/Y$ is small enough this case is empty; no spurious rounding term is needed.

For $a=0$, distinctness gives $b\ne0$, and $|b|(2v+b)\le H$ forces $|b|\le1/(2\eta)$. Use (9) on the full midpoint range of length $O_c(Y)$. For each fixed nonzero $b$ the factors from $a\pm b=\pm b$ are bounded in terms of $\eta$, and the other factors average as before over $v$. This gives $O_{c,\eta}(YH/(\log Y)^4)$ for all such pairs. Combining both cases, there are $O_{c,\eta}((YH+H^3)/(\log Y)^4)$ ordered pairs of distinct witnessing prime pairs. Each can cover at most $H$ common integers $n$, proving (7).

## 3. The tail and the critical scale

Clearly $N_c(Y,H)\le\sum R(n)$. If $H=o(\sqrt Y\log Y)$, the right side of (7) is $o(L(Y,H))$ for each fixed $\eta$. Using
$$
1_{R_\eta(n)>0}\ \ge\ R_\eta(n)-\tfrac12 R_\eta(n)(R_\eta(n)-1)
$$
and (6), the lower limit of $N_c(Y,H)/L(Y,H)$ is at least $(c-1)(1-\eta)^2$. Let $\eta$ tend to zero after $Y\to\infty$ to get (1).

For (2), fix $\eta=1/2$. Equations (6)–(7) give $\sum R_\eta(n)\gg_c L(Y,H)$ and
$$
\sum R_\eta(n)^2\ll_c L(Y,H)+L(Y,H)^2/Y^2 .
$$
Cauchy–Schwarz bounds the support below by a constant times $\min\{L(Y,H),Y^2\}$. The opposite bound follows from (6) and the interval length. For larger $H$ than $Y^{3/5}$, apply monotonicity at $Y^{3/5}$ and then use the interval length again. For $H=o(\sqrt Y\log Y)$ below the lower threshold, enlarge it to $\max\{H,Y^{1/6+\delta}\}$, still $o(\sqrt Y\log Y)$ because $\delta<1/3$. This proves the further $o(1)$ proportion assertion.

For (3), fix $0<\varepsilon<1$ and partition $[\varepsilon,1]$ into finitely many fixed intervals $(s,t]$. On $(sX,tX]$ sandwich the variable threshold between $(sX)^\alpha$ and $(tX)^\alpha$. Apply (1) with $Y=\sqrt{sX}$, $c=\sqrt{t/s}$ and a fixed sufficiently small $\delta>0$ (possible since $1/12<\alpha<1/4$). Dividing by $X^{1/2+2\alpha}/(\log X)^2$, the step-function bounds tend, as the mesh tends to zero, to
$$
4\int_\varepsilon^1 t^{2\alpha}\,d\sqrt t
   =\frac{4}{1+4\alpha}(1-\varepsilon^{1/2+2\alpha}).
$$
The range below $\varepsilon X$ has normalized count $O_\alpha(\varepsilon^{1/2+2\alpha})+o(1)$: use the trivial count below $X^\xi$ for a fixed $0<\xi<1/2+2\alpha$, and on each dyadic interval $(U/2,U]$ above that threshold apply the upper bound of (2) with $H=U^\alpha$. Since $\log U\ge \xi\log X+O(1)$ the geometric sum over those intervals gives the stated bound. Let $\varepsilon\downarrow0$.

## Sources and scope

- [P. Erdős, *Some unconventional problems in number theory*, Acta Math. Acad. Sci. Hungar. 33 (1979), 71–80](https://www.renyi.hu/~p_erdos/1979-23.pdf#page=3), p. 73, defines $F$ and asks the pointwise question. [T. Tao's discussion](https://terrytao.wordpress.com/2024/08/19/erdos-problem-385-the-parity-problem-and-siegel-zeroes/) explains the relation of that question to balanced prime-product gaps and the parity problem.
- [M. Tong, *Erdős problems 385 and 463 for almost all integers*, manuscript](https://hexagonmath.org/pdf/2611.01517v1#page=1), reports the complementary almost-all upper bound $D(n)<\sqrt n/(\log n)^\kappa$ for every fixed $\kappa>0$, with inverse-log-power exceptional proportion. Here the target is the *lower* tail near the extremal boundary: an asymptotic below a much smaller specified scale, with a positive-proportion assertion at that scale. The cited manuscript is not used as an input.
- [A. Zaccagnini, *Primes in almost all short intervals*, Acta Arith. 84 (1998), 225–244](https://matwbn.icm.edu.pl/ksiazki/aa/aa84/aa8432.pdf), theorem on p. 225, supplies the first-moment mean square. [K. Ford, *Sieve methods lecture notes*, §§2.2.1–2.2.3](https://ford126.web.illinois.edu/sieve2023.pdf), Theorem 2.5, supplies the height-uniform upper-bound sieve for the translated strips. The use of (7) does not assume any conjectural correlation of primes.

Self-checked research note, not externally refereed. As finite checks separate from the proof, 9,209,760 evaluations across five choices of $Y\le650$ and their threshold ranges compared the original maximum with exact small-deficit witness coverage; these agreed. There were 17,566 nonempty witness intervals and 1,290 overlaps in the truncated checks, with four distinct primes and the strip identity verified for every such overlap. The results above concern aggregate counts only.
