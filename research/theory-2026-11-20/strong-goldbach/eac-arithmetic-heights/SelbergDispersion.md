# A two-sided estimate down to arbitrarily slowly growing powers of the logarithm

Put $L=\log x$, $T=\log L$, $Y=x/H$, $S=\log Y$. The loss of a factor $T$ in the high moment of [Proposition 96](SubpowerDispersion.md) can be avoided. We use a second moment of a **Selberg upper weight**, after taking out the small primes. The same argument works for an arbitrary prescribed exceptional set of quotients. It preserves the small-prime model, which can then be sieved jointly with the conditions defining that set.

## 1. Statement

**Proposition 98.** Fix $A,C>0$ and $0<\theta<1/2$. Take
$$
                 L^{B_*}\le Y\le x^{1/20},\qquad
                 u=\min(S,L^\theta)/T ,
$$
with $B_*$ a sufficiently large constant depending on the fixed data. There is a fixed integer $k\ge1$ such that, outside $O(HL^{-A})$ integers $H<h\le 2H$ with $(h,b)=1$, simultaneously on every interval $I\subset[x/3,2x/3]$ with $|I|\ge xL^{-C}$,
$$
 \sum_{\substack{p\in I,\ p\ {\rm prime}\\p\equiv b\bmod h}}\log p
      =\frac{|I|}{\phi(h)}\left(1+O\left(\frac{(1+\log u)^{k-1}}u\right)\right).
                                                                    \tag{1}
$$
The constants are uniform in $Y$. The cases and inputs are as follows.

