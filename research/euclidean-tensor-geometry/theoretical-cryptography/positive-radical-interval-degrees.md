# The degree of a positive radical sum over an integer interval

Fix an integer $\ell\ge2$, not necessarily prime. For an interval
$I=(x,x+H]\cap\mathbb Z$ with positive integer entries and for
arbitrary positive rational weights $w_n$, write
$$
S_\ell(I)=\sum_{n\in I}w_n n^{1/\ell},
\qquad
d_\ell(x,H)=\log_\ell[\mathbb Q(S_\ell(I)):\mathbb Q],
$$
using the positive real roots. The asymptotic statements below are
uniform in the choice of the positive rational weights. We use
natural logarithms except where the base $\ell$ is displayed.

**Three window laws.**

1. Fix $0<\alpha<1$. Put $H=\lfloor X^\alpha\rfloor$.
   For any fixed $\varepsilon>0$, all but $o(X)$ of the
   integer starts $x\in[X,2X]$ satisfy
   $$
   \left|\frac{d_\ell(x,H)}{H}-
         \bigl(1-\rho(1/\alpha)\bigr)\right|<\varepsilon,
   \tag{1}
   $$
   where $\rho$ is the Dickman–de Bruijn function.
2. For each fixed $c>0$, along every integer-length sequence
   $H=H(X)$ with $H/X\to c$,
   $$
   d_\ell(X,H)=\bigl(\mathcal C(c)+o(1)\bigr)\frac{X}{\log X},
   \qquad
   \mathcal C(c)=c\mathcal H_{M-1}+\frac{1+c}{M},
   \quad M=\lceil1/c\rceil. \tag{2}
   $$
   Here $\mathcal H_j=\sum_{k=1}^j1/k$ and $\mathcal H_0=0$.
   This is a deterministic limit, with no exceptional starts.
3. Along every sequence with $H=o(X)$ and
   $\log(X/H)=o(\sqrt{\log X})$, there is the deterministic
   expansion
   $$
   d_\ell(X,H)=\frac{H}{\log X}
      \left(\log(X/H)+\gamma+1+o(1)\right), \tag{3}
   $$
   where $\gamma$ is Euler's constant. The error in the
   parentheses tends to zero absolutely.

The first law is a consequence of an existing theorem on smooth
numbers after a deterministic degree comparison. The second
and third laws instead use the ordinary prime number theorem
on an explicit union of intervals.

## 1. Why the sum generates the radical field

Let $\zeta_\ell$ be a primitive $\ell$-th root of unity and let
$K=\mathbb Q(\zeta_\ell)$ and
$E=\mathbb Q(n^{1/\ell}:n\in I)$. Then $T=KE$ is the splitting
field of the polynomials $U^\ell-n$, for $n\in I$. Every
$\sigma\in\operatorname{Gal}(T/\mathbb Q)$ sends
$n^{1/\ell}$ to $\zeta_\ell^{j_n}n^{1/\ell}$ for some $j_n$.
If $\sigma(S_\ell(I))=S_\ell(I)$, taking real parts shows
$$
0=\sum_{n\in I}w_n n^{1/\ell}
             \bigl(1-\operatorname{Re}(\zeta_\ell^{j_n})\bigr).
$$
Every summand is nonnegative, with equality for a given $n$
only if $\zeta_\ell^{j_n}=1$. Thus precisely the automorphisms
fixing every root fix the sum. By Galois correspondence,
$$
\mathbb Q(S_\ell(I))=E. \tag{4}
$$
In particular this step applies to composite $\ell$ and depends
on the prescribed positivity, not on a genericity choice of
the weights.

We will also use a private-prime test. Suppose $r$ radicands
$m_1,\ldots,m_r$ have primes $p_1,\ldots,p_r$ such that
$p_i\nmid\ell$, $v_{p_i}(m_i)=1$, and $p_i\nmid m_j$ for
$j\ne i$. For each $i$, take any prime ideal of $K$ over $p_i$.
The prime $p_i$ is unramified in the cyclotomic field: the
cyclotomic polynomial has separable reduction as a factor of
$U^\ell-1$ at $p_i\nmid\ell$. Thus the normalized ideal valuation of a rational number is its ordinary
$p_i$-valuation. Reducing these $r$ valuations modulo $\ell$,
the classes of $m_i$ map to the $r$ standard basis vectors
in $(\mathbb Z/\ell\mathbb Z)^r$. This proves that their
classes in $K^\times/K^{\times\ell}$ span a group of
order $\ell^r$, even when $\ell$ is composite.
By the usual [Kummer pairing](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf),
their roots generate an extension of degree $\ell^r$ over $K$.
(In fact adjoining $r$ roots also gives the matching upper bound.)

