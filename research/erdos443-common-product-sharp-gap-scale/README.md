# The sharp maximal common-product count in Erdős–Graham problem 443

**Research note.** The known solution to Erdős–Graham problem 443 gives unbounded intersection sizes and a divisor-function upper bound. Here we determine the sharp leading constant in that upper bound, including when the difference of the two indices is constrained to an arbitrary fixed power scale. This note is not externally refereed.

For $m\geq1$ let
$$
A_m=\{r(m-r):1\leq r\leq\lfloor m/2\rfloor\}.
$$
For $0\leq\theta\leq1$ and $X\geq2$, put
$$
M_\theta(X)=
\max_{\substack{1\leq n<m\leq X\\1\leq m-n\leq m^\theta}}
|A_m\cap A_n|.
$$
All logarithms are natural.

**Theorem.** For every fixed $0\leq\theta\leq1$,
$$
\log M_\theta(X)=\left((1+\theta)\log2+o(1)\right)
                     \frac{\log X}{\log\log X}.
\tag{1}
$$
In particular the unrestricted constant at $\theta=1$ is $2\log2$. For each fixed $0<\theta\leq1$ and $c\in(0,1)$, the lower bound in (1) holds with pairs satisfying $(m-n)/m^\theta\to c$ and $\log m\sim\log X$. For every fixed integer $h\geq1$, the maximum with $m-n=h$ exactly instead has constant $\log 2$.

The construction gives a more precise count on the chosen odd squarefree differences of squares. Let
$$
D_y=\prod_{3\leq p\leq y}p,\qquad s_y=\#\{p:3\leq p\leq y\},\qquad
\sigma_y^2=\frac14\sum_{3\leq p\leq y}(\log p)^2.
$$
For $0<\theta<1$, the selected pairs have $m^2-n^2=D_y$ and $|A_m\cap A_n|\sim 2^{s_y-1}$. For $\theta=1$ and fixed $c\in(0,1)$, they have
$$
|A_m\cap A_n|\sim
\frac{\delta\;2^{s_y}}{\sqrt{2\pi}\,\sigma_y},
\qquad
\delta=\frac12\log\frac{2-c}{c}>0 .
\tag{2}
$$
Here the finer equivalents describe these particular constructions, not a finer global maximal-order theorem.

## 1. Reduction and upper bound

