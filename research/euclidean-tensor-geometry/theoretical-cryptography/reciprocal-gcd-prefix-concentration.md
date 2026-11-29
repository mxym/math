# Reciprocal concentration of normalized linear gcd prefixes

For an integer $N\ge2$, let $\Omega(N)$ count prime factors with multiplicity. Write
$$
G_N(B)=\sum_{1\le x\le B}\gcd(x,N),\qquad Z_N(B)=G_N(B)/B
\quad(B>0),\qquad A_N=G_N(N)/N.
$$
A noninteger endpoint in the sum always means its floor; the denominator of $Z_N$ is the **unrounded** $B$.

**Theorem.** Put $m=\Omega(N)$. Uniformly over all real $B>0$,
$$
\left| \frac{Z_N(B)+Z_N(N/B)}{A_N}-1\right|
\le \min\{1,282/\sqrt m\}.                                          \tag{1}
$$
The $m^{-1/2}$ order is best possible uniformly, even for squarefree integers with arbitrarily large least prime factor, and with $1<B<N$. This is a paired, normalized estimate. It does not give an estimator for an arbitrary single prefix or for the amplitude $A_N$.

## 1. The floor kernel and a short-band lemma

The classical totient identity gives
$$
Z_N(B)=\sum_{d\mid N}\frac{\phi(d)}d K(\log_2 B-\log_2 d),
\qquad K(t)=2^{-t}\lfloor 2^t\rfloor ,
\qquad A_N=\sum_{d\mid N}\frac{\phi(d)}d .                          \tag{2}
$$
Here $0\le K(t)\le \mathbf1_{t\ge0}$, and its deficit for $t\ge0$ is less than $2^{-t}$.

Let $V_i$ independently be uniform on $\{0,\ldots,a_i\}$ for distinct primes $p_i$ and $a_i\ge1$; write $M=\sum a_i$. If $I$ is half open and has length at most $\min_i\log_2 p_i$, then
$$
\Pr\left\{\sum_i V_i\log_2 p_i\in I\right\}
\le w_M:=2^{-M}\binom{M}{\lfloor M/2\rfloor}
\le\sqrt{2/(M+1)}.                                                  \tag{3}
$$
Comparable distinct exponent tuples differ in the displayed logarithm by at least the interval length, so the tuples in the interval are an antichain. The divisor-poset theorem of de Bruijn–van Ebbenhorst Tengbergen–Kruyswijk bounds its size by the middle rank. For completeness, the normalized middle-rank bound follows by centering each $V_i$ and comparing it, on its own parity lattice, to a centered $\mathrm{Bin}(a_i,1/2)$. The binomial is symmetric unimodal, and its mass on any centered interval is at least that of the uniform (average of its largest coefficients). Convolution with any symmetric unimodal lattice law preserves such a comparison: for a centered interval the mass of its translate by $x$ is even and nonincreasing in $|x|$ on the appropriate lattice, as seen by sliding the interval one lattice step. Such tests are nonnegative mixtures of centered-interval indicators. Convolution also preserves symmetric unimodality, by writing one factor as a mixture of uniforms on centered intervals and applying the same sliding argument. Replacing all summands in turn proves the bound using $\mathrm{Bin}(M,1/2)$. Finally $w_{2j}=\prod_{i=1}^j(1-1/(2i))\le (j+1)^{-1/2}$, and $w_{2j+1}\le w_{2j}$.

A useful strengthening concerns **any** collection of these coordinates with total exponent at least $m/2$, where $m\ge1$ is an ambient total. Put
$$
h=\max\{1,\tfrac13\log_2 m\}.
$$
Every half-open log interval of length $h$ then has probability at most $16/\sqrt m$ under the sum of those coordinates. In fact, if the primes $p_i\ge m^{1/3}$ in the collection carry total exponent at least $m/4$, condition on the other terms and apply (3) to them. Otherwise the at most $m^{1/3}$ smaller primes carry at least $m/4$; one of their exponents is at least $m^{2/3}/4$. Condition on all terms except that coordinate and bound the probability by $(h+1)/(1+a_i)$. This is at most $16/\sqrt m$, since $h+1\le 2+(\ln m)/(3\ln 2)\le4m^{1/6}$; the latter follows from $\sup_{y\ge0}ye^{-y/6}=6/e$. A closed interval of length $v\ge0$ is covered by $\lfloor v/h\rfloor+1$ such half-open bins.

