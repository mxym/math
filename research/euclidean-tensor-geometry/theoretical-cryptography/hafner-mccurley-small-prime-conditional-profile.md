# The small-prime profile of the Hafner–McCurley time window

## Scope of the source

J. L. Hafner and K. S. McCurley, [*On the distribution of running times of certain integer factoring algorithms*](https://www.mccurley.org/papers/running.pdf), J. Algorithms 10 (1989), 531–556 ([journal DOI](https://doi.org/10.1016/0196-6774(89)90004-7)), study complete prime factorization, counting integers rather than giving a polynomial worst-case guarantee. Their Theorem 1.1 gives $\psi_2(X,y)=X\rho_2(\log X/\log y)(1+O(1/\log y))$ for $2\le y\le X$, with the second largest prime factor counted **with multiplicity**. For their specific randomized routine TDSS, Theorem 2.1 gives $F(X,t,\mathrm{TDSS})\sim e^\gamma X\log t/\log X$ when $t/((\log X)^2\log\log X)\to\infty$ and $\log t=o(\log X)$. This counts fixed inputs $2\le n\le X$ whose **own** probability of obtaining the correct complete factorization by the cutoff exceeds $1/2$ under their strict definition in §2.2. It is not a lower bound on success for all $n$, or a description of an unconditional average over both the input and the random tape.

Their operation model charges an arithmetic operation on $O(\log X)$-bit operands one unit and charges reading a supplied random residue one unit. The ordinary operations can each be simulated in $O((\log X)^2)$ bit operations as in their §1. The stipulated uniform random residues and the strict success threshold are separate if one wants a timed fair-bit model; the numerical cutoff $t$ is not an exact bit-time cutoff. These are old, source-specific model statements, not a new factorization procedure or an optimization. In particular the class below can be defined irrespective of running any algorithm.

The input-count theorem and identity (4.1) of that paper are the starting point. [Tenenbaum's refinement](https://tenenb.perso.math.cnrs.fr/PPP/Billingsley.pdf), especially (1.4)–(1.6), addresses the joint tail of a fixed number of largest prime factors and also covers multiplicities. [Bach–Peralta](https://cr.yp.to/bib/1996/bach-semismooth.pdf) analyze counts with both largest and second-largest cutoffs. [Arratia–Barbour–Tavaré](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT97.pdf) discuss independent geometric prime multiplicities for an unconditioned uniform integer. Here the observable is the **entire small-prime part** conditional on the rare second-prime cutoff, not the count alone, the largest-prime vector, or the unconditioned approximation. The new statements are a full summable expansion relative to the exact finite Euler product, its sharp conditional total variation constant, and transfer to the source's arithmetic population at a specified window.

## 1. Statement

All logarithms are natural. Fix $0\le\theta<1$, and set $L=\log X$, $Y=\log y$, and $U=L/Y$. Work with $X\to\infty$, $2\le y\le X^{1/4}$ and $U\to\infty$, allowing fixed $y$. Define
$$
E_\theta(X,y)=\{n:\theta X<n\le X,\ P_2(n)\le y\},\qquad
M_y(n)=\prod_{p\le y}p^{v_p(n)}.
$$
Here $P_2(n)=1$ if fewer than two prime factors occur. Let $\mathcal S_y$ be the positive $y$-smooth integers, with $1$ included, and define the exact probability law
$$
Z_y=\prod_{p\le y}(1-1/p)^{-1},\quad
Q_y(m)=\frac{{\boldsymbol 1}_{m\in\mathcal S_y}}{m Z_y},\quad
\mu_y=\mathbb E_{Q_y}\log m=\sum_{p\le y}\frac{\log p}{p-1}.
$$
Thus under $Q_y$ all the prime exponents are mutually independent geometric random variables on $\mathbb Z_{\ge0}$.

Put $K_\theta=(1-\theta)XZ_y/L$, and let $C_{X,y,\theta}(m)$ count the members of $E_\theta(X,y)$ with $M_y(n)=m$. For a fixed nonnegative integer $J$, define
$$
P_j(z)=\sum_{k=0}^{j} k!{j\choose k} z^{j-k},
\qquad
P_{j,\theta}(z)=
\begin{cases}
\big(P_j(z)-\theta P_j(z-\log\theta)\big)/(1-\theta), &\theta>0,\\
P_j(z),&\theta=0.
\end{cases}
$$
Then the full count profile satisfies
$$
\sum_{m\in\mathcal S_y}
\left|\frac{C_{X,y,\theta}(m)}{K_\theta}
     -Q_y(m)\sum_{j=0}^{J}\frac{P_{j,\theta}(\log m)}{L^j}\right|
       =O_{J,\theta}(U^{-J-1}). \tag{1}
$$
In particular set $a_\theta=1+\theta\log\theta/(1-\theta)$, with $a_0=1$. Summing (1) at $J=1$ gives
$$
|E_\theta(X,y)|=
K_\theta\left(1+\frac{\mu_y+a_\theta}{L}
                  +O_\theta(U^{-2})\right). \tag{2}
$$
If $\mathsf P_{X,y,\theta}$ denotes the conditional law of $M_y$ for a uniform input in $E_\theta(X,y)$, normalization gives
$$
\sum_m\left|\mathsf P_{X,y,\theta}(m)
      -Q_y(m)\left[1+\frac{\log m-\mu_y}{L}\right]\right|
  =O_\theta(U^{-2}). \tag{3}
$$
The centering term and the first-order correction are independent of $\theta$. In particular these results apply to one fixed input bit-length: $\theta=1/2$ and $X=2^b$ give the usual $b$-bit window up to two endpoints, whose effect is smaller than every displayed error. In (2), the bit window *does* change the constant $a_\theta$, to $1-\log2$.

For total variation on all small-prime multiplicities (equivalently on $M_y$), (3) gives
$$
d_{\mathrm{TV}}(\mathsf P_{X,y,\theta},Q_y)
   =\frac{\mathbb E_{Q_y}|\log m-\mu_y|}{2L}
          +O_\theta(U^{-2}). \tag{4}
$$
For fixed $y=2$ the main term is $\log2/(2L)$. Along any moving cutoff with $y\to\infty$ and $U\to\infty$, it instead follows that
$$
d_{\mathrm{TV}}(\mathsf P_{X,y,\theta},Q_y)
 =\left(\frac{e^{-\gamma}}2+o(1)\right)\frac{\log y}{\log X}. \tag{5}
$$
Statements (1)–(5) describe probability laws, not computation of the small-prime part on an unknown input.

## 2. Uniform proof

**Harmonic tails.** For an absolute $\eta>0$ sufficiently small, the following exponential moment is uniformly bounded for all $y\ge2$:
$$
\mathbb E_{Q_y} e^{\eta\log m/Y}
 =\prod_{p\le y}\frac{1-p^{-1}}{1-p^{-1+\eta/Y}}
 \ll 1.
$$
Indeed choose $\eta\le(\log2)/4$. Each $\log$ factor is bounded above by a constant times $(e^{\eta\log p/Y}-1)/p\ll(\log p)/(pY)$, since the denominators stay uniformly away from zero. The standard Chebyshev bound and partial summation give $\sum_{p\le y}(\log p)/p\ll Y$. Hence $\mathbb E_{Q_y}(\log m)^j=O_j(Y^j)$ for every fixed $j$. The tail with $\log m>L/2$, even with a fixed polynomial weight in $\log m/L$, is $O_j(e^{-cU})$ for an absolute $c>0$, by using half of the exponential moment for the weight and half for the tail.

**No large prime.** An all-smooth integer contributes at its own label, so to discard that part in the sum norm we need an *unweighted* count with a factor $1/L$, not just a bound for the harmonic mass. Write $\Psi(X,y)=|\mathcal S_y\cap[1,X]|$ and use
$$
\Psi(X,y)\le\sqrt X+\frac{2}{L}
 \sum_{\substack{n\le X\\n\in\mathcal S_y}}\log n,\qquad
\sum_{\substack{n\le X\\n\in\mathcal S_y}}\log n
 =\sum_{\substack{m\le X\\m\in\mathcal S_y}}
    \sum_{\substack{p^k\le X/m\\p\le y,\ k\ge1}}\log p. \tag{6}
$$
For $m\le\sqrt X$, put $v=X/m$. The inner sum is $O(\min(v,y)+\sqrt v)$: use Chebyshev for the $k=1$ terms and $O(\sqrt v)$ for all $k\ge2$ (the terms $k\ge3$ are $O(v^{1/3}\log v)$). Since $v\ge\sqrt X$ and $y\le X^{1/4}$ this is $O(v X^{-1/4})$. For $m>\sqrt X$, the inner sum is $O(v)$, and the harmonic tail bound applies. Thus
$$
\Psi(X,y)\ll \sqrt X+\frac{XZ_y}{L}(X^{-1/4}+e^{-cU}).
$$
It is $O_{J,\theta}(K_\theta U^{-J-1})$ for every fixed $J$: the $\sqrt X$ term obeys the same bound since $U\le L/\log2$ and $Z_y\ge1$. This argument covers arbitrarily slowly diverging $U$ without requiring $\log L=o(U)$.

**Exactly one large prime.** The unique representation is $n=mp$ with $m\in\mathcal S_y$ and prime $p>y$. The number at label $m$ is exactly
$$
\left[\pi(X/m)-\pi\big(\max\{y,\theta X/m\}\big)\right]_+.
$$
For $m>\sqrt X$ it vanishes unless $X/m>y$. Otherwise it is at most $\pi(X/m)\ll X/(mY)$, so the sum of all such counts is $O(K_\theta U e^{-cU})$. The polynomial comparison mass for these labels has the same negligible-order property by the exponential moment.

For $m\le\sqrt X$, if $\theta>0$ is fixed and $X$ is large enough, then $\theta X/m>y$. At $\theta=0$ one instead subtracts $\pi(y)$ per label. The total subtracted mass at $\theta=0$ is at most $\sqrt X y$, negligible relative to $K_0 U^{-J-1}$. Use the [prime number theorem with de la Vallée Poussin's remainder](https://www.persee.fr/doc/marb_0770-8459_1899_num_59_1_2449) and integration by parts $J+1$ times to expand
$$
\pi(v)=\frac{v}{\log v}\sum_{k=0}^{J}\frac{k!}{(\log v)^k}
                        +O_J\left(\frac{v}{(\log v)^{J+2}}\right).
$$
For $v=X/m$ and $z=\log m\le L/2$, expand $(1-z/L)^{-k-1}$ through degree $J-k$. The remaining relative error after factoring $X/(mL)$ is $O_J((1+z)^{J+1}/L^{J+1})$, and the coefficients are exactly $P_j(z)$. For $v=\theta X/m$ use $z-\log\theta$ in place of $z$; for all large $X$ its ratio to $L$ is at most $3/4$. The same argument gives a remainder with constants depending on $\theta$. Subtraction gives $P_{j,\theta}(z)$ including $P_{0,\theta}=1$. Summing the nonnegative remainders over the small labels uses the moment bound and yields $O_{J,\theta}(U^{-J-1})$ after division by $K_\theta$. This proves (1).

**Normalization and the constant.** The first polynomial is $P_{1,\theta}(z)=z+a_\theta$. Dividing the measure in (1) at $J=1$ by its own total mass cancels $a_\theta$ in first order. Because $\mu_y=O(Y)$ and $\mathbb E|\log m-\mu_y|=O(Y)$, the denominator correction in this cancellation costs $O_\theta(U^{-2})$ in sum norm. This gives (3), and the reverse triangle inequality gives (4). For fixed $y=2$, under $Q_2$ the mean exponent is one and the negative part is supported only on exponent zero, of probability $1/2$.

For $y\to\infty$, Mertens's formulas give $\mu_y=Y+O(1)$ and $Z_y\sim e^\gamma Y$. Since $z\mapsto(z-\log m)_+$ is 1-Lipschitz, replacing $\mu_y$ by $Y$ in the negative part changes its expectation by only $O(1)$. Every $m\le y$ is smooth, so the negative part has an elementary exact harmonic representation:
$$
\mathbb E_{Q_y}(Y-\log m)_+
 =\frac1{Z_y}\sum_{m\le y}\frac{\log(y/m)}m
 =\frac1{Z_y}\int_1^y\frac{\sum_{m\le s}1/m}{s}\,ds
 =\frac{Y^2/2+O(Y)}{Z_y}.
$$
The mean-centered absolute moment is twice its negative part. This gives (5) without any separate limit theorem for smooth numbers. Retaining $Z_y$ exactly in (1) and (2) matters: substituting its leading Mertens equivalent need not preserve the smaller correction.

## 3. What transfers to the source time window

Let $\mathcal F(X,t)$ denote the actual input set counted by $F(X,t,\mathrm{TDSS})$, in the **original** arithmetic model. The argument behind the source's §2.2 sandwich gives pointwise inclusion, up to the irrelevant endpoint $n=1$:
$$
E_0(X,y_-)\setminus\{1\}\ \subseteq\ 
\mathcal F(X,t)\ \subseteq\ E_0(X,y_+),\qquad
y_+=t/3,\quad y_-=(t-H)/3,\quad
H=C_0 L^2\log L.
$$
The source's cost bound applies on correct executions; an execution that has not reached the required arithmetic stage cannot count as a successful one. For the lower inclusion, its union bound on the error probabilities can be made strictly less than $1/2$ by taking the fixed repetition constant sufficiently large, as permitted by its analysis. We condition on membership in this set, not on which individual tapes succeed.

For $t=L^c$ with any fixed $c\ge3$, separately intersect all sets with $(\theta X,X]$. The difference of the two outer populations is $o(K_{\theta,+}/U_+)$, where $U_+=L/\log y_+$ and $K_{\theta,+}=(1-\theta)XZ_{y_+}/L$. Here is a bound that does not assume a prime number theorem in a shrinking relative interval. The gap $h=y_+-y_-=H/3$ tends to infinity and $h/y_+=O(U_+^{-1})$. Every fixed finite set of small primes bounds the count of primes in $(y_-,y_+]$ by $h$ times the density of integers coprime to their product, plus a constant depending on the set. First let $h\to\infty$ and then enlarge the finite set; the density tends to zero. Thus there are $o(h)$ primes in the gap. Consequently
$$
\log(Z_{y_+}/Z_{y_-})=o(U_+^{-1}), \qquad
\mu_{y_+}-\mu_{y_-}=o(\log y_+/U_+).
$$
Using (2) at the two cutoffs proves the assertion about the difference of counts. The uniform measures on the actual arithmetic population and the outer $E_\theta(X,y_+)$ therefore differ by $o(U_+^{-1})$ in total variation, and the same holds for the pushforward by $M_{y_+}$. The leading constant in (5) consequently holds for the conditional small-prime part of a uniform input from the source's arithmetic-time population in this window. The stronger $O(U_+^{-2})$ error of (3) for the raw prime threshold is **not** asserted here, and there is no claim of transfer in the full source regime $t/(L^2\log L)\to\infty$ at first-correction precision.

## 4. Fixed finite checks

The following checks use only a supplied short list of small prime labels to generate finite product catalogues, and rational polynomial calculations. They compare the exact marked counting identity to direct multiplicity counts, including the error that would result from counting only distinct large primes. No implementation of the source's algorithm is used.

~~~~python
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, prod
from itertools import product

# Only fixed forward-generated products over this labelled prime list.
P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,
     79,83,89,97,101,103,107,109,113,127)

def catalogue(X):
    tab=[(1,())]
    for p in P:
        extra=[]
        for m,w in tab:
            q=p;k=1
            while m*q<=X:
                extra.append((m*q,w+(p,)*k))
                q*=p;k+=1
        tab+=extra
    assert sorted(m for m,w in tab)==list(range(1,X+1))
    return tab

mc=gc=negative=0
for X in range(16,128):
    tab=catalogue(X)
    for a in (0,X//3,X//2):
        for y in (2,3,5,6,11,23):
            empirical=Counter()
            for n,w in tab:
                if not a<n<=X:
                    continue
                k=sum(q>y for q in w)
                if k<=1:
                    empirical[prod(q for q in w if q<=y)]+=1
                if k>=2 and len(set(q for q in w if q>y))==1:
                    negative+=1
            for m,w in tab:
                if any(q>y for q in w):
                    continue
                C=int(a<m)+max(0,bisect_right(P,X//m)-
                                      bisect_right(P,max(y,a//m)))
                assert C==empirical[m],(X,a,y,m)
                mc+=1
            gc+=1

# P_j(z) from a direct convolution versus the exponential-moment identity.
pol=0
for j,z in product(range(10),map(F,range(-3,18))):
    s=sum(factorial(k)*comb(j,k)*z**(j-k) for k in range(j+1))
    # P_j = j! times the jth coefficient of e^(z t)/(1-t).
    t=factorial(j)*sum(z**k/factorial(k) for k in range(j+1))
    assert s==t
    pol+=1

# A centred first-order term must not depend on the radial-window constant.
norm=0
for q in (F(1,4),F(1,3),F(1,2),F(3,4)):
    W=(q,1-q)
    for z,b in product(range(1,9), repeat=2):
        mu=W[1]*z
        for c in map(F,range(-3,6)):
            a=(c,z+c)
            mean=sum(x*y for x,y in zip(W,a))
            assert (a[0]-mean,a[1]-mean)==(-mu,z-mu)
            s=(b,z*z+b+2*c*z)
            V=sum(x*y for x,y in zip(W,s))
            assert sum(W[i]*(s[i]-V-mean*(a[i]-mean))
                       for i in range(2))==0
            norm+=1

print(gc,mc,negative,pol,norm)
~~~~

Output: 2016 windows/cutoffs, 59100 marked count comparisons, 3627 repeated-large-prime exclusions (with multiplicity across windows), 210 polynomial coefficient checks, 2304 rational normalization checks.