* For any fixed nonzero integer $b$ use [Karalis–Cleveland, fixed shift, version 4, Corollary 2.4](https://doi.org/10.5281/zenodo.24925514). This case does not require a zero hypothesis.
* For $x=b=N$ an even Goldbach target use [Karalis–Cleveland, version 4, Corollary 2.8](https://doi.org/10.5281/zenodo.24915629) under the stated Dirichlet zero-free half-plane hypothesis. As in [Section 5 of Proposition 96](SubpowerDispersion.md#5-removing-the-zero-hypothesis-away-from-a-sparse-divisor-list), the conclusion also holds without that hypothesis away from multiples of a sparse list, using their Theorem 16.8(ii).

Thus when $Y=L^{B(x)}$ and $B(x)\to\infty$ arbitrarily slowly, the relative error tends to zero. For fixed $\varepsilon>0$ one can instead choose a sufficiently large **constant** $B$ giving relative error at most $\varepsilon$ for every $L^B\le Y\le x^{1/20}$. The power $A$ in the exceptional count allows restriction to prime moduli. For a constant $B$, (1) alone does not give a vanishing relative error. The case $Y$ bounded is outside the estimate.

## 2. A dispersion bound with an arbitrary set of quotients

Write $s=1$ in the fixed case and $s=-1$ in the reflected case, $v_m=b+s h m$, $\Lambda_*(v)=(\log v)1_{\{v\ {\rm prime}\}}$ for $v>1$, zero otherwise. For fixed $P\ge 50$ let
$$
        w=L^{100P},\qquad D(w)=\prod_{\ell\le w}(1-1/\ell)^{-1},
        \qquad F_w(v)=D(w)1_{P^-(v)>w},
$$
with prime indices in the product. For **any** fixed subset $\mathcal B\subset[1,Y]\cap\mathbb N$ coprime to $b$ element by element and any fixed interval $I\subset[x/3,2x/3]$, we prove, for each $0<\lambda\le1$, that
$$
  \sum_{m\in\mathcal B,\ v_m\in I}\Lambda_*(v_m)
  \ \le\ \left(\frac{4L}{\log H}+o(1)\right)
       \sum_{m\in\mathcal B,\ v_m\in I}F_w(v_m)
                  + O(\lambda Y L^{-2})                            \tag{2}
$$
except on at most
$$
       O\left(H\lambda^{-2} L^4
                    \left(\frac{|\mathcal B| L^{17}}{Y^2}
                                     +L^{-10P}\right)\right)         \tag{3}
$$
integers $h\sim H$. The exceptional set can depend on the subset and the interval. This step is elementary for either shift. The factor $4L/\log H$ is bounded on the stated range.

### 2.1. Choice of the square

Use $R=H^{1/4}\exp(-\sqrt L)$ and the divisor-closed set
$$
           \mathcal D=\{d\le R:\mu^2(d)=1,\ P^-(d)>w\},
$$
including 1. Put
$$
 J=\sum_{d\in\mathcal D}\frac1{\phi(d)},\qquad
 \alpha_d=\frac{\mu(d)d}{\phi(d)J}
       \sum_{\substack{r\le R/d,\ (r,d)=1\\r\in\mathcal D}}\frac1{\phi(r)}
              \quad(d\in\mathcal D).
$$
One has $\alpha_1=1$ and $|\alpha_d|\le1$ by including $r e$ for every $e\mid d$ in $J$. By Möbius inversion,
$$
   \sum_{\substack{d\in\mathcal D\\r\mid d}}\frac{\alpha_d}{d}
        =\frac{\mu(r)}{\phi(r)J}\quad(r\in\mathcal D),\qquad
   \sum_{d,e\in\mathcal D}\frac{\alpha_d\alpha_e}{[d,e]}
        =\sum_{r\in\mathcal D}\phi(r)
                \left(\sum_{r\mid d}\frac{\alpha_d}{d}\right)^2
        =1/J .                                                     \tag{4}
$$
The second identity uses $(d,e)=\sum_{r\mid d,e}\phi(r)$.

We have $D(w)J=\log R+o(L)$. Indeed the coefficients
$1_{P^-(d)>w}\mu^2(d)/\phi(d)$ on the whole half-line are the convolution of $1/d$ with coefficients $a(d)$ of
$$
  \prod_{\ell\le w}(1-\ell^{-1-z})
     \prod_{\ell>w}\left(1+
           \frac{\ell^{-z}-\ell^{-2z}}{\ell(\ell-1)}\right)
                 =\sum_d a(d)d^{-z}.
$$
At $z=0$ the value is $1/D(w)$ and $\sum |a(d)|d^{1/\log w}\ll(\log w)^4$ by Mertens. Summing the harmonic series after convolution gives $J=\log R/D(w)+O((\log w)^5)$, since the omitted tail is bounded by the tilted norm times $R^{-1/\log w}$ and the first absolute log moment by $(\log w)^5$ up to a constant.

Define
$$
         W(v)=F_w(v)\,J\left(\sum_{d\in\mathcal D,\ d\mid v}\alpha_d\right)^2.
$$
For a prime $v\in I$, $W(v)=D(w)J$. Therefore $\Lambda_*(v)\le (4L/\log H+o(1))W(v)$ everywhere on $I$.

### 2.2. The mixed second moment

Let $Z_m(h)=1_I(v_m)(W(v_m)-F_w(v_m))$. We show
$$
 \frac1H\sum_{h\sim H} Z_m(h)^2\ll L^{17},\qquad
 \frac1H\sum_{h\sim H} Z_m(h) Z_n(h)\ll L^{-10P}\quad(m\ne n).       \tag{5}
$$
For the first estimate use $W(v)\ll L\tau(v)^2$, $\tau^4\le\tau_{16}$, and remove a largest factor in an ordered 16-fold factorization. The remaining product $r$ is $\le x^{15/16}$ and coprime to $m$ since $(m,b)=1$. Summing $\tau_{15}(r)(H/r+1)$ costs $O(HL^{15})$ since $H\ge x^{19/20}$.

For $m\ne n$, use either $W$ or $F_w$ at each form. After removing $F_w$ an individual coefficient system $\gamma_d$ is supported on squarefree $d\le R^2$ with $P^-(d)>w$, and satisfies
$$
        \sum_d\gamma_d/d=1,\qquad |\gamma_d|\ll L\,3^{\omega(d)} .
$$
This follows from (4) by grouping the least common multiples, with only $\gamma_1=1$ for $F_w$. Write $\gamma'_e$ for the second system. On the common interval $\mathcal J=\{h\in(H,2H]: v_m,v_n\in I\}$ the mean of the product, divided by $H$, is
$$
 \frac{|\mathcal J|}{H}\,
 D(w)^2\prod_{\ell\le w}(1-\nu_\ell/\ell)
    \sum_{\substack{d,e\\{\rm compatible}}}
           \frac{\gamma_d\gamma'_e}{[d,e]}
                  +O(L^{-20P}),                                   \tag{6}
$$
where $\nu_\ell$ counts roots of $v_m v_n$ as a function of $h$ modulo $\ell$. Compatibility means $(d,m)=(e,n)=1$ and the two divisibilities have a joint solution. The notation $|\mathcal J|$ denotes length.

For the error, impose the small-prime exclusions by the adjacent Bonferroni truncations of orders near $C_P T$ with $C_P$ large. For each compatible pair we count one class modulo $[d,e]$ and the additional root classes at the selected small primes. The error in the product density is smaller than $L^{-30P}$ because $\sum_{\ell\le w}\nu_\ell/\ell\le 2\log\log w+O(1)$, and the next elementary symmetric sum is bounded by the corresponding power divided by the factorial. This is sufficient since
$$
 \sum_{d,e}\frac{|\gamma_d\gamma'_e|}{[d,e]}
    \ll L^2\prod_{\ell\le R^2}(1+15/\ell)\ll L^{17}.
$$
For the rounding errors, the total absolute coefficient mass per side is $\ll R^2 L^3$ by $3^{\omega(d)}\le\tau_3(d)$. After the root-class counts the total divided by $H$ is $\ll D(w)^2 R^4 L^6(2w)^{C_PT+3}/H$, smaller than every negative power of $L$ by the choice of $R$. These estimates also justify using signed coefficients.

The last sum in (6) is $1+O(L^{-20P})$. Start with the product sum using $1/(de)$ and no compatibility restriction. To discard terms with $(d,m)>1$ or $(e,n)>1$ costs $\ll L^{17}\sum_{\ell\mid mn,\ \ell>w}1/\ell\ll L^{18}/w$ by isolating the indicated prime in the Euler product bound. Terms with $(d,e)>1$ cost $O(L^{17}/w)$ in the independent product by $\sum_{\ell>w}1/\ell^2\ll 1/w$. In the compatible sum a common prime must divide $b(m-n)$, by eliminating $h$ from the two congruences. Its total cost using $1/[d,e]$ is $\ll L^{17}\sum_{\ell\mid b(m-n),\ \ell>w}1/\ell\ll L^{18}/w$. This argument uses only that $b(m-n)$ is nonzero and has logarithm of absolute value $O(L)$, and permits $m,n$ to exceed $w$.

The main term of (6) is consequently the same up to $O(L^{-10P})$ in all four choices. Subtraction proves (5). Squaring the sum of $Z_m$ over $\mathcal B$, dividing by $Y^2$ and applying Chebyshev at $\lambda L^{-2}$ gives (2)–(3).

## 3. The part with prescribed prime factors

Choose $P>A+10C+100$. Use the dyadic logarithmic bands of Proposition 96 with
$$
 R_0=\min(S/100,L^\theta/4),\qquad
 J_0=\left\lfloor\log_2(R_0/(b_0 T))\right\rfloor,\qquad
 \lambda_i=2^{i-1}b_0 T\quad (1\le i\le J_0).
$$
They contain the primes $\ell\nmid b$ with $\lambda_i<\log\ell\le2\lambda_i$. Fix $k$ sufficiently large for the bilinear estimate there with $D=P$, then $b_0>200P$ sufficiently large, then $B_*$ so large that $J_0\ge 3k$ and $B_*>1000P+10C$. All three choices are constant in $x$.

Use this selection rule. Choose the first occupied band, skip the next two bands whether occupied or not, then choose the first occupied band remaining, skip two, and so on. Put $U(m)=1$ when this gives at least $k$ selected bands, zero otherwise. With $I$ fixed,
$$
 \sum_{h\sim H,\ (h,b)=1}
    \left|\sum_{m:\ v_m\in I} U(m)
                     (\Lambda_*(v_m)-F_w(v_m))\right|
                              \ll x L^{-P}.                          \tag{7}
$$
We justify the changes to [Proposition 96, Section 1](SubpowerDispersion.md#1-removing-the-typical-part-to-arbitrary-log-accuracy).

* Prescribe just the first $k$ selected indices. Unskipped intervening bands have to be empty. Skipped bands have no condition. At any chosen band with a single selected prime factor removed from $m$, weight by the reciprocal of one plus the number of distinct band primes of the remaining quotient. This gives the same cofactor identity, with at most $J_0^k$ patterns, and the same repeated-prime error. The selected logarithmic parameters increase by factors at least 8.
* Take $\theta_2=\theta$, $\zeta\in(\theta,1)$ fixed and $\theta+\iota<\varrho<1-\theta$. The Type II argument there uses $|c(t)|\le\tau(t)$, the divisor bound in mean square on $b+sah$ with $h$ of length $\asymp x/a$, and the fixed length exponents in the bilinear input. Here $a\le\exp(2R_0)=x^{o(1)}$ for the selected product, and $t=h(m/a)$. None of these estimates needs $Y=x^{o(1)}$. The divisor-square bound on $b+s h m$ holding $m$ fixed uses $x^{3/4}=o(HL^{-F})$ for any fixed $F$. In deleting source prime powers the number of representations of a fixed $v$ is at most $\tau(|v-b|)$, and $v\ne b$. The bounds for $(m,b)>1$ there are unchanged.
* For the Type I dispersion of [Proposition 95, (6)–(7)](LogQuotientLower.md#3-dispersion-of-the-short-sum-in-the-long-variable), we no longer assume $m,n<z=\exp(L^\zeta)$. Each rough divisor on the first form must be coprime to $m$, each on the second to $n$. In the independent main terms the omission of divisors failing these coprimalities costs $\ll L^4\sum_{\ell\mid mn,\ \ell>z}1/\ell$ before small-prime normalizations. For compatible divisors $d,e$ their common part $g=(d,e)>1$ divides $b(m-n)$. Its total contribution for distinct $m,n$, with coefficients $O(L)$ per side, is
$$
 \ll L^4\sum_{\substack{g\mid |b(m-n)|,\ g>1\\P^-(g)>z}}\frac1g
 \ll L^5/z .
$$
The upper bound follows by the geometric products over the prime divisors larger than $z$. For the normalized small-prime factors beyond $w$, the possible exceptional primes divide $bmn(m-n)$ and again cost $O(L/w)$ in reciprocal sum. Thus the CRT comparison remains valid. Even with cutoffs $x^{.06}$ and $x^{.4}$ for the sparse-list variant the rounding is $x^{.92+o(1)}=o(HL^{-F})$. The second moment diagonal $O(L^6/Y)$ suffices by the choice of $B_*$.

This proves (7). In particular its use of the bilinear inputs concerns the marked terms only. No bilinear estimate is being assumed for the other terms.

## 4. A joint sieve in the short variable

Fix $(h,b)=1$, $|I|=\lambda x\ge x L^{-C}/2$, and put $V=|I|/h$. The allowed $m$ form an interval of length $V$ inside $[1,Y]$, with $V\ge Y L^{-C}/4$. At each prime $\ell\le w$ not dividing $h$ the condition $\ell\nmid v_m$ removes one residue of $m$. At a prime dividing $h$ it removes none. The [dimension-one fundamental lemma](https://ford126.web.illinois.edu/sieve2023.pdf#page=38) at level $V^{1/2}$ gives
$$
 \sum_{v_m\in I}F_w(v_m)
            = \frac{|I|}{\phi(h)}
                 \left(1+O(e^{-c_P S/T}+L^{1-100P})\right).           \tag{8}
$$
Indeed $\log V\ge S/2$, the ratio of the log level to $\log w$ is at least $S/(400P T)$, rounding costs $O(V^{1/2}D(w))$, and the omitted large prime divisors of $h$ cost $O(L/w)$. The Mertens dimension bound holds for every subset of the primes. The implied constants are independent of $h$.

For $U(m)=0$ prescribe the at most $k-1$ bands reached by the selection rule. All bands outside these and their at most $2(k-1)$ skipped successors must be empty. Impose just these empty-band constraints and the above small-prime exclusions on $v_m$ together. Each tested band prime forbids the single class $m=0$ modulo that prime, and it exceeds $w$. Hence the joint sieve still has one forbidden class per tested prime. The upper sieve at level $V^{1/2}$ costs a bounded factor on the product and $O(V^{1/2})$ for rounding, since the largest sieving prime is at most $Y^{1/100}$ and $\log V\ge S/2$. By Mertens the extra survival density is
$$
             \ll_k 2^{-J_0}\ll_{b_0} 1/u.
$$
Indeed the bands together cover $b_0 T<\log\ell\le 2^{J_0} b_0 T$ except for primes dividing $b$, whose reciprocal sum there is $O(L^{1-b_0})$. Each removed band costs a bounded factor. There are $O_k((1+J_0)^{k-1})$ choices of indices. Multiplying by $D(w)$ therefore gives
$$
 \sum_{v_m\in I,\ U(m)=0}F_w(v_m)
          \ll \frac{|I|}{\phi(h)}\frac{(1+\log u)^{k-1}}u.            \tag{9}
$$
The rounding is absorbed since $V\ge \exp(S/2)$, $D(w)\ll_P T$ and $u\le S/T$. Keeping the small-prime test inside this sieve avoids a loss of $D(w)$.

## 5. Completion

Apply (2) with $\mathcal B=\{1\le m\le Y:U(m)=0,\ (m,b)=1\}$. Primes from the remaining nonunit $m$ divide $b$ and contribute $O(L^2)$ at most per $h$. Thus (9) also bounds the prime contribution with $U(m)=0$, up to $O(\lambda Y L^{-2})$, off the exceptions in (3). By (7) at most $O(HL^{-P+C+2})$ further moduli have discrepancy larger than $\lambda Y L^{-2}$ on the marked part. Together with (8) this gives (1) at a fixed interval.

Take a grid including both ends of the central third with mesh at most $xL^{-C-4}$ and $O(L^{C+4})$ points. For intervals with grid endpoints and length $\ge xL^{-C}/2$, sum the two exceptional counts using $|\mathcal B|\le Y$ and $Y\ge L^{B_*}$. Their union is $O(HL^{-A})$. For the desired intervals use inner and outer grid intervals and nonnegativity. The relative change of main term is $O(L^{-4})$, absorbed in (1). This proves the proposition.
