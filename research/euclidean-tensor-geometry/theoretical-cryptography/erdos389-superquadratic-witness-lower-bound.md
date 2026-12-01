# A superquadratic necessary length for adjacent divisible products (Erdős #389)

**Research note with author checks. Not externally peer reviewed.** In [Erdős problem 389](https://www.erdosproblems.com/389), take $n,k\ge1$ and require
$
n(n+1)\cdots(n+k-1)\mid (n+k)(n+k+1)\cdots(n+2k-1).
$
There are absolute constants $c,\eta>0$ such that for every sufficiently large $n$, **every** $k$ satisfying this divisibility satisfies $k\ge c n^{2+\eta}$. This is only a necessary condition; it neither constructs a witness nor establishes existence for any new $n$.

## 1. Three published inputs and priority scope

- Faulkner, [*On a theorem of Sylvester and Schur*, J. London Math. Soc. 41 (1966), 107–110](https://doi.org/10.1112/jlms/s1-41.1.107). For $k\ge2$, if $p_k$ is the least prime greater than $2k$ and $m\ge p_k$, then $\binom{m}{k}$ has a prime factor at least $p_k$, with exceptions $(m,k)=(9,2),(10,3)$. See also the exact statement in [Erdős, *Some Problems in Number Theory*, p. 407](https://www.renyi.hu/~p_erdos/1971-23.pdf#page=3).
- Baker, Harman and Pintz, [*The difference between consecutive primes, II*, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1): for all large real $x$, $[x-x^{21/40},x]$ contains a prime. This is a baseline exponent input, not a claim of current best possible prime-gap exponent.
- Ramachandra, [*A Note on Numbers with a Large Prime Factor*, J. London Math. Soc. (2) 1 (1969), 303–306](https://doi.org/10.1112/jlms/s2-1.1.303), Theorem 1: for some absolute $\alpha<1/2$, every sufficiently large $x$ has an integer in $[x,x+x^\alpha]$ with a prime factor exceeding $x^{1/2+1/13}=x^{15/26}$. The original bibliographic record is checked, but the original full text was not accessible here. The all-$x$ sub-square-root statement with this precise large-prime exponent is expressly confirmed by [Schlage-Puchta, *The non-existence of universal Carmichael numbers*, p. 6 after Lemma 14](https://www.mathematik.uni-rostock.de/storages/uni-rostock/Alle_MNF/Mathematik/Strukturlehrstuehle/Algebra/papers/Elliptic.Carmichael.gesendet.pdf#page=6). No explicit value of $\alpha$ is needed. Increasing $\alpha$ if necessary we take $0<\alpha<1/2$.

The adjacent-block factorial ratio and its valuation criterion are classical; see [Ulas, *A note on Erdős–Straus and Erdős–Graham divisibility problems* (2013), Theorem 2.1](https://doi.org/10.1142/S1793042112501497), with indexing corresponding to his start $n+1$. Its equivalent digit-sum form and some positive and negative families are discussed there. The addition below is a direct large-prime obstruction in the last part of the left block, and its uniform superquadratic size consequence for every putative witness. We do not claim priority beyond the sources inspected.

## 2. A one-prime obstruction

Write $s=n-1$, $t=s+k$. The ratio of the right-hand product to the left-hand product is
$
Q(s,t)=\frac{s!\,(2t-s)!}{(t!)^2}.
$
If a prime $p$ satisfies
$
p>s,\qquad p^2>2t-s,\qquad 0\le t\bmod p<s/2,
\tag{1}
$
then $v_p(Q(s,t))=-1$. In fact, let $t=ap+r$, $0\le r<p$. All higher prime powers in Legendre's formula vanish by the second condition. The first gives $\lfloor s/p\rfloor=0$; the first and third give $-p<2r-s<0$, so $\lfloor(2t-s)/p\rfloor=2a-1$. Subtracting $2\lfloor t/p\rfloor=2a$ proves the claim.

Equivalently a prime factor $p>\max(s,\sqrt{2t-s})$ of **any integer** $m$ with $t-s/2<m\le t$ obstructs the divisibility. Indeed, $r=t-m$ then satisfies $0\le r<s/2<p$. The condition $p^2>2t-s$ is not a formality: if it is dropped, higher-power terms may cancel the deficit. For instance $s=1,t=6,p=2$ has $r=0$, first-level deficit $-1$, but $v_2(Q(1,6))=0$. Likewise $p>s$ cannot simply be weakened to $p\ge s$: take $s=p=3,t=4$, where $p^2>2t-s$, $r=1<s/2$ and the valuation is zero.

## 3. No small witnesses, and a preliminary lower bound

There is no witness $k\le n/2$ for all sufficiently large $n$. For $k=1$ the condition is $n\mid n+1$, hence $n=1$. For $2\le k\le n/2$, $t=n+k-1\ge3k-1$, so $t\ge p_k$ for large $k$ by the prime number theorem; for the finitely many smaller $k$, $t\ge p_k$ for all large $n$. Faulkner's theorem supplies a prime $p>2k$ dividing $\binom tk$, and hence the left-hand product, once the two finite exceptions are excluded by taking $n$ large. The span from the first to the last integer in the two blocks is only $2k-1$, so there is at most one multiple of $p$ in their union. The right-hand product is not divisible by $p$. This proves the exclusion.

Now put $b=\lfloor s/4\rfloor$. If $t^{21/40}\le b$, Baker–Harman–Pintz gives a prime $p\in[t-t^{21/40},t]\subseteq[t-b,t]$. Here $k>n/2$ and $t\ge3s/2$ for large $n$, so $p\ge t-b>s$; moreover $p^2>2t-s$ since $b\le t/4$ and $t\to\infty$. This contradicts §2, as $t-p\le b<s/2$. Thus every witness satisfies
$
t^{21/40}>b,\qquad t\gg s^{40/21}.
\tag{2}
$

## 4. Change from primes to sufficiently large prime factors

Let $x=t-b$, so $x\asymp t$ and in fact $x/t\to1$ along the putative witnesses by (2). If $t^\alpha\le b$, then Ramachandra supplies an integer $m\in[x,x+x^\alpha]\subseteq[t-b,t]$ with prime factor $p>x^{15/26}$. The strict exponent $15/26>1/2$ implies $p^2>2t-s$ for large $n$. Also
$
x^{15/26}\gg s^{(40/21)(15/26)}
=s^{100/91},
$
which eventually exceeds $s$, uniformly over the witness range. This is exactly the other large-prime threshold in (1): merely knowing $p>\sqrt t$ at the preliminary exponent would not suffice. Since $t-m\le b<s/2$, §2 rules out this $m$. Therefore $t^\alpha>b$ for every witness and all sufficiently large $n$. We conclude $t\gg n^{1/\alpha}$, whence $k=t-s\gg n^{1/\alpha}=n^{2+\eta}$ with $\eta=1/\alpha-2>0$.

The three scales play different roles: the Faulkner prime need not exceed $s$, since it is excluded by the whole-block length; at the middle scale a prime integer itself is available in the terminal subinterval; at the last scale an integer with one sufficiently large prime factor suffices. Integrality is not equated with the absence of the obstruction in (1).

## 5. Finite exact consistency checks

For every $1\le s\le50,\ s<t\le320$, the integral-ratio predicate from all Legendre sums was compared against literal factorial quotient divisibility using exact integers, in 14,725 cases. There were 64 integral cases in this rectangle. For all 79,661 triples $(s,t,p)$ in the same rectangle satisfying (1), the exact prime valuation was $-1$, and no integral quotient occurred in a flagged pair. Both boundary examples in §2 were verified exactly. These checks illustrate the local obstruction only; the large-$n$ lower bound uses all three cited theorems.