## 2. From an exactly reflecting law to the totient-weighted law

Use the full exponent collection of $N=\prod_i p_i^{a_i}$. Let $X=\sum_i V_i\log_2p_i$. The law of $X$ reflects exactly about $\tfrac12\log_2 N$. The normalized weights $\phi(d)/(dA_N)$ in (2) also form a product law. In fact, at coordinate $i$ let $I_i$ be a flag independent of all the $V_i$, with
$$
\Pr(I_i=0)=\frac{1}{(p_i-1)a_i+p_i},
$$
and take all flags independently. The law of $I_i V_i$ assigns unnormalized weights $1$ at $0$ and $1-1/p_i$ at each positive exponent. Thus $Y=\sum_i I_i V_i\log_2p_i$ has exactly the law in (2). Put $D=X-Y$ and $M_*=\sum_i I_i a_i$. Conditionally on the flags, $Y$ and $D$ are independent. Since the $j$-th smallest prime in the collection is at least $j+1$,
$$
\mathbf E(m-M_*)\le\sum_i\frac{1}{p_i-1}\le1+\ln m,
\qquad
\Pr(M_*<m/2)\le 4/\sqrt m.                                         \tag{4}
$$
For the last inequality use Markov and $1+\ln m\le2\sqrt m$.

Set $z=\lceil\log_2(m+1)\rceil$. The product of the primes $u<p\le2u$ for integer $u\ge1$ divides $\binom{2u}{u}\le 2^{2u}$. Summing over dyadic ranges through $2^z$ gives $\sum_{p\le 2^z}\log_2 p/(p-1)\le2z$. There are at most $m$ primes of $N$ above $2^z$; their contribution to the analogous sum is at most $m z/(2^z-1)\le z$, by monotonicity of $\log_2 t/(t-1)$. Therefore
$$
\mathbf ED \le \tfrac12\sum_{p\mid N}\frac{\log_2 p}{p-1}
\le \tfrac32 z\le\tfrac{15}{2}h.                                    \tag{5}
$$
There is no estimation of an unknown prime set here: these are inequalities for the actual law.

For any real $u$, compare the distribution functions $F_Y,F_X$. Condition on the flags and on $D$; on the event $M_*\ge m/2$, apply the short-band bound to the interval in the event $Y\le u<Y+D$. Integrating the bound, and using (4)–(5),
$$
0\le F_Y(u)-F_X(u)\le
16(1+\mathbf ED/h)/\sqrt m+\Pr(M_*<m/2)\le140/\sqrt m.               \tag{6}
$$
For the floor deficit $\eta(u)=F_Y(u)-\mathbf EK(u-Y)$, partition $Y\le u$ into bins where $u-Y\in[jh,(j+1)h)$, for $j=0,1,\ldots$. These bins can be half open on either side; (3) and its proof apply to both conventions. On good flags, use the bound $16/\sqrt m$ in every bin and the kernel deficit bound $2^{-jh}$; bad flags cost at most their probability. Hence
$$
0\le\eta(u)\le \frac{16}{(1-2^{-h})\sqrt m}+\Pr(M_*<m/2)
\le36/\sqrt m.                                                     \tag{7}
$$
Writing $u'=\log_2 N-u$, reflection gives $F_X(u)+F_X(u')=1+\Pr(X=u)$ with $\Pr(X=u)\le\sqrt{2/(m+1)}$ by (3). By (2) the numerator in (1) divided by $A_N$ is $F_Y(u)+F_Y(u')-\eta(u)-\eta(u')$. Equations (6)–(7) give the advertised upper and lower deviations. The bound by $1$ follows because each normalized term is in $[0,1]$.

## 3. Sharpness without small primes

