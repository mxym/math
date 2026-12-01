# Sharp metric peak envelopes for pair correlations of primes and semiprimes

Research note with a written proof and author checks. This version has not received independent whole-proof review or external peer review. Write $\log_j$ for j-fold iterated natural logs (arguments sufficiently large) and $\|t\|$ for distance to the nearest integer.

## Result

For $A=\{n:\Omega(n)=2\}$ (multiplicities included) put $N=|A\cap[1,X]|$ and
$
P_X(\alpha;s)=\frac1N\#\{(m,n)\in(A\cap[1,X])^2: m\ne n,\ \|\alpha(m-n)\|\le s/N\}.
$
For Lebesgue-almost every $\alpha$, simultaneously for all $s>0$ and real $b$,
$
\limsup_{X\to\infty}
\frac{P_X(\alpha;s)}{\log_2 X\,(\log_3 X)^b}
=
\begin{cases}
+\infty & (b\le1/2),\\
0 & (b>1/2).
\end{cases}                                                   \tag{1}
$
The same statement for the primes holds with $(\log_2 X)^{1/2}$ instead of $\log_2 X$ in the denominator. These are unweighted rotations on the circle at the usual microscopic scale; no claim about nearest-neighbor laws, other subsequences, or pointwise all irrational $\alpha$.

More generally the proof gives the metric integral test in §3. The divergence side uses only density. The main new step is the convergence side: a uniformly weighted upper sieve is combined with a shortest-vector lattice argument preserving the divisor bias of the shortest denominator, rather than taking the maximum singular factor over all differences.

## 1. A uniform difference bound

For $h\ge1$, set $W(h)=\prod_{\ell\mid h,\ \ell>2}(1+2/\ell)$, with $\ell$ prime. For the primes ($a=0$) or the ordinary semiprimes ($a=1$),
$
N\sim X(\log_2 X)^a/\log X,\quad
r_X(h):=\#\{m,n\in A\cap[1,X]:n-m=h\}
\ll X\frac{(\log_2 X)^{2a}}{(\log X)^2}W(h)
\quad(1\le h\le X).                                           \tag{2}
$
The count for primes is PNT. For semiprimes count by the least factor $p\le\sqrt X$:
$\sum_{p\le\sqrt X}(\pi(X/p)-\pi(p)+1)$.
PNT uniformly for $X/p\ge\sqrt X$ and Mertens for primes give the main term: replacing $1/\log(X/p)$ by $1/\log X$ costs $O(X/\log X)$ by $\sum_{p\le\sqrt X}(\log p)/p\ll\log X$, and subtracting $\sum_{p\le\sqrt X}(\pi(p)-1)\ll X/\log^2 X$ is harmless.

Here is a uniform elementary upper sieve sufficient for (2). If two nonconstant integer affine forms in $t$ have $\nu(\ell)$ forbidden residue classes (roots of their product) at each odd prime, $0\le\nu(\ell)\le2$ with $\nu(\ell)=2$ off the divisors of some nonzero integer $D$, then the count in an interval of length $T$ avoiding odd primes up to $z$ is
$
\ll \frac{T}{\log^2 z}W(|D|)+z^6.                             \tag{3}
$
In uses where either form is required to be prime, its possible value at most $z$ adds $O(z)$ points. For (3) apply the elementary Selberg square on squarefree $d\le z$ using the odd primes with $\nu(\ell)>0$. Put $g(\ell)=\nu(\ell)/\ell$, $H(\ell)=(1-g(\ell))/g(\ell)$, multiplicatively for squarefree integers on this support, $G=\sum_{d\le z}H(d)^{-1}$. The square $(\sum_{d\mid L_1(t)L_2(t)}\lambda_d)^2$ dominates the sieve indicator when $\lambda_1=1$; interval counting has main $T\sum \lambda_d\lambda_e g([d,e])$ and error $\sum|\lambda_d\lambda_e|\nu([d,e])$. The main quadratic form equals $\sum_k H(k)(\sum_{k\mid d}\lambda_d g(d))^2$, by expanding $1/g((d,e))$. Assign the inner sum $\mu(k)/(H(k)G)$ and invert; $\lambda_1=1$, the main form is $1/G$, and $|\lambda_d|\le\prod_{\ell\mid d}(1-g(\ell))^{-1}\le d$ by squarefree inversion. Since $\nu([d,e])\le[d,e]\le z^2$, the error is $O(z^6)$. To lower bound $G$, restrict to $d$ built from odd primes $\ell\le z^\eta$ not dividing $D$, with weight $2^{\omega(d)}/d\le H(d)^{-1}$. In the normalized Euler product model the independent inclusion probabilities are $2/(\ell+2)$, so $\mathbb E\log d\le2\sum_{\ell\le z^\eta}(\log\ell)/\ell\ll\eta\log z$. For fixed small $\eta>0$, at least half the mass has $d\le z$ by Markov. The Euler product and Mertens then give $G\gg\log^2 z/W(|D|)$.

