# Upper-endpoint power divisors and exact multiplicity peeling

An application of the published Harvey–Hittmeir interval theorem, not a new lattice algorithm. All statements concern abstract integers. There is no generic factorization bound here, and no implementation of the interval algorithm or input-facing factoring tool.

## 1. What can be found from the bare input

Fix an integer $C\ge1$. For the sole input $N\ge2$, let $n$ be its binary length and $B=(n+2)^C$. When considering a divisor $M$ of $N$, keep this original $B$. For $M\ge2$ consider the pairs
$$
 (a,r),\qquad a>1,\quad 2\le r\le\lfloor\log_2 M\rfloor,\quad
 a^r\mid M,\qquad M/a^r\le B^r.
\tag{1}
$$
Neither $a$ nor $r$ is given. The cofactor $M/a^r$ is arbitrary: it need not be prime, smooth, of comparable size to $a$, or coprime to it.

**Theorem 1.** With $M=N$, all pairs (1) can be listed in deterministic $n^{O_C(1)}$ bit time. This applies just as well to any explicitly obtained $M\le N$ with the same $B$. A nonempty list immediately gives a verified proper divisor $a$ of $M$. This is not the unrestricted problem of finding $r$-power divisors; it searches only the high end of the possible base range.

**Theorem 2.** Call a prime-power block $p^e$ of a composite $M$ removable if $p\le B$, or if
$$
 e\ge 2,\qquad M/p^e\le B^e,
\tag{2}
$$
where $e=v_p(M)$ is the full multiplicity. A prime or $1$ is terminal. The class of $N$ which can reach a terminal by successive legal removals is recognizable in deterministic $n^{O_C(1)}$ bit time, and on membership the same procedure returns the complete prime factorization. The prime factors, their multiplicities, and a successful order are not auxiliary inputs.

This class strictly extends the elementary class in which the $B$-rough part of $N$ has at most one distinct prime. It still does not contain squarefree integers with two primes greater than $B$.

## 2. The localized interval estimate, with the cutoff charged

