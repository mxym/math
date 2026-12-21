# A positive proportion of well-represented sums in every short interval

This strengthens [Theorem 113](ShortGoldbachIntervals.md) by allowing the two relative windows to contain a small mass of primes. Write
$$
 R(n)=\sum_{\substack{p+q=n\\p,q\ \mathrm{odd\ primes}}}\log p\log q
$$
for the full ordered count with logarithmic weights. We use $\mathfrak S$ in the normalization of [Section 3 there](ShortGoldbachIntervals.md#3-a-second-moment-on-a-small-fraction-of-the-window).

**Theorem 114 (conditional).** Assume RH for $\zeta$. Fix $c>0$, let $H=c\log^2 x$, and put
$$
\begin{aligned}
 T&=1/2,\quad W=3/2,\quad V=4/3,\quad\lambda=121/500,\\
 A&=W+\sqrt2\,\lambda,\qquad B=1/2+2(T+\lambda),\\
 d&=\frac{W-\sqrt{V/c}}2-(\sqrt2-1)\lambda,\qquad
 \Delta(c)=\frac{2d^3}{3A(B+d/A)^2}.
\end{aligned}
$$
If $d>0$, then for real $x\to\infty$
$$
  \liminf\frac{1}{xH}\sum_{x<n\le x+H}R(n)\ \ge\ \Delta(c).           \tag{1}
$$
Moreover, with $\mathcal M_2=2\prod_{r>2,\ r\ {\rm prime}}(1+(r-1)^{-3})<2.5$,
$$
 \liminf\frac1H\#\{x<n\le x+H:\ 2\mid n,\
              R(n)\ge\tfrac12\Delta(c)n\mathfrak S(n)\}
       \ \ge\ \frac{\Delta(c)^2}{64\mathcal M_2}.                      \tag{2}
$$
For example $\Delta(.79)>6\cdot10^{-13}$, $\Delta(.8)>7\cdot10^{-9}$, and $\Delta(1)>3.3\cdot10^{-5}$ by substitution. These constants near the threshold are small. The scale in (2) is a fixed positive proportion as $x$ tends to infinity, with $\gg_c n/\log^2 n$ ordered representations per selected even integer.

## 1. Distribution of the mass in a window

Keep the coordinates $u,y,\ell,\nu$ and the notation $D,g,Z_g,\mu,f_\epsilon$ of Theorem 113. For $0<y<x$ let
$$
 F(y)=\frac1{\ell y}\sum_{y<p\le e^\ell y,\ p\ {\rm odd\ prime}}\log p,\qquad
 w_x(t)=\frac1x|\{0<y<x:F(y)>t\}|.
$$
Real set sizes here are Lebesgue measures. For all fixed $t\ge0$ we show
$$
 \liminf w_x(t)\ge\frac12+\frac{d-Bt}{A+t}
      \ \ge\ \frac12+\frac dA-\frac{B+d/A}{A}\,t .                    \tag{3}
$$

Take $E=D\cap\{F\le t\}$, $e=\nu(E)$, $w=1-\rho-e$. Discard the null set of prime endpoints in $E$. Delete every prime that belongs to at least one of these low-mass windows. The deleted primes satisfy
$$
                    m:=\frac1x\sum_{p\ {\rm deleted}}\log p
                                \le 2t(1-\rho+o(1)).                 \tag{4}
$$
To see this choose one witnessing window per deleted prime, a finite family. Use closed intervals with the same endpoints, which are not primes. Remove redundant intervals until none can be omitted without changing the union. No point belongs to three remaining intervals. Otherwise among three with a common point, those reaching furthest left and right cover the third. Each window costs at most $t\ell y/x\le t(e^\ell-1)y/x$, and all lie in $[\rho x,e^\ell x]$. This proves (4).

Use superscripts $+$ and $-$ for retained and deleted primes. With $K(v)=\int_{u\in E}g(v-u)\,du$, the component calculation (10)–(11) of Theorem 113 gives
$$
 \int_{D^{+2}\cap\{f_\epsilon^+>0\}}(\lambda+K)^2\,d\nu
                       \le\lambda^2 w+O(\epsilon)+o(1)                \tag{5}
$$
in the limsup sense. Indeed the components of the retained primes miss $E$, so their union has measure at most $w$ inside $D$. The strip and box estimates do not depend on the deleted set. Also
$$
 \int_{D^{+2}} f_\epsilon^+\,d\nu=1-\rho-m+o(1),\qquad
 \int_{D^{+2}}(f_\epsilon^+)^2\,d\nu\le4(1-\rho)+o(1)