For primes apply (3) to $t,t-h$, $D=h$, $z=X^{1/100}$. For semiprimes call their least prime small if at most $X^{1/8}$, otherwise rough; rough integers have no prime divisor up to $z$. If both are rough use the same two forms. If exactly one least prime is small $p$, the small-side number is $pt$, with $t$ prime; sieve $t,pt\pm h$ in an interval of length at most $X/p+1$, with $D=ph$. The case $p\mid h$ is impossible because the other side would be divisible by $p$; otherwise no odd prime is identically forbidden. Summing the main terms over $p$ costs $\ll\log_2 X$. If both least primes are small and equal to $p$, then $p\mid h$ is necessary, and the forms are $t,t-h/p$ in length $X/p+1$, with $W(h/p)\le W(h)$. Its harmonic sum is again at most $O(\log_2 X)$. Finally, for distinct small primes $p,r$, the numbers are $n=n_0+pr t,\ m=n-h$, where $p\mid n_0,\ r\mid n_0-h$; the quotient forms have slopes $r,p$ and determinant $-h$. If $p\mid h$, then $m/r$ must be the prime $p$, so at most one pair for this choice of $p,r$; likewise for $r\mid h$. Otherwise neither quotient is identically zero at any odd prime, and outside $prh$ the roots are distinct. Now (3) with $D=prh$ applies in length $X/(pr)+1$. The factors of $W(D)$ at $p,r$ cost at most an absolute constant. Summing the main terms costs $\ll(\log_2 X)^2$. All local errors and the additive 1 in interval lengths are $O(X^{1/4}(z^6+z+1))=o(X/\log^2 X)$. This proves (2) for each nonzero shift without any assumption on simultaneous prime counts.

## 2. Weighted lattice count

Let $\delta=N/X,\ \varepsilon=s/N$, fixed $s>0$, and take
$
\Lambda=\{(h/X,(h\alpha-k)/\varepsilon):(h,k)\in\mathbb Z^2\}.
$
Its covolume is $D=1/(X\varepsilon)=\delta/s$. Let the shortest nonzero Euclidean vector $v_1$ have length $\lambda$, and choose the sign so that its integer first coordinate is $q>0$. For sufficiently large $X$ this is possible: Minkowski gives $\lambda\ll\sqrt D=o(1)$, while a nonzero vector with $h=0$ has length at least $1/\varepsilon$; also $q\le \lambda X<X$. The original vector $(q,k)$ is primitive since a nontrivial multiple cannot be shortest. Extend it to a unimodular integer basis $(q,k),(r,l)$, so $(q,r)=1$. Subtract multiples of $v_1$ from the second lattice vector to give it a parallel component of absolute size at most $\lambda/2$ and perpendicular component of size $D/\lambda$.

Each point of the lattice in the square $[-1,1]^2$ has basis coordinates $i,j$ with $|i|\le M=C/\lambda,\ |j|\le T=C\lambda/D$, for a fixed absolute $C$. In fact the perpendicular coordinate bounds $j$, and projecting onto $v_1$ gives $|i|\le\sqrt2/\lambda+|j|/2$; using $\lambda^2\ll D$ gives the assertion. This description works also when $T<1$ (only $j=0$). Its corresponding integer difference is $h=qi+rj$.