Use [Harvey and Hittmeir, *A deterministic algorithm for finding $r$-power divisors*, Proposition 3.2](https://arxiv.org/pdf/2202.12401). For integers $T<T'\le M^{1/r}$ with $T\ge4^{\sqrt{(\log_2 M)/r}}$ and $r\le\log_2 M$, it finds the $r$-power bases in $[T,T']$ in time
$$
 O_\epsilon\!\left(\left[\frac{T'-T}{T}
       M^{\theta(1-\theta)/r}+1\right]
       \frac{(\log_2 M)^{9+\epsilon}}{r^2}\right),
 \qquad \theta=\frac{r\log_2 T}{\log_2 M}.
\tag{3}
$$
The exponent of $M$ in (3) can be written as
$$
 M^{\theta(1-\theta)/r}=(M^{1/r}/T)^\theta .
\tag{4}
$$
Their global search covers also the costly middle range. Condition (1) means $a\ge M^{1/r}/B$, so only the upper band is needed.

For each $r$ compute the exact integer $U=\lfloor M^{1/r}\rfloor$ by binary search and compare powers. If $U\le2^{16}B^2$, test every $2\le a\le U$ by exact divisibility and (1). This is polynomial in the original length; it is not being mistaken for a polynomial in $\log B$.

Otherwise take $T_0=\lfloor U/B\rfloor$. To verify the precondition, set $x=(\log_2 M)/r$. Then $x>16+2\log_2 B$, $U\ge 2^{x-1}$, and $T_0\ge U/(2B)$. Hence
$$
 \log_2 T_0 \ \ge\ x-2-\log_2 B \ >\ x/2+6 \ \ge\ 2\sqrt x .
\tag{5}
$$
The last inequality uses $x\ge16$. Cover $[T_0,U]$ by repeated doubling intervals $[T,\min(2T,U)]$, with $T$ always the current integer left endpoint. There are $O(1+\log B)$ intervals. All left endpoints are at least $T_0$, and $M^{1/r}/T\le4B$; thus (4) is at most $4B$ for $0\le\theta\le1$. Call (3) on those intervals and retain exactly the pairs satisfying (1), including equality. The search contains every possible $a$ in (1). Duplicate endpoints can be merged; nothing depends on real-log computations in the implementation of the selection of intervals.

The contribution of the large-band calls over every $r$ for a single $M$ is $O_\epsilon(B(1+\log B)n^{9+\epsilon})$, using $\sum_{r\ge2}r^{-2}<\infty$. Integer roots, the at most $n$ small-range sweeps of size $2^{16}B^2$, and all exact checks are polynomial in $n$ as well. This proves Theorem 1. It invokes the source's *uniform local interval* estimate, not an informal fixed-$r$ $M^{o(1)}$ factor.

For intuition about the extent of the promise, at a true witness let $u=\log_2 a$, $v=(\log_2(M/a^r))/r$. The logarithm of the source exponent in (3) at this scale is $uv/(u+v)$, which lies between $\tfrac12\min(u,v)$ and $\min(u,v)$. These are only statements about that expression. They give no lower bound for finding a divisor and no completeness outside the band in (1).

## 3. Complete recognition of the deletion-closed class

At current $M$, stop if it is $1$, or append it if it is prime. Use [Agrawal–Kayal–Saxena](https://annals.math.princeton.edu/2004/160-2/p12) for the deterministic polynomial-bit primality guarantee. Otherwise identify small prime factors $p\le B$ by direct testing. If none exists, run Theorem 1 and retain only prime bases. A listed $(p,r)$ proves $e=v_p(M)\ge r$ and $M/p^e\le M/p^r\le B^r\le B^e$. Conversely every block allowed by (2) gives the listed pair $(p,e)$. We can therefore decide whether any removable block exists, and remove any one. Check $e$ by exact division. If no block exists and the residual is composite, report nonmembership, not primality.

The greedy choice needs no backtracking. Suppose a successful order exists and a legal block is removed earlier than its place in that order. Deleting this block from the order can only decrease all the relevant residual cofactors at earlier stages. Later stages are unchanged. If the deleted block was the final large prime, the resulting order ends no later than before. The positive inequalities defining legal steps thus still hold for the resulting order. Conversely, a completed greedy run is itself a certificate of membership. There are at most $n$ removals, so Theorem 2 follows.

For an equivalent structural test if the prime powers are already known, discard all $p\le B$, give a remaining block with $e\ge2$ capacity $(Bp)^e$, and give an exponent-one block capacity $0$. Sort in nonincreasing capacity. Every nonfinal suffix product must be at most the capacity of its first block. This is necessary by the same deletion argument with the largest capacity (a legal block exists exactly when the largest is legal), and sufficient by following the sorted order. The factorization algorithm does not need these unknown capacities; they describe the class, not an input. Closure is under deleting whole prime-power blocks with the original $B$, not under arbitrary reductions of multiplicities.

## 4. Strict inclusion and scope in the natural counting measure

Every $N$ with at most one distinct prime above $B$ is in the class: remove small primes, and the residual is either terminal or has a legal last power. The inclusion is strict even for numbers with no prime factor bounded by any fixed polynomial in the bit length. For an unbounded integer $j$, take primes
$$
 2^{j^3}<p<2^{j^3+1},\qquad
 2^{j\lfloor\log_2 j\rfloor}<q<2^{j\lfloor\log_2 j\rfloor+1}
$$
whose existence follows from Bertrand's postulate. Put $N=p^j q$. Then $n\sim j^4$ and for $C\ge1$ we have $q\le B^j$ eventually. Both primes exceed $n^A$ eventually for every fixed $A$, and $p/q\to\infty$. Thus the repeated factor is found without assuming balanced factors, bounded numerical bases, a formula generating either prime, or its exponent as auxiliary data. The earlier balanced discussion in Harvey–Hittmeir §§1–3 and in Boneh–Durfee–Howgrave-Graham is naturally related; the local lattice tool (3) is their result. The increment here is the bare-input range selection and exact recursive recognition for an unbalanced, arbitrary-cofactor promise, not priority for repeated-divisor search.

For completeness, for fixed $C$ the number of such peelable $N\le X$ is
$$
 (e^\gamma C+o(1))\,\frac{X\log\log X}{\log X},
\tag{6}
$$
Here $\gamma$ is Euler's constant and the logarithms in (6) are natural. This leading term is already contributed by the elementary at-most-one-large-prime baseline. The new inputs beyond that baseline number at most $O_C(X/(\log X)^C)$. Indeed an added input must have a repeated prime greater than its $B(N)$, since after small-prime removal it still has at least two distinct large primes. For $N\ge\sqrt X$ use $B(N)\gg_C(\log X)^C$, sum $X/p^2$ over those primes, and bound the rest by $\sqrt X$. This gives the additional-count bound without a conjecture about primes.

To compute the baseline main term, first hold a threshold $b\asymp(\log X)^C$ fixed for $N\le X$. Apart from $O(X/b)$ integers with any repeated prime $p>b$, a baseline integer is either $b$-smooth or $ap$ with $a$ $b$-smooth and $p>b$ prime. Such products $ap$ are counted uniquely. Put $s=1/(4C)$ and $Y=\exp(\sqrt{\log X})$. The finite Euler product
$$
 \prod_{p\le b}(1-p^{-1+s})^{-1}
       = \exp(O_s(b^s))
$$
has this bound by taking a logarithm and majorizing the sum over primes by the sum over all integers up to $b$. In particular the number of $b$-smooth integers at most $X$ is at most $X^{1-s}\exp(O_s(b^s))$, and the reciprocal tail over $b$-smooth $a>Y$ is at most $Y^{-s}\exp(O_s(b^s))=o(1/\log X)$. Even allowing $X/a$ primes at each such $a$ makes the tail negligible.

For $a\le Y$, the [prime number theorem](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf) gives
$$
 \pi(X/a)=(1+o(1))\,\frac{X}{a\log X}
$$
uniformly, since $X/a\to\infty$ and $\log(X/a)/\log X\to1$ uniformly. Subtracting $\pi(b)$ for each $a\le Y$ costs at most $bY$, also negligible. The sum of $1/a$ over the kept $b$-smooth values is $\prod_{p\le b}(1-p^{-1})^{-1}+o(1)$, which by [Mertens's product theorem](https://eudml.org/doc/148244) is $(e^\gamma+o(1))\log b$. This proves (6) for the fixed-threshold baseline. The terms $O(X/b)$ and the smooth count are both of smaller order, since $C\ge1$. For the original varying $B(N)$, discard $N<\sqrt X$ at cost $\sqrt X$ and sandwich the fixed thresholds $(\tfrac12\log_2 X+O(1))^C\le B(N)\le(\log_2 X+O(1))^C$. Both have $\log b=C\log\log X+O_C(1)$. The earlier count of added inputs is again of lower order. Hence there is no leading-density improvement even though the solvable class strictly increases.

## 5. Fixed arithmetic tests

The checks below exercise exact band coverage (including the endpoint $M/a^r=B^r$), integer bounds for the source proposition, and the greedy equivalence against exhaustive orders on fixed synthetic exponent lists. These checks do not implement or benchmark the Harvey–Hittmeir subroutine; its correctness and cost are cited from the primary paper. No external instance is read.

```python
from functools import lru_cache
from math import prod
from random import Random

def floor_root(n,r):
    lo,hi=0,1 << (1 + n.bit_length()//r)
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**r<=n:
            lo=mid
        else:
            hi=mid
    return lo

def windows(m,r,B):
    U=floor_root(m,r)
    if U<=2**16*B*B:
        return U,[]
    T=U//B
    intervals=[]
    while T<U:
        V=min(U,2*T)
        intervals.append((T,V))
        T=V
    return U,intervals

e=0
for a in [2**70+13,2**103+17,2**141+119,2**179+1]:
    for r in [2,3,4,7,16,45,80]:
        for B in [3,5,33,137]:
            for q in [1,B**r-1,B**r,B**r+1]:
                m=a**r*q
                U,ix=windows(m,r,B)
                assert ix and U>=a>1
                assert len(ix)<=2+B.bit_length()
                assert ix[-1][1]==U 
                for T,V in ix:
                    assert T<V<=2*T and V**r<=m
                    assert m<=(4*B*T)**r
                    assert r*(T.bit_length()-1)**2>=4*m.bit_length()
                if q<=B**r:
                    assert any(t<=a<=v for t,v in ix)
                e+=1

def acceptable(M,p,k,B):
    return p<=B or k>=2 and M//p**k<=B**k

def exhaustive(blocks,B):
    @lru_cache(None)
    def go(mask):
        if mask.bit_count()<=1:
            return True
        M=prod(p**k for j,(p,k) in enumerate(blocks) if mask>>j&1)
        return any(acceptable(M,p,k,B) and go(mask^(1<<i))
                   for i,(p,k) in enumerate(blocks) if mask>>i&1)
    return go((1<<len(blocks))-1)

def greedy(blocks,B,last):
    s=list(blocks)
    while len(s)>1:
        M=prod(p**k for p,k in s)
        idx=[i for i,(p,k) in enumerate(s) if acceptable(M,p,k,B)]
        if not idx:
            return False
        s.pop(idx[-1] if last else idx[0])
    return True

def canonical(blocks,B):
    s=sorted((p,k) for p,k in blocks if p>B)
    s.sort(key=lambda z:(B*z[0])**z[1] if z[1]>=2 else 0,reverse=True)
    return all(acceptable(prod(q**l for q,l in s[i:]),p,k,B)
               for i,(p,k) in enumerate(s[:-1]))

rng=Random(8347)
count=positive=negative=0
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
for _ in range(800):
    b=rng.choice([3,5,10,16,33])
    blocks=[(p,rng.randrange(1,1+rng.randrange(2,10))) for p in rng.sample(primes,rng.randrange(2,8))]
    res=exhaustive(blocks,b)
    assert res==greedy(blocks,b,False)==greedy(blocks,b,True)==canonical(blocks,b)
    positive+=res
    negative+=not res
    count+=1
print(e,"endpoint cases;",count,"peeling cases;",positive,"yes;",negative,"no")
```
