# Exact dyadic Fourier preprocessing without selecting a primitive root

The result is about **auxiliary finite fields and root-invariant Fourier identities**. It is not an algorithm for integer factorization, not a shortcut for the coupled Fourier sum, and not an algorithm for selecting a certified primitive root from a list.

## Theorem

Let $m=2^j$ for $j\ge 0$, $q=2^m$, $M=q+1$, and let $F=\mathbb F_{q^2}$. In deterministic $m^{O(1)}$ bit time, with no factorization of $M$ as input, one can construct a polynomial-basis model of $F$ and a multiset of at most $O(m^4)$ norm-one elements of $F$ such that **more than two thirds** of its entries have multiplicative order exactly $M$. The good proportion is $1-O(1/\log m)$ as $m\to\infty$. Repeated elements are counted with their list multiplicities. The algorithm does not label the good entries.

Consequently, let an exact deterministic procedure with a supplied $\zeta\in F$ return the same output $A$ at every $\zeta$ of exact order $M$. If the procedure is total and its bit cost is uniformly bounded by $B$ for every norm-one $\zeta$, replace the supplied primitive root by the entire menu and take the majority output. The composition returns $A$ exactly, with time $m^{O(1)}(B+1)$. This does not assert that $B$ is polynomial.

This uses [Victor Shoup, *Searching for primitive roots in finite fields*](https://www.shoup.net/papers/primroots.pdf) for the established short-prime-polynomial approach. Shoup already gives a polynomially enumerable source containing a primitive element of the full multiplicative group in small characteristic. The statement needed here is different: **a strict majority after projection to the Fermat-size norm-one group**, sufficient for exact readout without testing orders. We prove it directly with the same character-sum input and do not claim a new primitive-root search method or a new function-field estimate.

## 1. A field model in polynomial bit time

Start with $\mathbb F_2$ and trace-one element $t=1$. If $E/\mathbb F_2$ has an element $t$ with absolute trace $1$, then $U^2+U+t$ is irreducible over $E$: the image of $u\mapsto u^2+u$ is the trace-zero subspace, by telescoping the trace and comparing dimensions. On adjoining its root $\alpha$, the conjugate over $E$ is $\alpha+1$, so the new absolute trace of $t\alpha$ is $1$ by trace transitivity. Iterate $j+1$ times to get $F$ of degree $2m$ over $\mathbb F_2$. Each operation is recursive arithmetic on representations with $O(m)$ binary coordinates, using a fixed number of operations in the previous field per tower level, hence polynomial bit cost.

The last adjoined element $\theta$ is outside the unique subfield of index two. As $2m$ is a power of two, every proper subfield is contained in that subfield. Thus $\theta$ has degree $2m$. Its Frobenius orbit product
$
 f(T)=\prod_{i=0}^{2m-1}(T-\theta^{2^i})
$
is explicitly computable in polynomial bit time and yields $F=\mathbb F_2[T]/(f)$. This does not search for a high-degree irreducible polynomial or a primitive generator.

## 2. A short list with bounded character bias

For $m\ge16$ let $d$ be the least even integer with $2^{d/2}\ge32(2m+1)(m+1)$. It satisfies $4\le d<2m$: at $m=16$ it is $30$, and doubling $m$ increases $d$ by at most four. Enumerate all monic irreducible binary polynomials $P$ of degree $d$; the enumeration runs in polynomial bit time because $2^d=O(m^4)$, and each is tested by the standard Frobenius and polynomial-gcd criterion (see [Rabin 1980](https://doi.org/10.1137/0209024)). Let $I_d$ be their number. There are no zero residues $P\bmod f$.

For every nontrivial multiplicative character of $F^\times$, extend it to binary polynomials as a Dirichlet character modulo $f$. The logarithmic derivative of its $L$-function and Weil's function-field Riemann hypothesis give
$
 \left|\sum_{\deg A=d,\ A\ {\rm monic}}\Lambda(A)\chi(A)\right|
 \le (2m-1)2^{d/2}.
\tag{1}
$
This is the unconditional function-field bound, not an assumption of number-field GRH; see [Keating–Rudnick, §3.4, equations (3.29)–(3.33)](https://www.math.tau.ac.il/~rudnick/papers/KeatingRudnickIMRNfinal.pdf). The logarithmic coefficients with the trivial character give $\sum_{e\mid d} e I_e=2^d$; thus $eI_e\le2^e$ and $d I_d\ge2^d-2^{d/2+1}\ge 2^{d-1}$. Removing proper prime powers in (1) costs at most $\sum_{1\le e\le d/2}2^e<2^{d/2+1}$. Therefore
$
 \left|\frac1{I_d}\sum_{\deg P=d,\ P\ {\rm irreducible}}\chi(P\bmod f)\right|
 \le 2(2m+1)2^{-d/2}\le \frac{1}{16(m+1)}.
\tag{2}
$

## 3. Project to norm one and count the bad entries in the proof, not the algorithm

For each listed $P$ output $(P\bmod f)^{q-1}$, using repeated squaring. The map $u\mapsto u^{q-1}$ from $F^\times$ onto the norm-one subgroup is surjective, since $F^\times$ is cyclic of order $(q-1)M$. A nontrivial character of the latter group pulls back to a nontrivial character in (2).

For each rational prime $r\mid M$, the unique index-$r$ subgroup has indicator equal to the average of the powers of an order-$r$ character. Thus at most a fraction $1/r+1/(16(m+1))$ of list entries is in that subgroup. Every non-generator is in at least one of these subgroups. Now $2^m=-1\bmod r$ and $m$ is a power of two, so $\operatorname{ord}_r(2)=2m$ and $r\ge 2m+1$. For $m\ge2$, there are fewer than $(m+1)/2$ distinct prime divisors of $M$ because $M<2^{m+1}$ and every $r\ge5$. The union bound gives the following explicit upper bound for the bad fraction:
$
  \frac{m+1}{2(2m+1)}+\frac1{32}
  \le \frac3{10}+\frac1{32}<\frac13 .
\tag{3}
$
The sharper bound $\omega(M)\le(m+1)/\log_2(2m+1)$ gives the stated asymptotic fraction. No prime divisor of $M$ has to be found to construct the list: primes are used only in (3). The finitely many sizes $m<16$ can search their bounded fields for one valid root, testing the order by trial on a universal finite range, which contributes a constant to the asymptotic bit bound. This completes the theorem.

## 4. What can be aggregated without selecting a root

For $W,B:(\mathbb Z/M)^t\to F$, define $\widehat W_\zeta(s)=\sum_a W(a)\zeta^{s\cdot a}$ and likewise for $B$. The exact expression
$
 \sum_s \widehat W_\zeta(s)\widehat B_\zeta(-s)
   = \sum_a W(a)B(a)
\tag{4}
$
holds for **each** primitive $\zeta$: the omitted conventional normalization $M^t$ is $1$ in characteristic two. For an arbitrary norm-one $\zeta$ the left-hand expression is still defined but can contain aliases. This is exactly a setting for the menu majority. It works as well in any specified commutative $F$-algebra in which the output has a canonical exact representation and the computation remains total.

For example [Cinna Davis, *Exact Fourier evaluation of the whole bounded carry tensor*, §§6–7, equations (14)–(16)](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/research/carry-fourier-elimination.md#L245-L347) constructs the coefficient field and a certified root by $2^{O(m)}$ exhaustive preprocessing. At dyadic $m$, neither search is needed for its **root-invariant Fourier readout**: the field above and majority replace those searches with polynomial overhead and preserve the exact underlying value. The dyadic case includes the modulus exponent $m=4\cdot 2^{2s+1}$ in [Rudich–Rousseau's fixed $\mathtt{Transform}$ definition](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Transform.lean#L249-L255). For that fixed schedule $2^s=O(n^{1/4})$ for input bit length $n$, so the preparation is also polynomial in $n$. This is not an unchanged analysis for adaptive schedules with arbitrary non-dyadic $m$; the claimed bound is for the specified auxiliary size. Davis also has a different [prime-order preparation](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/research/prime-root-field-construction.md) when the *numerical* prime order is polynomially bounded. Here $M$ can be exponential in $m$ and composite.

Neither a root-sensitive point value $\widehat W_\zeta(s)$ nor a characteristic-zero integer multiplicity is recovered by taking these majorities. Equation (4) does not remove its exponentially large set of frequencies. The improvement is to the preparation and exact root-independent interface, not a claim about the cost of the full count.

## Small reproducibility checks

The code below checks the tower with an independent polynomial irreducibility test, and tests norm-one orders and root-invariant Fourier deltas on fixed small auxiliary fields. Its sample degrees are intentionally much smaller than the universal bound in §2; they are not the proof of the majority theorem. Trial division in the code is only for those fixed small auxiliary constants, to independently label good and bad roots for these checks.

```python
from functools import lru_cache
from random import Random

def trace_one(s):
    return 1 << (s-1)

@lru_cache(maxsize=200_000)
def tmul(s, x, y):
    if x < y:
        return tmul(s, y, x)
    if y < 2:
        return x if y else 0
    if s == 1:
        return x & y
    h = s//2
    m = (1<<h)-1
    a,b,c,d = x&m,x>>h,y&m,y>>h
    u,v,w = tmul(h,a,c),tmul(h,b,d),tmul(h,a^b,c^d)
    return u ^ tmul(h,v,trace_one(h)) ^ ((w^u)<<h)

def tower_minpoly(s):
    alpha = 1 << (s//2)
    a,f = alpha,[1]
    for _ in range(s):
        f = [0]+f if a==0 else [tmul(s,a,f[0])] + [f[i-1]^tmul(s,a,f[i]) for i in range(1,len(f))] + [f[-1]]
        a = tmul(s,a,a)
    assert a==alpha and set(f)<={0,1} and f[-1]==1
    return sum(b<<j for j,b in enumerate(f))

def red(x,f):
    while x.bit_length() >= f.bit_length():
        x ^= f << (x.bit_length()-f.bit_length())
    return x

def pmul(x,y,f):
    z=0
    while y:
        h=(y&-y).bit_length()-1
        y ^= 1<<h
        z ^= x<<h
    return red(z,f)

def gcd(x,y):
    while y:
        x,y=y,red(x,y)
    return x

def irred(f):
    n=f.bit_length()-1
    x=2
    for d in range(1,n+1):
        x=pmul(x,x,f)
        if d<=n//2 and gcd(f,x^2)!=1:
            return False
    return x==2

def ppow(x,n,f):
    p=1
    while n:
        if n&1:
            p=pmul(p,x,f)
        x=pmul(x,x,f)
        n>>=1
    return p

def primes_and_exponents(n):
    parts=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p
                e+=1
            parts.append((p,e))
        p+=1
    if n>1:
        parts.append((n,1))
    return parts

def twoadic_sum(x,n,f):
    # doubling carries powers and sums in parallel, no division
    h,v,u,k = 1,0,x,1
    while n:
        if n&1:
            v ^= pmul(h,k,f)
            h=pmul(h,u,f)
        k ^= pmul(u,k,f)
        u=pmul(u,u,f)
        n>>=1
    return h,v

for m,d in [(2,3),(4,5),(8,7),(16,8),(32,10)]:
    F=tower_minpoly(2*m)
    assert irred(F) and F.bit_length()==2*m+1
    M=(1<<m)+1
    exponents=primes_and_exponents(M)
    raw=[]
    for g in range(1<<d,1<<(d+1)):
        if irred(g):
            z=ppow(g,M-2,F)
            assert ppow(z,M,F)==1
            raw.append((z,all(ppow(z,M//p,F)!=1 for p,e in exponents)))
    assert 3*sum(b for z,b in raw)>2*len(raw)
    rng=Random(m)
    test=[0,1,M-1]+[M//p for p,e in exponents]+[rng.randrange(M) for _ in range(3)]
    for e in test:
        checks=[twoadic_sum(ppow(z,e,F),M,F)[1] for z,_ in raw]
        assert all(c in (0,1) for c in checks)
        assert (2*sum(checks)>len(checks))==(e==0)
    print(m,d,len(raw),sum(b for z,b in raw),len(test))
```