For $0<|h|\le X$ we can bound $W(|h|)\ll W_y(h)=\prod_{\ell\mid h,\ 2<\ell\le y}(1+2/\ell)$ with $y=\log X$: at most $\log X/\log y$ prime divisors exceed $y$, contributing $O(\log X/(y\log y))$ to the logarithm of the product. For upper bounds extend $W_y$ to every integer including zero by the finite divisor expansion
$
W_y(h)=\sum_{\substack{u\mid P_y\\u\mid h}}\frac{2^{\omega(u)}}{u},\qquad
P_y=\prod_{2<\ell\le y}\ell.
$
Fix $u\mid P_y$, $g=(u,q)$. The congruence $u\mid qi+rj$ requires $g\mid j$ because $(q,r)=1$; for each such $j$, $i$ is in one class modulo $u/g$. The number within the rectangle is thus at most $(2T/g+1)(2Mg/u+1)$. Summing this bound with the Euler weights gives
$
\begin{split}
\sum_{\substack{(h/X,(h\alpha-k)/\varepsilon)\in[-1,1]^2\\h\ne0}} W(|h|)
&\ll MT + M W(q)+(1+T)(\log y)^2\\
&\ll D^{-1}+\lambda^{-1}W(q).                              \tag{4}
\end{split}
$
The first line uses $\prod_\ell(1+2/\ell^2)<\infty$ for $MT$, $\sum_{u\mid P_y}2^{\omega(u)}g/u^2\ll W(q)$ for $M$, and Mertens for the remaining two terms (use $1/g\le1$). The second line uses $MT=C^2/D$ and $M\gg D^{-1/2}\gg_s\sqrt{\log X/(\log_2 X)^a}$, so $(\log y)^2=o(M)$. Bounding every lattice point by just $\max W$ would lose a full power of iterated logarithms in the metric limit.

From (2) and (4), for either set (or any set satisfying (2) with a fixed constant in its density asymptotic),
$
P_X(\alpha;s)\ll_s 1+\delta W(q)/\lambda,\qquad
q\le X\lambda,\qquad \|q\alpha\|\le \varepsilon\lambda .        \tag{5}
$
To see the normalization, $r_X(h)/N\ll\delta W(h)$; for $\varepsilon<1/2$ a qualifying difference has exactly one admissible $k$, and the positive and negative differences count ordered pairs. Rational $\alpha$ is permitted in (4) and (5), but not in the almost-everywhere conclusion.

## 3. Integral criterion and the sharp logarithms

Suppose $A$ is a fixed set of integers with $N\sim cX(\log_2 X)^a/\log X$, $c>0,a\ge0$ fixed, and the difference upper bound (2). Let $F(u)>0$ eventually continuously differentiable and $F(u)\to\infty$; assume $0\le(\log F)'(u)\ll 1/u$ and $D_F(u)=u^a/F(u)^2$ is eventually nonincreasing. For each such fixed $F$, for almost every $\alpha$ and every fixed $s>0$ simultaneously,
$
\limsup_{X\to\infty}\frac{P_X(\alpha;s)}{F(\log_2 X)}
= \begin{cases}
0 & \text{if }\int^\infty D_F(u)\,du<\infty,\\
+\infty & \text{if }\int^\infty D_F(u)\,du=\infty.
\end{cases}                                                   \tag{6}
$

For convergence, fix $\rho,s>0$. If $P_X\ge \rho F(\log_2 X)$, then (5), for large $X$, gives $\lambda\ll_{\rho,s}\delta W(q)/F(\log_2 X)$. It follows that $1/X\ll \delta W(q)/(qF(\log_2 X))$ and $\|q\alpha\|\ll W(q)/(XF(\log_2 X))$. Combine these and use $q\le X$, $D_F$ nonincreasing:
$
\|q\alpha\|\ll_{\rho,s} \frac{W(q)^2 D_F(\log_2 X)}{q\log X}
\le C_{\rho,s}\frac{W(q)^2 D_F(\log_2 q)}{q\log q}              \tag{7}
$
for sufficiently large $q$. The positive multiplicative weight has bounded mean:
$\sum_{q\le Y}W(q)^2\ll Y$, by expanding into divisor weights with prime coefficient $4/\ell+4/\ell^2$, and summing the convergent product $\prod_{\ell>2}(1+4/\ell^2+4/\ell^3)$. Therefore the sum of the right hand sides in (7) converges, by partial summation for the decreasing function $D_F(\log_2 t)/(t\log t)$, whose integral is the one in (6). Each event has measure at most twice the right hand side; the first Borel–Cantelli lemma gives only finitely many $q$ for almost every $\alpha$. A fixed finite set of denominators cannot support events for unbounded $X$, since the prior bound $O(W(q)/(XF(\log_2 X)))$ tends to zero and every $\|q\alpha\|>0$ for irrational $\alpha$. This proves the vanishing result by a countable family of $\rho$.