Fix an integer $r\ge1$ and let $D_r=1+1/(100r)$. There are arbitrarily large $x$ with at least $2r$ primes in $[x,D_rx)$: otherwise the geometric bins with this ratio would bound the sum of the reciprocals of all primes. Choose $N$ as the product of $2r$ of these primes. Its $\binom{2r}{r}$ divisors made from $r$ primes lie between $x^r$ and $e^{1/100}x^r$. Take noninteger rational $B$ in $[(7/4)x^r,(9/5)x^r]$; all those divisors have $5/3<B/d<2$. For any divisor $d$, because $B$ is not an integer, exactly one of $K(\log_2(B/d))$, $K(\log_2(d/B))$ can be nonzero and their sum is at most $1$; for the specified middle rank the deficit is at least $2/5$.

Dropping the weights (which are at most $1$) and reindexing the second sum in (2) by $d\mapsto N/d$, we get
$$
Z_N(B)+Z_N(N/B)\le\tau(N)(1-\tfrac25 w_{2r}),
\qquad A_N\ge\tau(N)(1-2r/x).
$$
Take $x$ so large that $2r/x\le w_{2r}/5$. The ratio in (1) is then at most $1-w_{2r}/5$. Here $w_{2r}\ge1/(2\sqrt r)$ follows from $w_2=1/2$ and successive ratios $(2r+1)/(2r+2)\ge\sqrt{r/(r+1)}$. This is a uniform-order lower bound at $m=2r$.

## 4. Scope and bit cost

* The theorem does not assume squarefreeness, roughness, or the ability to list a middle divisor. On a **certified** lower bound $e\le\Omega(N)$, the output $1$ is an additive $\varepsilon$-estimate for the normalized reciprocal sum whenever $e\varepsilon^2\ge282^2$. In particular the maximal perfect-power exponent $e$ is available from $N$ in deterministic polynomial bit time by exact integer-root tests for exponents $1,\ldots,\lfloor\log_2N\rfloor$. The rational inequality uses polynomial bit time in the input lengths. This tests a sufficient condition, not arbitrary large $\Omega$. It often gives no nontrivial certificate.
* At the exact central endpoint one obtains $2G_N(\lfloor\sqrt N\rfloor)/(\sqrt N A_N)=1+O(\Omega(N)^{-1/2})$. At general $B$ the estimate only controls the sum of the two normalized prefixes, not their allocation. No sum over divisors is evaluated by the estimate, and the unnormalized amplitude $A_N$ is not computed. Thus this does not close the arbitrary single-prefix or general factorization problem.

## Sources and checks

The complete-period identity is the classical Pillai gcd sum; see [Tóth, *A Survey of Gcd-Sum Functions*, §1, equations (1)–(3)](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/JIS/VOL13/Toth/toth10.pdf). The antichain result is [de Bruijn, van Ebbenhorst Tengbergen and Kruyswijk (1951), Theorem 1](https://pure.tue.nl/ws/portalfiles/portal/4373475/597494.pdf). Middle-rank concentration also has a classical antecedent in [Anderson, *On Primitive Sequences* (1967)](https://doi.org/10.1112/jlms/s1-42.1.137), cited and applied in his [companion paper](https://doi.org/10.1016/S0021-9800(67)80015-2). The quantitative claim here is about the reflected **floor kernel with totient weights**, using the independent coordinate-zeroing law and the wider short-band estimate, not a claim to have introduced divisor antichains. For example, [Bordellès, *An Asymptotic Formula for Short Sums of Gcd-Sum Functions*, Theorem 1](https://www.maths.tcd.ie/EMIS/journals/JIS/VOL15/Bordelles/bordelles11.pdf) averages complete gcd sums over varying moduli, rather than taking two cutoffs at the same modulus. A limited prior-art search did not establish priority for the exact reflected estimate.

Exact finite checks compared normalized middle ranks in 9,330 product-of-chains boxes, the two orientations of the floor identity at 12,099 rational cutoffs, and the one-coordinate coupling in 245 cases. These are arithmetic controls, not the proof.
