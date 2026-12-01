# The multiplicity distribution of the values of $k\sigma(k)$

Research note with a complete written proof and exact finite checks, not independently peer reviewed. It is complementary to the [powerful-core bounds for Erdős problem 1060](https://github.com/mxym/math/blob/420105da80ec037da8b308974fbfb79cdc7c6d5f/research/euclidean-tensor-geometry/theoretical-cryptography/erdos1060-powerful-core-size-and-divisibility.md), which concern the **maximum** possible number of preimages for a single output. This note instead counts outputs of each multiplicity on the natural $\sqrt X$ scale. It does not establish the pointwise conjecture in [Erdős problem 1060](https://www.erdosproblems.com/1060).

Write
$$
h(k)=k\sigma(k),\qquad f(n)=\#\{k:h(k)=n\},
\qquad N_{\ge r}(X)=\#\{n\le X:f(n)\ge r\},\quad
N_{=r}(X)=\#\{n\le X:f(n)=r\}.
$$
Only positive integers and $r\ge1$ are counted.

**Theorem.** There is a nonnegative nonincreasing sequence $(c_{\ge r})_{r\ge1}\in\ell^1$ such that, for $X\ge3$,
$$
 \sum_{r\ge1}\left|\frac{N_{\ge r}(X)}{\sqrt X}-c_{\ge r}\right|
       \ll \frac1{\sqrt{\log X}}.                              \tag{1}
$$
In particular $c_{=r}=c_{\ge r}-c_{\ge r+1}$ is the limit of $N_{=r}(X)/\sqrt X$. This constant is positive **if and only if** the exact multiplicity $r$ occurs at least once. More quantitatively, if $f(n_0)=r$ then
$$
                c_{=r}\gg\frac1{\sqrt{n_0}\log(2n_0)}.           \tag{2}
$$
All constants so far are absolute. There are also uniform tail bounds
$$
 N_{\ge r}(X)\ll\frac{\sqrt X}{r^2},
 \qquad \sum_{\substack{n\le X\\ f(n)\ge r}}f(n)\ll\frac{\sqrt X}{r}.
                                                                    \tag{3}
$$
For every fixed $0\le s<2$ the exact multiplicity histogram converges in the weighted sense
$$
 \sum_{r\ge1} r^s\left|\frac{N_{=r}(X)}{\sqrt X}-c_{=r}\right|
       \ll_s (\log X)^{-(2-s)/4}.                               \tag{4}
$$

Consequently the number of distinct represented values is $c_{\ge1}\sqrt X+O(\sqrt{X/\log X})$. Among them the limiting probability of exact multiplicity $r$ is $c_{=r}/c_{\ge1}$. The statement identifies which multiplicities give positive mass, but does not assert that every $r$ occurs or that the second moment converges.

## 1. Truncating powerful cores and separating the large squarefree factors

Call $b$ powerful if every exponent in its prime factorization is at least two; allow $b=1$. Write $b(k)=\prod_{p^a\parallel k,\ a\ge2}p^a$. Every powerful $b$ has a unique representation $b=u^2v^3$ with $v$ squarefree, according to the parity of each exponent. Hence the number of powerful integers up to $B$ is at most $\sqrt B\sum_{v\ge1}v^{-3/2}\ll\sqrt B$. Dyadic summation yields
$$
   \sum_{\substack{b>B\\b\ {\rm powerful}}}\frac1b\ll B^{-1/2},
   \qquad
   \sum_{b\ {\rm powerful}}\frac1b<\infty.                      \tag{5}
$$
As $h(k)\ge k^2$, the number of preimages of all outputs up to $X$ lost by retaining only $b(k)\le B$ is at most
$$
 \sum_{\substack{b>B\\b\ {\rm powerful}}}
       \left\lfloor\frac{\sqrt X}{b}\right\rfloor
 \ll\sqrt X B^{-1/2}.                                           \tag{6}
$$

For the truncated family fix $Y\ge\max(3,2B)$. Write
$$
       k=a u,\qquad a=bv,\quad b=b(k)\le B,
$$
where $v$ is squarefree, is coprime to $b$, and has primes at most $Y$, while $u$ is squarefree with all primes greater than $Y$. The decomposition is unique. In fact $b$ has primes at most $B$, so $u$ is coprime to $a$. Denote by $\mathcal A_{B,Y}$ the finite set of all such $a=bv$, allowing $v=1$, and let
$$
       m_B(j)=\#\{a\in\mathcal A_{B,Y}: h(a)=j\}.
$$
Here $m_B$ is defined for the specified $Y$ as well; changing $Y$ can change its entries.

Every prime factor of $h(a)$ is at most $Y$. To see this, factor $h(a)$ by multiplicativity. For each prime power $p^\alpha\parallel b$, the primes in $h(p^\alpha)$ are at most $\max(p,\sigma(p^\alpha))<2p^\alpha\le 2B$. For a prime $p\mid v$, $h(p)=p(p+1)$: if $p$ is odd, every prime dividing $p+1$ is at most $(p+1)/2<p$, and the exception $p=2$ introduces only $3\le Y$. In particular the upper bound $Y=2B$ when $B\ge2$ is **linear** in $B$: it is applied to the component $\sigma(p^\alpha)$, not to $h(b)$ as a whole.

If $j,j'$ are two image values of heads and $j h(u)=j' h(u')$, then $u=u'$ and $j=j'$. Indeed cancel the common squarefree primes in $u,u'$. If any remaining prime exists, let $p>Y$ be the largest one. It occurs as a factor of $h(p)$ on one side; no remaining smaller prime $q>Y$ contributes a factor $p$ in $h(q)=q(q+1)$, and neither head has a prime factor above $Y$. This is a contradiction. Thus the head image and the entire common tail uniquely specify the output, even though a head image may have several representatives.

It follows that if $N_{\ge r}^{(B)}$ denotes the threshold count with only the truncated preimages, then its **exact** decomposition is
$$
 N_{\ge r}^{(B)}(X)=\sum_{j:m_B(j)\ge r}
                  R_Y(\sqrt{X/j}),                               \tag{7}
$$
where
$$
 R_Y(T)=
 \#\{u\ge1:u\ {\rm squarefree},\ p\mid u\Rightarrow p>Y,\
                 u(\sigma(u)/u)^{1/2}\le T\}.
$$
In particular no pair of summands in (7) counts the same output. This separation is stronger than simply multiplying a known collision by a coprime number, which only gives a lower bound for its new multiplicity.

## 2. A uniform tail count by finite residue classes

Put
$$
 D_Y=\prod_{p\le Y}(1-1/p)
      \prod_{p>Y}(1-1/p)\left(1+\frac{(1+1/p)^{-1/2}}p\right),
$$
and let $D_{Y,Z}$ be the same product with its second product stopped at $Z\ge Y$. Its latter local factors are $1+O(p^{-2})$, strictly positive and at most one. Thus $D_Y>0$, $D_{Y,Z}\ll1/\log Y$ uniformly, $D_Y\asymp1/\log Y$, and
$$
  |D_{Y,Z}-D_Y|\ll D_{Y,Z}\sum_{p>Z}p^{-2}
                 \ll (Z\log Z)^{-1}.                             \tag{8}
$$
Here and below we use Mertens' product theorem and $\pi(w)\ll w/\log w$ (the latter also gives $\sum_{p>Z}p^{-2}\ll1/(Z\log Z)$ by dyadic summation).

To control errors uniformly for growing head sets, let
$$
 Q_Z=\prod_{p\le Z}p^2,\qquad
 H_Z(u)=\prod_{\substack{Y<p\le Z\\p\mid u}}(1+1/p).
$$
Impose $p\nmid u$ for $p\le Y$ and $p^2\nmid u$ for $Y<p\le Z$, leaving primes beyond $Z$ temporarily unrestricted. All these conditions and $H_Z(u)$ are fixed on each class modulo $Q_Z$. Counting $u\sqrt{H_Z(u)}\le T$ in each allowed class introduces absolute error at most one per class. Its main term is $T D_{Y,Z}$: for $p\le Y$ the proportion is $1-1/p$; at $Y<p\le Z$, the weights on the two admissible local exponents 0 and 1 are respectively $1$ and $(1+1/p)^{-1/2}$, and their proportions are $1-1/p$ and $(1-1/p)/p$. This gives exactly the factors in (8).

There are at most $O(T/(Z\log Z))$ integers $u\le T$ divisible by some $p^2$ with $p>Z$. Also
$$
 \sum_{u\le T}\ \sum_{\substack{p>Z\\p\mid u}}\log(1+1/p)
 \le T\sum_{p>Z}p^{-2}\ll T/(Z\log Z).
$$
For $0<\delta\le1$, at most $O(T/(\delta Z\log Z))$ integers have this missing logarithm above $\delta$. The truncated count at $T$ is an upper bound for $R_Y(T)$. The truncated count at $Te^{-\delta/2}$, after removing the two exceptional sets, is a lower bound: every retained integer is squarefree and its omitted log factor is at most $\delta$. Taking the difference between these main terms and using (8) proves the uniform formula
$$
 R_Y(T)=T D_Y+
 O\left(T D_{Y,Z}\delta+
         \frac{T(1+\delta^{-1})}{Z\log Z}+Q_Z\right).                \tag{9}
$$
All parameters here satisfy $T\ge0$, $Z\ge Y\ge3$. In particular, for fixed $Y$, $R_Y(T)/T\to D_Y$ by first sending $T\to\infty$ with $Z,\delta$ fixed and then sending $Z\to\infty$ with $\delta=Z^{-1/2}$.

## 3. Construction of the constants and rate in $\ell^1$

For fixed $B$ and any admissible $Y$, (7) and (9) give
$$
 c_{\ge r}^{(B)}
     =D_Y \sum_{j:m_B(j)\ge r}j^{-1/2}.
                                                                    \tag{10}
$$
This formula is independent of the permissible $Y$ because the left side is the limit for the family defined solely by $b(k)\le B$. It is a finite sum for each $B$ and vanishes once $r>|\mathcal A_{B,Y}|$.

A fiber whose multiplicity rises by $s$ contributes one additional output to precisely $s$ threshold counts. Therefore
$$
 \sum_{r\ge1}\big(N_{\ge r}(X)-N_{\ge r}^{(B)}(X)\big)
     \ll\sqrt X B^{-1/2}.                                        \tag{11}
$$
The same bound holds if the full counts on the left are replaced by those for a larger core cutoff. Since $c_{\ge r}^{(B)}$ increase in $B$ and their sums are at most one (the number of all preimages is at most $\lfloor\sqrt X\rfloor$), they converge monotonically to an $\ell^1$ sequence $c_{\ge r}$. Sending $X$ to infinity for two fixed cutoffs and then sending the larger cutoff to infinity in (11) gives
$$
               \sum_{r\ge1}|c_{\ge r}-c_{\ge r}^{(B)}|
                   \ll B^{-1/2}.                                \tag{12}
$$
This also yields a controlled finite formula for all the constants via (10).

For the rate choose $Z=\lfloor c\log X\rfloor$ with $c>0$ an absolute sufficiently small constant, $B=\lfloor Z/2\rfloor$, $Y=2B$ and $\delta=Z^{-1/2}$. We may take $X$ large enough for $Y\ge3$. As $h(a)\ge a^2$,
$$
 \sum_j\frac{m_B(j)}{\sqrt j}
 \le \sum_{a\in\mathcal A_{B,Y}}\frac1a
 \le \left(\sum_{b\ {\rm powerful}}\frac1b\right)
               \prod_{p\le Y}(1+1/p)
 \ll\log Y.                                                       \tag{13}
$$
The last step follows from Mertens, and the inequality permits all squarefree $v$ on the small primes rather than just those coprime to $b$. Also $|\mathcal A_{B,Y}|\le B\,2^{\pi(Y)}=\exp(O(Z))$ and $Q_Z=\exp(O(Z))$, so $Q_Z|\mathcal A_{B,Y}|\ll X^{1/4}$ by choosing $c$ small enough, independently of $X$.

Summing the absolute errors in (7) over all thresholds charges a term with head $j$ exactly $m_B(j)$ times. Thus (9) and (13), together with $D_{Y,Z}\ll1/\log Y$, give
$$
\begin{split}
 \sum_{r\ge1}|N_{\ge r}^{(B)}(X)-\sqrt X\,c_{\ge r}^{(B)}|
 &\ll \sqrt X\left(\delta+
       \frac{(1+\delta^{-1})\log Y}{Z\log Z}\right)
       +Q_Z|\mathcal A_{B,Y}|\\
 &\ll \sqrt X\,(\log X)^{-1/2}.
\end{split}
$$
Combine with (11) and (12), since $B\asymp\log X$, to prove (1).

## 4. Exact multiplicities, positivity and moments

Taking adjacent differences of (1) gives the unweighted version of (4). To see (2), first fix an output $n_0$ with exactly $r$ representatives. Take $B=L^2(1+n_0)^2$ with an absolute constant $L$ large enough, and $Y=2B$. Since each preimage of $n_0$ is at most $\sqrt{n_0}$, every one is an admissible head for this cutoff and $m_B(n_0)=r$. By taking adjacent differences of (10), the truncated limit for exact multiplicity $r$ is at least $D_Y/\sqrt{n_0}$. Adding back the other cores can change the exact-multiplicity indicator of at most one output per added preimage, so (6) gives
$$
              c_{=r}\ \ge\ D_Y/\sqrt{n_0}-O(B^{-1/2}).
$$
The main term is $\gg1/(\sqrt{n_0}\log(2B))$. The ratio of the upper bound for the error to this lower bound is $\ll(\log L+1)/L$ uniformly in $n_0$; this uses boundedness of $\log(2n_0)/\sqrt{1+n_0}$. A fixed large $L$ proves (2). The reverse implication holds since a multiplicity which never occurs has identically zero counts. In particular a single exact multiplicity yields a positive proportion on the $\sqrt X$ scale, not just an infinite sequence of fibers of multiplicity at least $r$.

For (3), squarefree injectivity of $h$ implies that for each fixed powerful core there is at most one preimage of any given output: cancel its $h(b)$ factor and apply injectivity to the squarefree part, which is coprime to $b$. For completeness, on two squarefree arguments cancel common primes first. The largest remaining prime cannot occur in the other image unless it is $3$, furnished by $2+1$. The last case reduces to the distinct outputs of $1,2,3$ on coprime arguments; the case in which one argument is 1 is immediate. This is the known squarefree-injectivity argument, not a new claim. A given output thus has only $O(\sqrt B)$ preimages with core at most $B$. Set $B=c_0 r^2$ with $c_0>0$ small enough that this bound is at most $r/2$. For large $r$, $B\ge1$; for bounded $r$ one can use the trivial total-preimage bound. Every output with $f(n)\ge r$ then loses at least half its preimages to cores bigger than $B$. Summing (6) over this discarded set proves the second bound in (3), and dividing by $r$ proves the first.

Finally (3) yields, by summing over dyadic multiplicity ranges, $\sum_{r\ge R}r^sN_{=r}(X)\ll_s\sqrt X R^{s-2}$ for each fixed $s<2$ with $s\ge0$. The limiting exact counts satisfy the same normalized bound by passage to the limit in finite partial sums. Below $R$ use the unweighted convergence multiplied by $R^s$. Taking $R$ of order $(\log X)^{1/4}$ proves (4).

## Sources and verification

* The original quantitative fiber question is [Erdős #1060](https://www.erdosproblems.com/1060), cited to Guy, *Unsolved Problems in Number Theory*, B11, pp. 101–102. [Noppakaew–Pongsriiam, Theorem 12 and Questions 27–28](https://cs.uwaterloo.ca/journals/JIS/VOL26/Pongsriiam/pong43.pdf) gives the squarefree injectivity for the more general product $k^a\sigma(k)^b$ and formulates the exact-multiplicity questions. Its Theorem 3 uses a related largest-prime order argument for the Dedekind function. [Erdős (1959)](https://doi.org/10.4064/aa-5-2-171-177) treats the different function $\sigma(k)/k$ and related coprime extensions, not these product fibers.
* [Kominers, working paper *On the Number of Solutions of $k\sigma(k)=n$*](https://www.scottkom.com/assets/articles/Kominers_ksigmak.pdf), Theorems 1.1–1.2 and Remarks 4.2–4.3, gives the known exponent coloring, the propagation of lower bounds by multiplication, and reports the Mąkowski construction. Its §5 concerns an exact finite census. The [companion bounds note](https://github.com/mxym/math/blob/420105da80ec037da8b308974fbfb79cdc7c6d5f/research/euclidean-tensor-geometry/theoretical-cryptography/erdos1060-powerful-core-size-and-divisibility.md) uses the same known powerful-core injection for uniform bounds, not for the $\sqrt X$ distribution. The [Erdős Problem a Day working report](https://www.erdosproblemaday.com/report/1060) also uses cores for bounds and reports finite counts. [Gabdullin–Iudelevich–Luca, *Numbers of the form $kf(k)$*, §4](https://arxiv.org/abs/2201.09287) obtains a $\sqrt X$ asymptotic for $k\varphi(k)$ by injectivity and an Euler product; their paper also treats $k\tau(k)$ and $k\omega(k)$, but does not treat $k\sigma(k)$. No direct prior theorem on the complete multiplicity distribution (1) was found in these checked sources.
* The exact decomposition (7) was tested against direct divisor-sum counts of every $k\le10^5$, retaining outputs up to $10^{10}$, with ten cutoffs $B=1,2,4,8,9,12,16,24,25,32$ and admissible $Y$. In these checks the sharper admissibility criterion was used when convenient, namely $Y\ge3$ and $Y$ at least all prime factors of $h(b)$ for powerful $b\le B$; this is sufficient for the proof in §1 and can give $Y<2B$. Across those cutoffs, all 634,325 truncated output multiplicities matched and all removed-preimage totals matched the sums of threshold differences. The finite local-residue counts in (9) were also compared to products over 134,136 residue classes, with $Z=3,5,7$ and $Y$ taking prime values from 3 to $Z$.
* For concrete witnesses, the values $1$, $336$, $333312$, $5418319872$, $1584858562560$, $7089671638182002688000$, and $106345074572730040320$ have exact multiplicities $1,2,3,4,5,6,7$, respectively. For $r\ge2$ these examples are recorded in the working paper and the data it cites. Exact enumeration of their 22,133 divisors verified the multiplicities again using $\sigma(\prod p^{a_p})=\prod(1+\cdots+p^{a_p})$. This checks **those fibers**, not the minimality or any larger census claims. The finite checks test identities and witnesses; they are not used in proving (1)–(4).