For divergence, no difference bound is needed. Fix any $B>0$, and define
$
X(q)=Bq\log q\, F(\log_2 q)/(\log_2 q)^a .
$
Here $F$ is at most a fixed power of $u$ by the logarithmic derivative hypothesis; thus $\log X(q)\sim\log q$, $\log_2 X(q)-\log_2 q=o(1)$, and $F(\log_2 X(q))\sim F(\log_2 q)$. The density asymptotic gives $N(X(q))\sim cBqF(\log_2 q)$. The decreasing approximation function
$
\psi(q)=\frac{s}{2cB^2}\frac{D_F(\log_2 q)}{q\log q}
$
has divergent sum, so Khintchine's divergence theorem gives $\|q\alpha\|<\psi(q)$ for infinitely many $q$, almost surely. For sufficiently large such $q$, $\psi(q)<s q/(X(q)N(X(q)))$. Hence every distinct pair congruent modulo $q$ qualifies: if $h=j q$, then $\|h\alpha\|\le |j|\|q\alpha\|$ and $|j|\le X(q)/q$. With $N_r$ points in residue class $r$, Cauchy gives $\sum_r N_r(N_r-1)\ge N^2/q-N$, so $P_{X(q)}\ge N/q-1$, and the normalized limsup is at least $cB$. Countably many increasing $B$ prove infinity. Rational positive $s$ and monotonicity in $s$ suffice for simultaneity across all positive $s$.

Taking $F(u)=u^{(a+1)/2}(\log u)^b$, the integral becomes $\int^\infty du/(u(\log u)^{2b})$, with endpoint $b=1/2$ divergent. A countable intersection at that endpoint and at rational $b>1/2$, followed by monotonicity of the normalizations for large $u$, gives (1) and its prime analogue with a single full-measure set. As an optional pointwise check, for a fixed badly approximable $\alpha$, $\lambda^2\ge q\|q\alpha\|/(X\varepsilon)\gg_\alpha D$, so (5) gives $P_X=O_{\alpha,s}(1)$ since $W(q)\ll(\log_2 X)^2$ by the same truncation as in (4). This is a bound only, not a Poissonian limit.

## Closest prior work and falsification checks

- Walker, [*The primes are not metric Poissonian*](https://arxiv.org/pdf/1702.07365), Mathematika 64 (2018), 230–236, Thm. 3 and Prop. 6, proved the qualitative almost-everywhere negative prime result using metric approximation and a binary Goldbach exceptional set. That qualitative claim is not new. The lower envelope here only needs the occupied-residue count and density; the matching almost-everywhere upper envelope is the added assertion.
- Bloom–Chow–Gafni–Walker [arXiv:1709.02634](https://arxiv.org/abs/1709.02634) and Aistleitner–Lachmann–Technau–Zafeiropoulos [arXiv:1802.02659](https://arxiv.org/abs/1802.02659) study a different question, the energy criterion for existence of the Poissonian limit. A negative answer for a universal energy-based Khintchine threshold does not conflict with (6), which assumes a pointwise shifted-count majorant and concerns growth of peaks.
- Weiß, [*Remarks on the pair correlation statistic of Kronecker sequences and lattice point counting*](https://link.springer.com/article/10.1007/s13366-023-00691-1), §2, already formulates the unweighted count as a lattice problem. Chow [arXiv:1703.07016](https://arxiv.org/abs/1703.07016) and Chow–Technau [arXiv:1810.04558](https://arxiv.org/abs/1810.04558) develop lattice/GAP Bohr-set structure in multiplicative approximation; no novelty is claimed for reducing a planar lattice basis itself. Targeted searches did not find an earlier prime or semiprime peak integral test with this arithmetic weight. Khintchine's classical divergence theorem is [Math. Ann. 92 (1924), 115–125](https://doi.org/10.1007/BF01448437); (3) rederives the standard Selberg quadratic argument to show precisely the uniform error used here.
- Key counterchecks: for a rank-one resonance the $MW(q)$ term cannot simply be dropped; at rational $\alpha$, the fixed-denominator escape argument explicitly fails; for $p\ne r$ with $p\mid h$, treating the second quotient as an ordinary form yields an identically forbidden prime, hence the separate finite-error removal; a supremum of $W(h)$ instead of the divisor expansion does not prove the critical exponent.
