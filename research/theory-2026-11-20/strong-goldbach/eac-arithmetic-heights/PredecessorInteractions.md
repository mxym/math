# Resampling factors of a prime predecessor at one Goldbach target

Here the two functions in the final inner product are **actual prime tests**. Their common argument is built from the factors of $p-1$. This allows us to use the shift-one mean square of [Jiang, Lau and Lü, Theorem 4.1, version 2](https://arxiv.org/html/2611.12467v2#S4.SS1) (JLL). We take this preprint theorem as an input. No hypothesis on Dirichlet zeros is used. In contrast with [the comparison at target $2N$](TranslatedDiagonal.md), the dimension of the product space tends to infinity and the weight on the unchanged row can be removed.

Let $N$ be even, $L=\log N$, $I=[N/3,2N/3]$, $\Lambda_*(p)=\log p$ at primes and zero elsewhere, including nonpositive integers. Put
$$
 G(N)=\sum_{p\in I}\Lambda_*(p)\Lambda_*(N-p),\qquad
 C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right),
 \qquad
 \sigma_*(N)=2 C_2\prod_{\ell>2,\ \ell\nmid N-1}
                   \left(1+\frac1{(\ell-1)(\ell-2)}\right).
$$
Products indexed by $\ell$ are over primes. The last product converges absolutely and $2C_2\le \sigma_*(N)\ll 1$. Its local factors come from changing the multipliers. In general it differs from the binary singular series $\mathfrak S(N)$.

**Proposition 93.** There is an absolute integer $k$ such that with $r=\lfloor(\log L)/(100k)\rfloor$ the following assertions hold as $N\to\infty$. The choices of sets, bins and weights are in Section 1. A row is $(\mathbf a,h)$, where $A=\prod_{i=1}^r a_i$ and $h$ is a positive integer. Define
$$
 \begin{split}
    P(\mathbf a,h)&=1_I(Ah+1)\Lambda_*(Ah+1),\\
    Q(\mathbf a,h)&=1_I(N-1-Ah)\Lambda_*(N-1-Ah).
 \end{split}
$$
Use the inner product $\langle F,H\rangle=\sum_{\mathbf a,h} w(h)F(\mathbf a,h)H(\mathbf a,h)$. Write $E_i$ for averaging $a_i$ over its own bin at fixed $h$ and fixed other coordinates. These are commuting orthogonal projections. Put $E_S=\prod_{i\in S}E_i$ and $\Delta=\prod_{i=1}^r(1-E_i)$.

For some absolute $\delta>0$ one has
$$
 \begin{split}
       \langle P,Q\rangle&=G(N)+O(NL^{-\delta}),\\
       \langle P,E_S Q\rangle
          &=m_N |I|\sigma_*(N)+O(NL^{-5})
                \qquad(\varnothing\ne S\subseteq [r]),             \tag{1}\\
       \langle\Delta P,\Delta Q\rangle
          &=G(N)-|I|\sigma_*(N)+O(NL^{-\delta}).
 \end{split}
$$
Here $m_N=1+O(L^{-\delta})$ is independent of $S$. The second line is uniform even in the choice of a single block to resample. In that line the products $B$ used in the second prime test satisfy $|\log(B/A)|\le rL^{-40}$.

For example a target with $G(N)=0$ requires
$$
      \langle\Delta P,\Delta Q\rangle/|I|
                          =-\sigma_*(N)+O(L^{-\delta}).
$$
A uniform lower limit strictly above $-2C_2$ would suffice for prime pairs on all sufficiently large even targets. **This lower bound remains open.** The projections keep the variation within each bin. They involve no primality assumptions on the changed arguments.

More precisely decompose either function into orthogonal terms using
$$
        D_T=\prod_{i\in T}(1-E_i)\prod_{i\notin T}E_i .
$$
The sum of the absolute values of $\langle D_T P,D_T Q\rangle$ over all nonempty proper $T$ is $O(NL^{-4})$. Indeed each such inner product expands into $2^{|T|}$ terms of (1) with cancelling common term. The total cost is at most $3^r$ times the uniform error. The formula for $\Delta=D_{[r]}$ follows by expanding in the same way and keeping the unchanged term. The term $D_\varnothing$ still retains $h$ and all bin labels.