The reduction to a difference of squares is due to [Hegyvári, Theorem 1.1](https://arxiv.org/html/2503.24201v1). We recall it to keep track of the parity and the exact open endpoint. The map $r\mapsto r(m-r)$ is strictly increasing on the displayed index range. A common product from indices $r,s$ gives
$$
(m-2r)^2-(n-2s)^2=m^2-n^2=:D .
$$
Write $U=(m-2r)-(n-2s)$, $V=(m-2r)+(n-2s)$. Then $0<U\leq V$, $UV=D$, and $V-U<2n$. With $u=m-n$ and $v=m+n$, one has $D=uv$. On $U\leq\sqrt D$, the function $D/U-U$ is strictly decreasing and equals $2n$ at $U=u$. Thus $U>u$. The sum condition $U+V<2m$ follows from the same comparison, since $U+D/U$ is decreasing up to $\sqrt D$ and is $2m$ at $u$. This already gives
$$
|A_m\cap A_n|\leq \#\{U\mid D:u<U\leq\sqrt D\}\leq\tau(D).
\tag{3}
$$

If $m,n$ have opposite parity, every pair counted in the middle of (3) yields a common product. Indeed $U,V$ are odd. When $m$ is even and $n$ odd, $D\equiv3\bmod4$, so $U+V\equiv0$ and $V-U\equiv2\bmod4$. When $m$ is odd and $n$ even, $D\equiv1\bmod4$, so $U+V\equiv2$ and $V-U\equiv0\bmod4$. In either case $(U+V)/2$ and $(V-U)/2$ have the parities of $m,n$, respectively. The two strict upper bounds and nonnegativity now give the required integral $r,s$. Hence for the whole opposite-parity case,
$$
|A_m\cap A_n|=\#\{U\mid D:m-n<U\leq\sqrt D\}.
\tag{4}
$$
The excluded boundary $U=m-n$ would give the zero product.

Now $D=(m-n)(m+n)\leq2X^{1+\theta}$. The classical divisor-function upper bound says uniformly for $D\leq T$ that
$$
\log\tau(D)\leq(\log2+o(1))\frac{\log T}{\log\log T}.
$$
For completeness, split the prime factors at $z=\log T/(\log\log T)^3$. The primes at most $z$ contribute at most $z\log(1+\log T/\log2)=o(\log T/\log\log T)$ to $\log\tau(D)$. For the larger primes use $\log(e+1)\leq e\log2$ and $\sum_{p>z}v_p(D)\leq\log T/\log z$. This proves the desired upper bound, including for each fixed gap $h$ where $D\leq2hX$.

## 2. A fixed-width local limit for odd primorials

We use the following local statement at two places. It is an elementary fixed-width version of the short-interval divisor theory; a proof using only the prime number theorem and Fourier inversion is included.

Let $d$ be uniform over the divisors of $D_y$, and put
$$
Z_y=\log d-\tfrac12\log D_y .
$$
For every fixed bounded interval $I$ of positive length,
$$
\lim_{y\to\infty}\sigma_y\,\mathbb P(Z_y\in v_y+I)
=\frac{|I|}{\sqrt{2\pi}},
\qquad\text{whenever } |v_y|=o(\sigma_y).
\tag{5}
$$
The convergence is uniform on any range $|v_y|\leq\eta_y\sigma_y$ with $\eta_y\to0$. Either inclusion convention for the endpoints is allowed.

To prove it, write $\varphi_y(t)=\mathbb E e^{itZ_y}=\prod_{3\leq p\leq y}\cos(t\log p/2)$, since each prime independently occurs with probability $1/2$. The prime number theorem gives $\sigma_y^2\sim y\log y/4$. For example, the primes in $[\epsilon y,y]$ contribute $(1-\epsilon+o(1))y\log y$ to the sum before division by 4, while the prime number theorem bounds the upper sum by $(1+o(1))y\log y$; then let $\epsilon\downarrow0$. The Taylor expansion of $\log\cos$ gives $\varphi_y(w/\sigma_y)\to e^{-w^2/2}$ for fixed real $w$. Indeed the quartic remainder is $O(w^4(\log y)^2/\sigma_y^2)$ for bounded $w$. Also
$$
|\varphi_y(t)|\leq e^{-c_0\sigma_y^2 t^2}\qquad (|t|\leq1/\log y)
\tag{6}
$$
for an absolute $c_0>0$, by the elementary estimate for $\cos$ on $[-1/2,1/2]$.

For any fixed $T\geq1$, there is $c_T>0$ such that
$$
|\varphi_y(t)|\leq
\exp(-c_T y t^2/\log y)
\qquad(1/\log y\leq |t|\leq T).
\tag{7}
$$
Choose $\eta=\min(1/8,1/(8T))$. Use the prime intervals with $\log(y/p)$ in $[0,\eta]$ and in $[3\eta,4\eta]$. Each contains $\gg_T y/\log y$ primes for large $y$ by the prime number theorem. The angles $t\log p/2$ of two primes from different intervals differ in absolute value by between $|t|\eta$ and $2|t|\eta\leq1/4$. The distance of this difference to $\pi\mathbb Z$ is exactly its absolute value. The triangle inequality for distance modulo $\pi$ shows that in at least one of the two intervals, all angles have distance at least $|t|\eta/2$ from $\pi\mathbb Z$: either this is true in the first, or one prime there with smaller distance forces it throughout the second. Apply $|\cos z|\leq\exp(-c_1\operatorname{dist}(z,\pi\mathbb Z)^2)$ and multiply over that interval to get (7).

Use the Fourier transform $\widehat f(t)=\int f(x)e^{-itx}\,dx$. For any continuous integrable $f$ with compactly supported integrable $\widehat f$, Fourier inversion, (6), (7), and dominated convergence show
$$
\sigma_y\,\mathbb E f(Z_y-v_y)
\longrightarrow\frac{\widehat f(0)}{\sqrt{2\pi}}
$$
uniformly for the stated small $v_y$. In fact the part $|t|\geq1/\log y$ inside the fixed support is exponentially small by (7), while on the rest substitute $w=\sigma_y t$. Equation (6) gives a Gaussian majorant there, and $e^{-iwv_y/\sigma_y}\to1$ uniformly for bounded $w$. Taking absolute values also gives a uniform bound for $\sigma_y|\mathbb E f(Z_y-v)|$ over all real $v$.

In particular $f(x)=C(\sin x/x)^4$ has an integrable compactly supported transform and majorizes the indicator of $[-1/2,1/2]$ for a suitable constant $C$. Its Fourier support follows by writing $\sin x/x$ as the Fourier integral of the uniform density on $[-1,1]$. Consequently
$$
\sup_{v\in\mathbb R}\sigma_y\,\mathbb P(Z_y\in v+[-1/2,1/2])=O(1).
\tag{8}
$$
For a smooth compactly supported test function $g$, truncate $\widehat g$ by a smooth cutoff equal to 1 near 0 and supported in a growing bounded interval, obtaining the transform of $g_T$. Since $\widehat g$ is Schwartz, the truncation errors and their second derivatives tend to zero in $L^1$. Fourier inversion then gives $\sup_x(1+x^2)|g_T(x)-g(x)|\to0$. Cover the line by unit intervals and use (8) to see that $\sigma_y|\mathbb E(g_T-g)(Z_y-v)|$ tends to zero as $T\to\infty$, uniformly in $y$ large and in $v$. This extends the preceding limit to $g$. Finally sandwich the indicator of $I$ by nonnegative smooth compactly supported functions with integrals arbitrarily close to $|I|$, and first take $y\to\infty$, then the approximation error to zero. This proves (5) without assuming that the divisor law has a density.

## 3. Choosing the index gap and counting the intersection

Fix $0<\theta<1$ and $0<c<1$. We want a divisor $u$ of $D=D_y$ with
$$
\log u = U_y+o(1),
\qquad
U_y=\frac{\theta}{1+\theta}\log D+\frac{\log c-\theta\log2}{1+\theta}.
\tag{9}
$$
To obtain it, reserve the subproduct $Q=D_{\sqrt y}$ and take a prefix product $R$ of the remaining primes, in their increasing order, with
$$
0\leq U_y-\tfrac12\log Q-\log R<\log y .
$$
Such a prefix exists for all large $y$: $\log Q\sim\sqrt y$ and $U_y\sim \theta y/(1+\theta)$, so the target for $\log R$ is strictly between 0 and the logarithm of the full unreserved product. The next prime step is at most $\log y$. Now $\log y=o(\sigma_{\sqrt y})$, so applying (5) to the reserved product gives, for each fixed $\varepsilon>0$ and all large $y$, a $d\mid Q$ with $|\log d-(U_y-\log R)|<\varepsilon$. Thus the smallest attainable error goes to zero; take $u=Rd$ to obtain (9). This step only uses disjoint sets of primes.

Take $v=D/u$, $m=(u+v)/2$, $n=(v-u)/2$. Both factors are odd, and $u<v$ eventually; hence $m,n$ are positive integers of opposite parity and $m-n=u$. By (9), $u/v\to0$ and
$$
\frac{m-n}{m^\theta}
=(1+o(1))\frac{2^\theta u^{1+\theta}}{D^\theta}\longrightarrow c.
$$
In particular the gap bound holds eventually. Moreover $m/D^{1/(1+\theta)}$ tends to a finite positive constant. By (4) the count is $2^{s_y}$ times $\mathbb P(\log u-\tfrac12\log D<Z_y\leq0)$. The lower endpoint is negative of order $y$, while $\sigma_y^2=O(y\log y)$. Chebyshev's inequality makes the probability below the lower endpoint $o(1)$. The probability of $Z_y\leq0$ is exactly $1/2$, because the involution $d\mapsto D/d$ has no fixed point for the nonsquare $D$. This proves the stated equivalent for $0<\theta<1$.

For $\theta=1$, take $\delta=\tfrac12\log((2-c)/c)>0$. Apply (5) directly to $D_y$ to choose a divisor $u$ with $\log u=\tfrac12\log D-\delta+o(1)$, by the same arbitrary-fixed-width argument. With $v,m,n$ defined as above,
$$
\frac{m-n}{m}=\frac{2}{1+v/u}\longrightarrow c,\qquad
\frac{m}{\sqrt D}\longrightarrow\cosh\delta .
$$
This time (4) counts the interval $(-\delta+o(1),0]$ for $Z_y$. Enclose it between the two fixed intervals $(-\delta+\varepsilon,0]$ and $(-\delta-\varepsilon,0]$. Equation (5), followed by $\varepsilon\downarrow0$, gives (2).

For $\theta=0$, the only permissible gap is 1. Take $u=1$, $v=D_y$, $m=(1+D_y)/2$, $n=(D_y-1)/2$. The count in (4) is exactly $2^{s_y-1}-1$.

To obtain the lower bound for every large $X$, not just along a subsequence, take the last odd primorial $D_y\leq (X/K)^{1+\theta}$ for a fixed $K$ larger than the limiting ratio $m/D_y^{1/(1+\theta)}$. Here $y$ can be its largest prime. The prime number theorem implies $s_y\sim y/\log y$, $\log D_y\sim y$, and the following prime is $(1+o(1))y$. Hence $\log D_y\sim(1+\theta)\log X$, and $m\leq X$ eventually with $\log m\sim\log X$. In each construction the logarithm of the intersection size is $(\log2+o(1))s_y$ (in (2), $\log\sigma_y=O(\log y)=o(s_y)$). This yields the lower bound in (1).

## 4. Prescribing a fixed gap, including even ones

Let $h$ be a fixed positive integer. For odd $h$, choose $u=h,v=D_y$ and take $m=(u+v)/2,n=(v-u)/2$ for large $y$. Equation (4) gives at least $\tau(hD_y)/2-h$ common products: at least half the divisors lie at or below the square root, and at most $h$ of those are eliminated. Here $\tau(hD_y)\geq 2^{s_y}$ regardless of the overlap of the fixed prime factors of $h$ with $D_y$.

For even $h$ put $a=h/2$. Choose $b=D_y$ when $a$ is even, and $b=2D_y$ when $a$ is odd. Then $m=b+a,n=b-a$ are both odd. In the difference-of-squares reduction the factors $U,V$ are even, so write $U=2u',V=2v'$. Now $u'v'=ab$, the smaller factor must exceed $a$, and $u',v'$ must have opposite parity: then $u'+v'$ and $v'-u'$ are odd of the required parity, and the inequalities in §1 again secure the positive indices. Conversely every such opposite-parity pair yields a common product. Write $ab=2^e w$ with $w$ odd and $e\geq1$. There are precisely $\tau(w)$ unordered opposite-parity pairs, as one can specify their odd factor as any divisor of $w$; at most $a$ of them have smaller factor at most $a$. Since $D_y\mid w$, this yields at least $2^{s_y}-a$ common products. Taking the largest $D_y\leq X/K$ for a sufficiently large fixed $K$ works in each fixed-gap construction. Together with the upper bound in §1 this proves the fixed-gap assertion.

## Prior work and verification scope

- Erdős and Graham posed the common-product question in [*Old and New Problems and Results in Combinatorial Number Theory*](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf), 1980, p. 88. [N. Hegyvári, *An elementary question of Erdős and Graham*, arXiv:2503.24201](https://arxiv.org/html/2503.24201v1), Theorem 1.1 and Corollary 1.2, give the factor-pair criterion and the leading global upper bound; Theorem 1.3 constructs infinitely many pairs of any fixed intersection size. The reduction and the global upper constant are not claimed as new here; the increment is the matching lower constant across gap scales, the ability to prescribe the limiting gap ratio, and the two precise lower constructions. The note does not suggest that the previously solved qualitative problem was open.
- [G. Tenenbaum, *Sur un problème extrémal en arithmétique*, Ann. Inst. Fourier 37 (1987), 1–18, Theorem 3](https://doi.org/10.5802/aif.1083), with the [2000 corrigendum](https://doi.org/10.5802/aif.1756), gives a stronger short-interval divisor theory around the center in classical cases. Section 2 is a direct fixed-width argument for the odd primorial case used here, not a claim to replace that theory. The direct literature checks did not find the gap-dependent sharp constant in (1); this is not a priority assertion.
- Separately from the proof, direct computation of $A_m,A_n$ for all $1\leq n<m\leq250$ verified (3) for 31,125 pairs, the exact formula (4) in all 15,625 opposite-parity pairs, and the scaled opposite-parity-factor formula of §4 in all 7,750 pairs with both indices odd. No asymptotic conclusion relies on this check.