$$
by (6) of Theorem 113. Every deleted atom is in $D^{+1}$. Thus Cauchy–Schwarz as in the proof of (9) there gives
$$
 \int_E Z_g^+\,d\nu
 \le 2\lambda\sqrt{(1-\rho)w}-\lambda(1-\rho-m)+o(1).
$$
The estimate follows by first keeping $\epsilon$ fixed, with an extra $O(\sqrt\epsilon)$ error, then sending it to zero. For deleted primes the plateau of $g$ contributes at most $te$ on $E$, and the two tails contribute at most $Tm$ even when integrated over all starts. Consequently
$$
 \int_E Z_g\,d\nu\le 2\lambda\sqrt{(1-\rho)w}
        -\lambda(1-\rho)+(T+\lambda)m+te+o(1).                         \tag{6}
$$
The mean and variance estimates (2)–(3) of Theorem 113 give the lower bound $eW-\sqrt{V/c}/2+o(1)$ for the same integral. Use (4) and $2\sqrt w\le\sqrt2+\sqrt2(w-1/2)$ in (6). Substitution of $e=1-\rho-w$ gives
$$
 (A+t)(w-1/2)\ge d-Bt-O_{t}(\rho)+o(1).
$$
Since $w_x(t)\ge w$, let $x\to\infty$ then $\rho\downarrow0$. The second inequality of (3) is the tangent bound for the convex function $(d-Bt)/(A+t)$ at zero.

## 2. The reflected product

For $s,t\ge0$ the normalized measure of the event $F(y)>s,\ F(x-y)>t$ is at least $(w_x(s)+w_x(t)-1)_+$. Integrate in both thresholds, use Fatou's lemma and (3), and write $b=(B+d/A)/A$. This gives
$$
 \liminf\frac1x\int_0^x F(y)F(x-y)\,dy
   \ge \int_0^\infty\int_0^\infty(2d/A-b(s+t))_+\,ds\,dt
   =\frac{(2d/A)^3}{6b^2}=2\Delta(c).
$$
A contributing ordered pair $p,q$ has $x<p+q\le e^\ell x$. Its set of starts has length at most $(1-e^{-\ell})\min(p,q)$, and there $y(x-y)\ge e^{-2\ell}pq$. Its coefficient before $\log p\log q$ is at most
$$
 \frac{e^{2\ell}(1-e^{-\ell})}{x\ell^2\max(p,q)}
                       \le \frac{2+o(1)}{xH}
$$
uniformly, including unequal pairs. This proves (1).

## 3. Preventing concentration on a few integers

Uniformly for even $n\to\infty$,
$$
                  R(n)\le(4+o(1))n\mathfrak S(n).                     \tag{7}
$$
Apply the square sieve weight from Section 3 of Theorem 113 to $n-p$ with $p<n$ prime and with moduli coprime to $n$. Now the residue is $n$ in place of $-d$, and the same maximal progression estimate applies. Pairs with $n-p\le z$ cost $O(z\log^2 n)$. The inequality for $G_n(z)$ in that proof holds for arbitrary even $n$, including $n$ with prime divisors larger than $z$.

For $k=1,2$ we have
$$
 \frac1H\sum_{x<n\le x+H}\mathfrak S(n)^k
    \longrightarrow
    2^{k-1}C_2^k
      \prod_{r>2}\left(1+\frac{((r-1)/(r-2))^k-1}{r}\right).
$$
Indeed omit primes $r>(\log x)^2$ in the product over divisors of $n$. Their factor is $1+o(1)$ uniformly by counting prime divisors. Expand the remaining product. The total rounding error after division by $H$ is
$O_k((\log\log x)^k/H)=o(1)$ by Mertens' theorem. The products for $k=1,2$ simplify to $1,\mathcal M_2$ respectively. The bound on $\mathcal M_2$ follows from $2\exp(\sum_{j\ge1}(2j)^{-3})<2.5$.

Even integers below the threshold in (2) contribute at most $(\Delta(c)/2+o(1))xH$. For the remaining set of size $M$, (7) and Cauchy–Schwarz give the upper bound $(4+o(1))x\sqrt{M H\mathcal M_2}$. Comparing with (1) proves (2).

The reflected product may vanish at a prescribed sum even when its integral here is large. The variable sum is the reason (2) is compatible with an isolated exception.
