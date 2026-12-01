# Consecutive pairwise-coprime divisors from separated arithmetic layers

For integers $r\ge2$ and $n\ge1$, let $f_r(n)$ count the starting indices of runs of $r$ **consecutive terms in the increasing list of all divisors of $n$** that are pairwise coprime. A run is counted once by its starting index, including when it belongs to a longer run. Put
$$
G_r(b,k)=\max_{\substack{n=(p_1\cdots p_k)^{b-1}\\p_1,\ldots,p_k\ {\rm distinct\ primes}}} f_r(n),
\qquad
M_{r,b}(X)=\max_{\substack{n\le X\\n=s^{b-1},\;s\ {\rm squarefree}}}f_r(n)
$$
for integers $b\ge2$. The first maximum exists because the counts are integers in $[0,b^k]$.

## Results

1. For any $b\ge2$, $k\ge r$, and $m=\lfloor k/r\rfloor-1$,
   $$
   G_r(b,k)\ \ge\
       \max_L [z^L](1+z+\cdots+z^{b-1})^m
       \ \ge\ \frac{b^m}{m(b-1)+1}.                                      \tag{1}
   $$
   In particular the squarefree $r$-run maximum is at least $2^{k/r}/O_r(k)$.
2. For arbitrary $n$, write $w_p=v_p(n)+1$ for $p\mid n$. Then
   $$
   f_r(n)\le r\,\tau(n)^{1/r}\prod_{p\mid n}(2-1/w_p).                    \tag{2}
   $$
   Consequently, for fixed $r$, along **every** joint sequence $b,k\to\infty$,
   $$
   \frac{\log G_r(b,k)}{k\log b}\longrightarrow \frac1r .                \tag{3}
   $$
   This is an extremal exponent in the deep prime-power regime, not an assertion about individual integers, or a matching exponent for any fixed $b$.
3. For every fixed $r\ge2$ and fixed $b\ge2$,
   $$
   \liminf_{X\to\infty}\frac{\log M_{r,b}(X)}{\sqrt{\log X}}
   \ \ge\
   \sqrt{\frac{19\log b}{20r(b-1)}} .                                    \tag{4}
   $$
   In particular for squarefree integers the constant in this lower bound is
   $\sqrt{19\log 2/(20r)}$. This gives an $\exp(c_r\sqrt{\log X})$ lower bound for fixed $r\ge3$, with no proposed matching upper bound in $X$. All logarithms are natural.

## 1. Encoded layers with exactly one point per group

Start with $k_0=r(m+1)$ coordinates: $r$ disjoint groups of $m$ digit coordinates and $r$ further marker coordinates, all distinct. Use exponent variables $0\le d_{i,j},a_i\le b-1$ ($1\le i\le r$, $0\le j<m$). Fix $0\le L\le m(b-1)$, and associate to the exponents the nonnegative integer coordinates
$$
s_0=\sum_i a_i,\qquad
s_i=\sum_{j=0}^{m-1}d_{i,j}+L\sum_{\ell\ne i}a_\ell\quad(1\le i\le r),\qquad
u=\sum_{i,j}d_{i,j}b^j .
$$
For a given digit vector $c=(c_0,\ldots,c_{m-1})$ with $\sum_jc_j=L$, consider the score vector
$$
(s_0,s_1,\ldots,s_r,u)=(1,L,\ldots,L,U(c)),\qquad U(c)=\sum_j c_jb^j .     \tag{5}
$$
Exactly $r$ exponent vectors have this score. In fact $s_0=1$ selects a unique marker $a_i=1$, with all other markers zero. For $\ell\ne i$ the marker already fills $s_\ell=L$, forcing every digit in group $\ell$ to vanish. The remaining group must have digits $c$, by uniqueness of the base-$b$ representation of $U(c)$ in $m$ digits (and these digits already sum to $L$). Conversely each marker and its own copy of $c$ gives a point of the fiber. Thus the $r$ points have disjoint supports, including when $L=0$ or $m=0$. They all have total exponent sum $L+1$. Different $c$ give different fibers.