In general $[T:K]\le[E:\mathbb Q]\le\varphi(\ell)[T:K]$:
adjoining $E$ to $K$ can only decrease the degree bound obtained
from a rational basis of $E$, and $E\subseteq T$ gives the
second inequality. Thus the private-prime test implies
$d_\ell(x,H)\ge r$. The upper bounds below count radical
generators directly over $\mathbb Q$, so they need no extra
$\varphi(\ell)$ factor.

## 2. Short windows and the smoothness law

Let $C$ be the number of $n\in I$ with a prime divisor $p>H$,
and let $B$ be the number of $n\in I$ divisible by $p^2$
for some prime $p>H$. A prime $p>H$ can divide at most one
member of $I$. Every one of the at least $C-B$ radicands
having a large prime but no large squared prime therefore has
an exponent-one private prime. Excluding $p\mid\ell$ can remove
at most $\omega(\ell)$ radicands, with $\omega$ counting distinct
prime divisors. This gives the lower bound in
$$
C-B-\omega(\ell)\le d_\ell(x,H)\le C+\pi(H). \tag{5}
$$
If $H\ge P^+(\ell)$, the $\omega(\ell)$ correction is unnecessary.
For the upper bound it suffices to adjoin a root of each of
the $C$ non-smooth radicands and a root of each prime at most
$H$. Positive roots of all the remaining radicands are products
of powers of the latter roots. Each adjunction has degree at
most $\ell$, so (4) gives the stated bound.