## 1. A product of growing dimension

Take $k$ fixed and sufficiently large for Section 3. For $1\le j\le k$ put
$$
 \alpha_j=.104+.08(j-1)/k,\quad
 u=\log(3/2),\qquad H=\lfloor .02(\log L)/(ku)\rfloor.
$$
In band $j$ use the primes $\ell\nmid N-1$ in the $H$ consecutive subintervals
$$
     L^{\alpha_j} e^{bu}<\log\ell\le L^{\alpha_j} e^{(b+1)u},
                \qquad 0\le b<H .
$$
Write $\mathcal P_j$ for their union, $V_j=\sum_{\ell\in\mathcal P_j}1/\ell$ and $\omega_j(h)=\#\{\ell\in\mathcal P_j:\ell\mid h\}$. Each subinterval has reciprocal mass $u+o(1)$, and $V_j=(.02/k)\log L+O(1)$ by Mertens. Removing primes of $N-1$ costs $O(L\exp(-L^{.104}))$. The bands are disjoint, and any choice of one subinterval per band satisfies [JLL (4.1)](https://arxiv.org/html/2611.12467v2#S4.SS1). In particular the gaps between the exponents are at least $.06/k$.

Each coordinate $a_i$ runs independently over all products of one prime from each of the $k$ bands. Repetitions **between** coordinates are allowed. Within a coordinate the prime choices are determined by the product. Partition the coordinate set by
$$
                       \lfloor L^{40}\log a_i\rfloor.
$$
All averages within a nonempty bin use counting probability. Let $1\le h\le N$ and
$$
           w(h)=\prod_{j=1}^k\frac{\omega_j(h)!}{(\omega_j(h)+r)!},
      \qquad
           C_r=(r!)^{-k},\qquad
           W_r=C_r\sum_{\mathbf a}\frac1A
                =\prod_j\frac{V_j^r}{r!}\le \exp\Big(\sum_jV_j\Big)\ll L^{.02}.
                                                                    \tag{2}
$$
In particular $0<w(h)\le C_r$. Every $A$ is at most $\exp(kr L^{.2})=N^{o(1)}$. For fixed $A$ there are at most $(r!)^k$ ordered rows $\mathbf a$, since the assignments in each band are permutations of the same multiset. These bounds absorb the growing number of coordinates without an implicit constant depending on $r$.

## 2. The unchanged row

Write $v=p-1$. If no prime in the bands divides $v$ twice, a choice $A\mid v$ is an ordered selection of $r$ different primes per band. At $h=v/A$ one has $\omega_j(h)=\omega_j(v)-r$. Thus summing $w(h)$ over the choices gives exactly one when every $\omega_j(v)\ge r$, and zero if any band falls short.

The contribution of band squares is negligible also with multiplicities. For fixed $A$, the count of $h\le N/A$ with $\ell^2\mid Ah$ is at most $(N/A)(\ell^2,A)/\ell^2$. Under the product probability proportional to $1/A$, any given $\ell\in\mathcal P_j$ occurs in a coordinate with probability $1/(\ell V_j)$. A union bound for at least one and at least two occurrences gives
$$
   \mathbb E\frac{(\ell^2,A)}{\ell^2}
       \le \ell^{-2}\left(1+r/V_j+r^2/V_j^2\right).
$$
Multiplying the sum over band primes by $NL^2 W_r$ suffices. This is $O_D(NL^{-D})$ for every fixed $D$, as is the unweighted loss by counting square multiples.

We need a bound on *prime pairs* with a deficient band. For a specified band let $d$ be a squarefree product of $t<r$ of its primes. Count $v$ divisible by $d$, avoiding the other primes of that band, with $v+1$ and $N-1-v$ both prime in $I$. Then
$$
        \#\{v\}\ll \frac{N\mathfrak S(N)}{d L^2}e^{-V_j}.           \tag{3}