Convert vector scores to a single integer score, with no carries between coordinates, by taking
$$
D=1+r(m+1)(b-1)^2,\quad Q=1+r(b^m-1),\quad
A=Q\sum_{i=0}^{r}s_iD^i+u .
$$
For all allowed exponents, $s_i<D$ and $u<Q$. For example for $i>0$,
$s_i\le m(b-1)+(r-1)m(b-1)^2<D$; the bound for $s_0$ is immediate. Hence equality of $A$ is equivalent to equality of the entire vector. The integer score is linear in the exponent variables. Its coefficient in coordinate $h$ is a positive integer $A_h$ (markers contribute to $s_0$, and each digit contributes to its group's $s_i$). Put $W=\max_h A_h$. Since each singleton coefficient is a score with no carries, $W<QD^{r+1}$; also $W\ge Q$. For fixed $r,b$,
$$
\log W=m\log b+O_{r,b}(\log(m+2)).                                       \tag{6}
$$

To make the weights nearly equal, let $K=k_0(b-1)$ and set
$$
\alpha_h=1+\frac{A_h}{2KW}.
$$
If an exponent vector $e$ has total exponent sum $v$, its normalized score is
$$
\sum_h e_h\alpha_h=v+\frac{A(e)}{2KW}\in[v,v+1/2].
$$
Different values of $v$ have intervals separated by at least $1/2$. Within a single $v$, distinct integer scores differ by at least $1/(2KW)$. Since every point of (5) has the same $v=L+1$, the addition of the common $1$ preserves exactly the $r$ points in each of those fibers. These fibers remain consecutive blocks after any perturbation of each $\alpha_h$ by less than $1/(8K^2W)$: each vector's total score moves by less than $1/(8KW)$, so different initial scores cannot cross or interleave. The order inside each of the selected fibers is immaterial.

Realize these weights by distinct primes with $\log p_h/T$ close to $\alpha_h$. For fixed $r,b,m$, this is possible just by choosing sufficiently large $T$ and putting $p_h$ in $[\exp(T\alpha_h),2\exp(T\alpha_h)]$. The prime number theorem gives at least $k_0$ primes in each interval for large $T$, so distinct choices can be made even if intervals overlap. The individual error in normalized log is at most $\log 2/T$. Unique factorization ensures distinct divisor values. For $n=\prod_h p_h^{b-1}$, each of the marked fibers therefore contributes one run to $f_r(n)$. Taking the most populated digit sum $L$ and averaging over its $m(b-1)+1$ possible values gives the lower bound. For $k>k_0$, append the remaining distinct primes all greater than the old $n$, with the same exponent $b-1$. The old full divisor list remains an initial segment, so no marked run breaks. This proves (1).

## 2. Missing-prime weights

For a divisor $d$ of $n$, let $F(d)=\prod_{p\mid n,\;p\nmid d}w_p$. In a pairwise-coprime run $d_1,\ldots,d_r$ each prime misses at least $r-1$ members, so
$$
\prod_{j=1}^r F(d_j)\ge\tau(n)^{r-1}.
$$
At least one member has $F(d_j)\ge \tau(n)^{(r-1)/r}$. A fixed divisor can occupy any given position in at most one run, and thus be in at most $r$ counted runs. Direct multiplication over prime-power exponents gives
$$
\sum_{d\mid n}F(d)=\prod_{p\mid n}(w_p+w_p-1).
$$
Bounding the number of large values by this sum divided by the threshold proves (2). For the homogeneous family, (2) gives
$$
\frac{\log G_r(b,k)}{k\log b}\le\frac1r+\frac{\log(2-1/b)}{\log b}
                                       +\frac{\log r}{k\log b}.
$$
In the other direction (1) gives $m/k$ minus at most
$\log(m(b-1)+1)/(k\log b)=O_r(\log(k+1)/k)$, uniformly over $b\ge2$. This proves (3). More generally (2) applies to arbitrary exponent profiles, and with $b=\min_{p\mid n}w_p$ it gives
$$
\frac{\log(1+f_r(n))}{\log\tau(n)}
\le \frac1r+\frac{\log2}{\log b}+\frac{\log(r+1)}{\log\tau(n)}
\qquad(n>1).
$$

## 3. Simultaneous choice of primes at a bounded height

Fix $r,b$ in what follows, with $m\to\infty$. Write $\theta=1/20+\varepsilon$ for a fixed sufficiently small $\varepsilon>0$. The theorem on p. 21 of Jia's paper cited below says that among integers $v\in(Y,2Y)$, except for $O_{\varepsilon,B}(Y/(\log Y)^B)$ exceptions, there are $\gg v^\theta/\log v$ primes in $(v,v+v^\theta]$. Here $B$ can be fixed sufficiently large; use $B>2$. The exact numerical constant in Jia's lower bound is not required. The same conclusion, with a possibly smaller absolute density factor, for **real** $x$ in a dyadic range follows by taking $v=\lfloor x\rfloor$. For noninteger $x$ the smallest possible prime that is strictly greater than $v$ is at least $v+1>x$; also $v+v^\theta\le x+x^\theta$. The bad real set is covered by unit intervals from the exceptional integers and at most two extra intervals for the endpoints. Thus its measure is $O_{\varepsilon,B}(Y/(\log Y)^B)$.

Set
$$
T_0=\frac{\log W+4\log(2K)}{1-\theta}.
$$
Take a common parameter $T$ in $[T_0,T_0+1]$. For coordinate $h$, the potential prime start $x_h=\exp(T\alpha_h)$ runs over
$[Y_h,e^{\alpha_h}Y_h]$, where $Y_h=e^{T_0\alpha_h}$. Since $1\le\alpha_h\le1+1/(2K)$, only a fixed number of dyadic intervals is needed to cover this range. Pulling the exceptional real set back via $dT=dx_h/(\alpha_h x_h)$ bounds the exceptional measure in $T$ by $O_{\varepsilon,B}(T_0^{-B})$, uniformly in $h$. By (6), $T_0\asymp_{r,b,\theta} m$ and $k_0=O_r(m)$, so the union over all coordinates has measure $o(1)$. Choose $T$ outside it. Each good interval contains $\gg_\varepsilon x_h^\theta/\log x_h>k_0$ primes for large $m$, so select distinct $p_h\in(x_h,x_h+x_h^\theta]$ successively. No independence of the intervals is assumed.

The individual weight error is
$$
0<\frac{\log p_h}{T}-\alpha_h
 \le \frac{x_h^{-(1-\theta)}}{T}
 \le \frac{e^{-(1-\theta)T_0}}{T_0}
 =\frac{1}{W(2K)^4 T_0}<\frac{1}{8K^2W}
$$
for large $m$. This realizes the very same fibers from Section 1, now with controlled logarithmic height. In fact $\alpha_h\le1+1/(2K)$ implies
$$
\log n
  =(b-1)\sum_{h=1}^{k_0}\log p_h
  \le\frac{r(b-1)\log b}{1-\theta}m^2+O_{r,b,\theta}(m\log(m+2)),
\qquad
\log f_r(n)\ge m\log b-\log(m(b-1)+1).
$$
For any fixed constant $C>r(b-1)\log b/(1-\theta)$, choose
$m=\lfloor\sqrt{\log X/C}\rfloor$. For all sufficiently large $X$ the resulting $n$ fits below $X$. Thus the liminf in (4) is at least $\log b/\sqrt C$. Let $C$ decrease to the displayed threshold, and then let fixed $\varepsilon$ decrease to zero. This proves (4) on all large $X$, not only on the selected sequence of constructed integers.

## Scope and antecedents

- [P. Erdős and G. Tenenbaum, *Sur les fonctions arithmétiques liées aux diviseurs consécutifs*, J. Number Theory 31 (1989), 285–311](https://tenenb.perso.math.cnrs.fr/PPP/div-consec.pdf). They define the same $f_r$, and their Theorem 6, pp. 290 and 305–306, gives a lower bound of the form $\exp\{(1/2+o(1))(\log_2 X)^2/\log_3 X\}$ for fixed $r\ge3$ by bounding the short runs with a shared prime in a cardinality layer of prime products. Here $\log_j$ in that comparison denotes repeated logarithms. Their Theorem 2, §3, uses binary weights for a different two-term prime-power construction. In the present argument the extra coordinates enforce exactly one digit-group representative at each chosen score, rather than bounding how many unwanted entries remain.
- [C. Jia, *Almost all short intervals containing prime numbers*, Acta Arith. 76 (1996), 21–84](https://matwbn.icm.edu.pl/ksiazki/aa/aa76/aa7613.pdf), p. 21, theorem. This is the published input for the prime realization at controlled height. The proof above of the order-bookkeeping and simultaneous avoidance does not require a short interval theorem with no exceptions.
- For $r=2$, Erdős–Tenenbaum already give a much stronger lower bound in $X$ (Theorem 4); the later [Korsky manuscript](https://erdosproblems.ai/wiki/problems/divisors/E1100/claims/2026_07_31_korsky) addresses that two-term maximal order further. The squarefree two-term bound from [Chevyrev, Searles and Slinko, Theorem 3](https://arxiv.org/abs/1103.3938), by the flippable-pair interpretation, is also stronger than (1) at $r=2$. None of (1)–(4) is claimed to determine the growth of the squarefree two-term extremal function from Erdős problem #1100. In addition, the all-integer power-saving upper bound for $f_2$ with the old squarefree exponent is already a consequence of [R. de la Bretèche, Indag. Math. 11 (2000), 437–452](https://doi.org/10.1016/S0019-3577(00)80008-7). Equation (2) is included for the distinct deep-power range, not as an improvement to that uniform two-term exponent.

## Verification status

Self-checked research note, not externally refereed. As a finite check separate from the proof, exact enumeration covered 129 choices of marker parameters, including endpoint digit totals, with 2,559,615 exponent vectors and 268 selected fibers. Each selected fiber was checked for exactly $r$ members, no interleaving under a separating secondary score, and pairwise disjoint supports. A separate 2,394 actual divisor-list comparisons checked (2) in small cases. These finite checks are not used for the asymptotic statements.