To apply (5), take fixed $\alpha$ and $H=\lfloor X^\alpha\rfloor$.
Use the multiplicative function $f_X(n)$ marking the integers
with all prime factors $\le X^\alpha$. The smoothness cutoff
for integer primes is equivalently $H$. The uniform
short-interval theorem of [Matomäki and Radziwiłł, Theorem 1
and Corollary 6](https://arxiv.org/abs/1501.04585) applies
with $h=H$: Theorem 1 allows both $f$ and $h$ to vary with
the dyadic scale $X$. At fixed $\alpha$ the long average over
$[X,2X]$ tends to $\rho(1/\alpha)$ by the classical Dickman
asymptotic. Consequently for each fixed error tolerance the
short average is within that tolerance of $\rho(1/\alpha)$
outside $o(X)$ integer starts in $[X,2X]$. Using $(x,x+H]$
instead of $[x,x+H]$ changes the normalized sum by $O(1/H)$.

For the same starts, there are at most
$$
\sum_{j>H}\left\lfloor\frac{3X}{j^2}\right\rfloor\ll X/H
$$
integers up to $3X$ with even the broader property of being
divisible by an integer square $j^2$ with $j>H$. Each such
integer can appear in at most $H$ of the short intervals.
Thus $\sum_{x\in[X,2X]}B(x,H)\ll X$, and for example
$B(x,H)\le H^{1/2}$ off a set of $O(X/H^{1/2})$ starts.
Finally $\pi(H)=o(H)$ and $\ell$ is fixed. This proves (1).
No uniform assertion over $\alpha$ or pointwise assertion
over all short windows is made.

## 3. A different comparison for long windows

Put $Y=X+H$ and define $\mathcal P(X,H)$ to be the primes
dividing at least one integer in $(X,Y]$. Then
$$
|\mathcal P(X,H)|-\pi(\sqrt Y)-\omega(\ell)
      \le d_\ell(X,H)\le|\mathcal P(X,H)|. \tag{6}
$$
The upper bound follows by adjoining just the roots of those
primes. For the lower bound, choose, for each visible prime
$p>\sqrt Y$ with $p\nmid\ell$, one divisible radicand.
No radicand at most $Y$ can contain two distinct primes
greater than $\sqrt Y$, or the square of one. In this *chosen*
collection the primes are therefore exponent-one private
primes, even if a given prime divides more than one integer in
the original interval. Apply the private-prime test.

For any $X,H>0$, the visible prime set is the set of primes
in the union
$$
\bigcup_{j\ge1}(X/j,Y/j].
$$
Let $M=\lceil X/H\rceil$. Consecutive intervals in this
union are disjoint with a gap for $j<M$, since
$Y/(j+1)<X/j$ then. For $j\ge M$, consecutive intervals
meet or overlap, since the inequality is reversed. That whole
tail of the union is $(0,Y/M]$. The half-open endpoints cause
no gap when equality holds. This proves the exact formula
$$
|\mathcal P(X,H)|=
    \pi(Y/M)+
    \sum_{j=1}^{M-1}\bigl(\pi(Y/j)-\pi(X/j)\bigr). \tag{7}
$$

When $H/X\to c>0$, $M$ remains bounded and each nonzero
endpoint in (7) is comparable to $X$. The prime number
theorem gives (2) upon summing the interval lengths.
If $c=1/k$ with integer $k$, the integer $M$ in (7)
may vary between $k$ and $k+1$, but the two candidate
expressions coincide there:
$$
c\mathcal H_k+\frac{1+c}{k+1}
 -c\mathcal H_{k-1}-\frac{1+c}{k}
 =\frac{c}{k}-\frac{1+c}{k(k+1)}=0.
$$
Thus $\mathcal C(c)$ is continuous at every breakpoint.
The discrepancy $\pi(\sqrt Y)+\omega(\ell)$ in (6) is
$o(X/\log X)$ here.

## 4. The near-proportional expansion

Assume $H=o(X)$ and write $L=\log X$. Then $M\to\infty$,
$M\sim X/H$ and $\log M=o(\sqrt L)$. Every nonzero
endpoint in (7) is at least $X/M$ and at most $Y=O(X)$.
Use the classical quantitative [prime number theorem](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-i/prime-number-theorem/9373CF81784ED6539A5C77F8861E5287),
$\pi(t)=\operatorname{Li}(t)+O(t\exp(-b\sqrt{\log t}))$
for some $b>0$. Summing the absolute endpoint errors costs
$$
O\bigl(X(1+\log M)\exp(-b'\sqrt L)\bigr)=o(H/L)
$$
for some $b'>0$. Indeed $\log(X/M)\sim L$ so the exponential
is uniform, the endpoint sizes sum to $O(X(1+\log M))$,
and division by $H/L$ leaves at most a constant times
$ML(1+\log M)\exp(-b'\sqrt L)$, which tends to zero.

For $1\le j<M$,
$$
\operatorname{Li}(Y/j)-\operatorname{Li}(X/j)
=\int_{X/j}^{Y/j}\frac{dt}{\log t}
=\frac{H}{jL}
   +O\left(\frac{H}{jL^2}(\log j+H/X)\right).
$$
Here $\log t=L-\log j+O(H/X)$ and $\log j\le\log M=o(\sqrt L)$
throughout. The sum of these errors is
$O(H(1+(\log M)^2)/L^2)=o(H/L)$, which is small at the
additive-constant scale, not just relative to the leading term.
Also $Y/M=H(1+O(H/X))$ and $\log(Y/M)\sim L$; hence
$\operatorname{Li}(Y/M)=(1+o(1))H/L$. Finally
$\mathcal H_{M-1}=\log(X/H)+\gamma+o(1)$.
The discarded $\pi(\sqrt Y)+\omega(\ell)$ in (6) is still
$o(H/L)$ since $M=\exp(o(\sqrt L))$. Substituting these
bounds in (7) proves (3).

## Context and finite checks

[Erdős and Turk, *Products of integers in short intervals*](https://www.renyi.hu/~p_erdos/1984-17.pdf),
already use isolation by a prime appearing to exponent one in
their Lemma 2.6 and its subsequent applications to perfect
power products (notably the proof of Theorem 6.4 and the
discussion following it). In particular their subexponential
intervals with every entry having a private large prime are
not claimed as a new isolation construction. For the
quadratic field degree itself, see
[Balasubramanian, Luca and Thangadurai, *On the exact degree
of multiquadratic fields*](https://doi.org/10.1090/S0002-9939-10-10331-1).
The algebraic ingredient here is used to obtain the three
window laws above, and the smoothness law explicitly takes
the analytic smooth-number asymptotic from its cited source.

As finite checks, 192 exact exponent-matrix ranks at
$\ell=2,3,5$ satisfy the short- and long-window comparisons.
For these prime exponents equality between this rank and
$\log_\ell[E:\mathbb Q]$ follows from Kummer theory:
the rational classes inject into $K^\times/K^{\times\ell}$
by taking norms, since $[K:\mathbb Q]=\ell-1$ is coprime
to $\ell$, and a basis of rational classes gives the matching
upper degree by adjoining its positive roots over $\mathbb Q$.
This finite calculation is not an assumption about class
injection for composite exponents. Eight fixed-ratio
interval-union decompositions were also checked using
exact rational endpoints. The results are statements about
algebraic degrees and do not assert numerical, reconstruction,
or computational lower bounds for other representations.