$$
Here are details of the sieve. On $v=du$, sieve to $Z=N^{1/J}$ for a large absolute constant $J$, omitting the primes of $d$. The two prime conditions exclude $\nu_\ell=2-1_{\ell\mid N}$ residues. At every remaining prime of this band exclude also $u=0$, distinct from both roots since $\ell\nmid N-1$. All band primes are below $Z$ for large $N$. The product of the local survival fractions is at most a constant times $\mathfrak S(N)L^{-2}\exp(-V_j)$ by Mertens. Indeed the additional factor is $1-1/(\ell-\nu_\ell)$, and the omitted primes of $d$ have reciprocal sum $o(1)$.

For clarity, with $s_\ell$ the number of forbidden residues, the Selberg upper square at level $D=N^{.1}$ bounds the count by
$$
 \frac{N/d}{\sum_{m\le D} \prod_{\ell\mid m} s_\ell/(\ell-s_\ell)}
                  +O(N^{.2+o(1)}),
$$
where $m$ in the denominator runs over squarefree products of sieving primes. This follows by [the quadratic form calculation](CubicEndpoint.md#2-a-short-product-estimate), with density $s_\ell/\ell$ and the rounding cost at a modulus $m$ bounded by $3^{\omega(m)}$. The Selberg coefficients are bounded by $4^{\omega(m)}$ since three roots are used only at large primes. Tilting by $m^{1/\log Z}$ shows that the missing fraction of the Euler product is at most
$\exp(-.1J+3\int_0^1(e^x-1)dx/x+o(1))<1/2$ for $J$ large. The rounding cost is absorbed since $d=N^{o(1)}$, proving (3).

Sum (3) using $\sum_{\omega(d)=t}1/d\le V_j^t/t!$ for the allowed products. For large $N$, $r\le .6 V_j$. The Poisson lower tail
$$
         e^{-V_j}\sum_{t<r}\frac{V_j^t}{t!}
              \le \exp\big(-(1-.6+.6\log .6)V_j\big)
$$
follows by weighting the terms by $.6^{t-.6 V_j}$. Thus the lost weight, including the logs of the two primes, is $O(NL^{-\delta})$ for some $\delta>0$. Here $k$ is fixed and $\mathfrak S(N)\ll\log L$ by Mertens, splitting the primes of $N$ at $L$. This proves the first line of (1).

## 3. A single replacement removes the Type II term

Set $z=\exp(L^{.24})$, $R_z(v)=1_{P^-(v)>z}$, $U=N^{.1}$. For $v\in I$ use Vaughan's identity
$$
 \begin{split}
   R_z(v)\Lambda(v)&=B(v)+R(v),\\
   B(v)&=R_z(v)\left(\sum_{d\mid v,\ d\le U}\mu(d)\log(v/d)
           -\sum_{dj\mid v,\ d,j\le U}\mu(d)\Lambda(j)\right),\\
   R(v)&=R_z(v)\sum_{mn=v,\ m,n>U}
                    \mu(m)c(n), \qquad
                 c(n)=\sum_{j\mid n,\ j>U}\Lambda(j).
 \end{split}                                                        \tag{4}
$$
The difference between the first line and $\Lambda_*(v)$ occurs only at proper powers of primes and costs $N^{1/2+o(1)}$ in any of the inner products with $E_S Q$. Indeed there are only $N^{1/2+o(1)}$ such powers and $C_r$ times the multiplicity of the choices of $\mathbf a$ at fixed $v$ is at most $\tau(v-1)$.

We claim
$$
      \left|\left\langle 1_I(Ah+1)R(Ah+1), E_S Q\right\rangle\right|
                   \ll NL^{-10},\qquad S\ne\varnothing.              \tag{5}
$$
Choose just **one** index $i\in S$, set $a=a_i$ and $t=(A/a)h$. On each bin $\mathcal B$ of $a$, the function $E_S Q$ is independent of the actual $a$ with the other coordinates and $h$ fixed. Its absolute value is at most $L$. For fixed $t$ there are at most $\tau(t)((r-1)!)^k$ ways to choose the other coordinates and $h$. Using (2), the left side of (5) is at most
$$
 L\sum_{\mathcal B}\sum_{t\le N}\tau(t)
       \left|\sum_{a\in\mathcal B}1_I(at+1)R(at+1)\right|.           \tag{6}
$$
There are $O_k(L^{41})$ bins. The prefactor and bin count here are independent in their exponents of the choice of $k$.

We record the application of JLL to (6). Split the $k$ prime bands into their subintervals, at a total cost $H^k=L^{o(1)}$. Use the smooth partition $\eta(a/Y)$ of [JLL Section 2](https://arxiv.org/html/2611.12467v2#S2.SS1), $Y$ dyadic, with $\eta$ supported on $[1,4]$. In $R$ split $m,n$ into dyadic intervals with $m,n>U$, keeping only boxes with product comparable to $N$. On one box and with $a$ ranging over the products of the chosen subintervals, JLL Theorem 4.1 gives
$$
 \sum_{t\ge1}\left|\sum_{mn-1=at}
       \eta(a/Y)\alpha_m\beta_n\right|^2\ll NYL^{-400}              \tag{7}
$$
for $\alpha_m=\mu(m)m^{iv}R_z(m)$ on an interval, $|v|\le L^{500}$, and $\beta_n$ supported on $z$-rough integers with $|\beta_n|\le L^{500}$ on its interval. We use $x=N$, length exponent $.09$, and take $k$ fixed above the threshold in that theorem for these parameters. The product of reciprocal masses suppressed in (7) is bounded. For each $Y$, Cauchy's inequality with $\sum_{t\ll N/Y}\tau(t)^2\ll (N/Y)L^3$ therefore gives an $O(NL^{-198})$ bound before the sharp cuts.

For details of the cuts, put $\varepsilon=L^{-120}$. Smooth the interval of $\log((at+1)/N)$ and each bin of $\log a$ by convolution with a smooth unit-integral kernel supported on $[-\varepsilon,\varepsilon]$. The replacement of $\log a$ in the smooth function by $\log((at+1)/t)$ costs $O(1/(N\varepsilon))$ pointwise on the position support. The two Fourier transforms have $L^1$ norms $O(\log L)$, by the interval transform bound and the decay of the kernel transform. Frequencies outside $[-L^{400},L^{400}]$ contribute $O(L^{-300})$ in $L^1$ by rapid decay. The phases left inside are of the form $(mn)^{iv}t^{iv'}$ times constants of modulus one, with $|v|\le L^{500}$. Thus (7) applies with $\beta_n=n^{iv}R_z(n)c(n)$ restricted to the required interval. The external $t$-phase disappears inside the absolute value.

Here are bounds for the smoothing errors, including the $\tau(t)$ in (6). For $a\asymp Y=N^{o(1)}$ and a $t$-interval of length $\mathcal L\gg\varepsilon N/Y$ in $t\ll N/Y$, one has
$$
         \sum_t \tau(t)\tau(at+1)\ll \mathcal L L^3 .
$$
Indeed $\tau(v)^2\le\tau_4(v)\le4\sum_{d\mid v,\ d\le v^{3/4}}\tau_3(d)$ by removing a largest factor. On the progression $at+1$ each allowed $d$ is coprime to $a$ and costs at most $\mathcal L/d+1$, and the same argument applies to $t$. Apply Cauchy's inequality. For each position boundary take a $t$-interval of length $O(\varepsilon N/Y)$, enlarging it to comparable length if needed. For each bin boundary there are $O(\varepsilon Y+1)$ possible integers $a$ with $Y\gg\exp(L^{.104})$. Since $|R(v)|\le L\tau(v)$, these errors cost $O(\varepsilon NL^4)$ per bin and dyadic multiplier range. The Fourier tails and pointwise log change use the full length bound. Summing the $O(L^3)$ dyadic choices, subinterval choices and bins in (6) proves (5). No estimate with an arbitrary weight depending jointly on the changing $a$ and $t$ was used.

## 4. The quotient weight and estimates for progressions

For a fixed nonempty $S$, sample $\mathbf b$ from $\mathbf a$ by independently resampling the coordinates in $S$ within their bins. Write $b=\prod b_i$ and retain $A=\prod a_i$, so that
$$
        \sum_{\mathbf a}\mathbb E_{\mathbf b\mid\mathbf a} F(\mathbf b)
                              =\sum_{\mathbf b}F(\mathbf b).         \tag{8}
$$
The main term and this marginal identity both matter. A progression estimate with absolute error $O(N L^{-D})$ for each $b$ separately would be too expensive here.

Write $\mathcal P=\bigcup_j\mathcal P_j$. For $t_j$ independent with density $r t_j^{r-1}$ on $(0,1)$, beta integration gives
$$
     w(h)=C_r\,\mathbb E\prod_j(1-t_j)^{\omega_j(h)}
          = C_r\sum_{d\mid h} c_d,\qquad
     c_d=\mathbb E\prod_j(-t_j)^{\omega_j(d)}
$$
on squarefree $d$ supported on $\mathcal P$, with $c_d=0$ otherwise. In particular $|c_d|\le1$. Truncate to $\omega(d)\le J_1=\lceil 200\log L\rceil$. The squared sum of the absolute omitted divisor weights, before multiplying by $C_r$, sums over $h\le X$ to at most
$$
    2^{-2J_1}\sum_{h\le X}9^{\sum_j\omega_j(h)}
       \le X\,2^{-2J_1}\prod_{\ell\in\mathcal P}(1+8/\ell)
       \ll X L^{-270}.
$$
Indeed insert $2^{\omega(d)-J_1}$ for each omitted divisor. In the Type I term, $|B(v)|\le 2L\tau(v)$ and the second prime weight is at most $L$. Cauchy's inequality with the progression divisor bound of Section 3 and (2), using $X=N/A$, absorbs this truncation with error $O(N L^{-100})$. Every retained $d$ satisfies $d\le\exp(J_1 L^{.2})=N^{o(1)}$.

Put $A'=Ad$, $b'=bd$, and on writing $h=du$ put
$$
       v=A'u+1,\quad q=N-1-b'u,\quad D=A(N-1)+b,
       \qquad A' q+b'v=dD.
$$
Let $\mathcal I_{A,b}$ be the interval of $v$ with $v,q\in I$ using this relation. Its length is $|I|+O(rNL^{-40})$. Define for a modulus $m$
$$
  \mathcal E(m)=\max_{y\le N,\ (c,m)=1}
     \left|\sum_{n\le y,\ n\equiv c\bmod m}\Lambda_*(n)-y/\phi(m)\right|.
$$
We claim that, uniformly for the retained $d$,
$$
 \begin{split}
  \sum_{u:\,v,q\in I} B(v)\Lambda_*(q)
   &={|\mathcal I_{A,b}|\over Ad}\,\mathfrak S(D)
    +O_F\left(\frac{N}{Ad}L^{-F}
            +L^2\sum_{e\le N^{.24}}\mathcal E(bd e)\right)            \tag{9}
 \end{split}
$$
for each fixed $F$. Here and below the implicit sufficiently large $N$ may depend on $F$.

For a proof, open the two short divisor sums in (4), retaining a divisor $s$ equal to the first index or the product of both indices. Each $s$ is $z$-rough and $\le N^{.2}$. Its coefficient has magnitude $O(L)$ and total variation $O(L)$ on the interval, by $\sum_{j\mid s}\Lambda(j)=\log s$. To enforce $R_z(v)$, use upper and lower inclusion-exclusion for small-prime divisors $f$ at adjacent orders around $C_F\log L$, separately before subtracting the two nonnegative parts of any signed coefficient. Then $f\le z^{C_F\log L+2}=N^{o(1)}$.

If $(sf,A')>1$ the divisibility $sf\mid v$ is impossible. Otherwise $u$ occupies one class modulo $sf$, so $q$ occupies one class modulo $b'sf$. The latter class is automatically a unit at primes dividing $b'$ by construction. At primes of $sf$ outside $b'$ the class is a unit exactly when they miss $dD$. If it fails, the prime sum is zero since $q>b'sf$. For a unit class the main density in the $v$ variable is $b'/(A'\phi(b'sf))$. Relative to $b'/(A'\phi(b'))$ the small-prime densities for divisibility of $v$ are
$$
      g(\ell)=
       \begin{cases}
           0 & \ell\mid A'dD,\\
           1/\ell & \ell\mid b',\ \ell\nmid A'dD,\\
           1/(\ell-1)&\text{otherwise}.
       \end{cases}
$$
This includes $g(2)=0$. For each $e=sf$ the split into $s,f$ is unique. Partial summation therefore gives the displayed progression error in (9). For the main term the total truncation error on small primes saves any prescribed log power using $\sum_{\ell\le z} g(\ell)\le\log L+O(1)$ and the factorial bound for unordered selections. The remaining absolute harmonic sums cost at most a fixed power of $L$.

For the rough divisor $s$ the density is $1_{(s,dD)=1}/\phi(s)$. Replacing it in the integrated sums by $1/s$ saves arbitrary log powers since $s/\phi(s)=1+O(L/z)$ and $\sum_{\ell\mid dD,\,\ell>z}1/\ell\ll L/z$. The rough sums then combine to give $\prod_{\ell\le z}(1-1/\ell)^{-1}+O_F(L^{-F})$. For detail, write $\nu_z(m)=\mu(m)R_z(m)$. The sums to $U$ of $\nu_z(m)/m$ and $\nu_z(m)\log m/m$ are respectively $O_F(L^{-F})$ and $-\prod_{\ell\le z}(1-1/\ell)^{-1}+O_F(L^{-F})$ as in [the short divisor calculation](TranslatedDiagonal.md#2-type-i-including-non-coprime-multipliers). This also follows by writing $\nu_z=\mu*1_{\{P^+\le z\}}$ with 1 allowed in the smooth factor. On the smooth factor $\le\sqrt U$ apply the classical prime number theorem estimates for $\sum_{n\le y}\mu(n)/n$ and $\sum_{n\le y}\mu(n)\log n/n$ at $y\ge\sqrt U$. The remaining smooth harmonic mass is at most $U^{-1/(2\log z)}\prod_{\ell\le z}(1-\ell^{-1+1/\log z})^{-1}\ll \exp(-cL^{.76})$ by Mertens and partial summation, sufficient even with the log weights.

Multiplying by $(b'/\phi(b'))\prod_{\ell\le z}(1-g(\ell))$ now gives $\mathfrak S(D)$ to arbitrary log accuracy. Outside $A'b'$ the factors are the standard two-root or coincident-root factors. At a prime of $A'b'$ the factor is $(1-1/\ell)^{-2}$ if shared and $(1-1/\ell)^{-1}$ otherwise. All these primes exceed $\exp(L^{.104})$, so even replacing their factors by the ones from $\mathfrak S(D)$ costs less than any prescribed negative power of $L$ in relative terms. The tail above $z$ has relative cost $O(L/z)$. This proves (9).

Finally sum the progression error in (9) with $C_r|c_d|$ and the resampling probabilities. By (8) and the row multiplicity bound of (2), it costs
$$
        \ll L^2 \sum_{m\le N^{.26}}\tau_3(m)\mathcal E(m)
                         \ll_F N L^{-F}.                             \tag{10}
$$
Indeed $bde=m$ and $b,d=N^{o(1)}$. Apply Cauchy's inequality, ordinary Bombieri–Vinogradov and $\mathcal E(m)\ll NL/\phi(m)$ with the divisor harmonic moment. Proper prime powers in Bombieri–Vinogradov have negligible cost at this level. The first error in (9) sums with at most the factor $W_r\prod_{\ell\in\mathcal P}(1+1/\ell)\ll L^{.04}$. Thus one may use large fixed $F$ and also replace $|\mathcal I_{A,b}|$ by $|I|$, since $\mathfrak S(D)\ll\log L$.

## 5. Averaging the changed local factors

Give $\mathbf a$ probability proportional to $1/A$, then resample $\mathbf b$ as above. We show uniformly in nonempty $S$ that
$$
          \mathbb E\,\mathfrak S(A(N-1)+b)
                         =\sigma_*(N)+O(L^{-15}).                    \tag{11}
$$
For odd $c\le L^{100}$ all coordinates are units modulo $c$. Fix a resampled index $i\in S$. Conditional on $\mathbf a$ and the other new coordinates, $c\mid D$ is impossible if $(c,N-1)>1$. Otherwise it asks for one unit class of $b_i\bmod c$.

Here we need uniformity **averaged over bins**, since an individual bin could be nearly empty. For a bin $\mathcal B$ of single-coordinate products let $M_{\mathcal B}$ be its cardinality and $M_{\mathcal B}(x;c)$ the count in a unit class. For each fixed $F$,
$$
 \sum_{\mathcal B:\ M_{\mathcal B}>0}
   \Pr(a_i\in\mathcal B)\max_x
      \left|\frac{M_{\mathcal B}(x;c)}{M_{\mathcal B}}
                       -\frac1{\phi(c)}\right|
                \ll_F L^{-F}.                                        \tag{12}
$$
To prove this, let $Y$ be the lower endpoint of the bin. Its probability is at most $M_{\mathcal B}/(Y\prod_jV_j)$. Fix the other $k-1$ prime choices in $b_i$, of product $t$. The remaining prime ranges over an interval inside its band with endpoints of order $Y/t$, if there is any choice. Siegel–Walfisz bounds the discrepancy in any unit class there by $O_G((Y/t)L^{-G})$ for every fixed $G$, since the log of that scale exceeds a fixed multiple of $L^{.104}$. Omitting the prime divisors of $N-1$ costs at most $O(L)$ per interval, absorbed in the same error. Sum over $t$ using the other reciprocal masses and over $O_k(L^{41})$ bins, taking $G$ sufficiently large. This proves (12), including choices of the class depending on all original coordinates. Hence
$$
          \Pr(c\mid D)=1_{(c,N-1)=1}/\phi(c)+O_F(L^{-F})
                      \qquad(c\le L^{100},\ 2\nmid c).              \tag{13}
$$

For odd squarefree $c$ let $u(c)=\prod_{\ell\mid c}1/(\ell-2)$, and zero otherwise. In $\mathfrak S(D)/(2C_2)=\sum_{c\mid D}u(c)$ discard primes larger than $L^{40}$ at cost $O((\log L)L^{-39})$ since $D\le N^2$. Every remaining divisor $c>L^{40}$ has a divisor $f$ in $(L^{40},L^{80}]$ by taking successive factors. Its contribution, summed over all such $c$, is bounded by
$$
           O(\log L)\sum_{\substack{f\mid D\\L^{40}<f\le L^{80}}}u(f).
$$
Use (13) and $\sum_{f>X}u(f)/\phi(f)\ll X^{-1+o(1)}$ to bound the expectation by $O(L^{-30})$. The same estimates on the terms through $L^{40}$ give (11) by multiplication of the Euler factors. This argument includes the event that a resampled coordinate happens to retain its original value.

## 6. Main term and conclusion

Combining (5), (9)–(11) gives the second line of (1) with
$$
         m_N=W_r\sum_d c_d/d
           =\prod_{j=1}^k
            \frac{V_j^r}{r!}\int_0^1 r t^{r-1}
                      \prod_{\ell\in\mathcal P_j}(1-t/\ell)\,dt .
$$
Here restoring the omitted $d$ costs less than $L^{-50}$ in $m_N$, by inserting $2^{\omega(d)-J_1}$ and using (2). Inside the integral one may replace the product by $e^{-tV_j}$ with relative error $O(\exp(-L^{.104}))$. Each resulting normalized integral is
$$
    \frac{1}{(r-1)!}\int_0^{V_j} x^{r-1}e^{-x}\,dx
                    = 1-e^{-V_j}\sum_{t<r}V_j^t/t!.
$$
Thus $m_N=1+O(L^{-\delta})$ by Section 2. It is important to keep $m_N$ until after the alternating sum, since the elementary Poisson loss by itself need not beat $2^r$. This proves (1).

The unchanged inner product uses equality $p+q=N$. After replacement the identity is $p+q=N+(A-b)h$. The proof computes every nonempty resampling average in (1), but using the result at $b=A$ would remove exactly the averaging variable needed in (6). The full interaction $\Delta$ is a signed correlation of two different functions. Orthogonal projection does not give it a lower bound of zero.
