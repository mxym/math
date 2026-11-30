# Local realizability and coverage of a supplied elliptic order certificate

## Source and scope

Section 8.1, Theorem 5 and Corollary 1 of [Vitto, IACR ePrint 2021/1610, version dated 2024-01-14](https://opencryptology.org/2021/1610/versions/20240114T061328Z.pdf#page=17) apply the Goldwasser–Kilian order argument to rule out too many prime factors of an integer. The condition is on **supplied** elliptic-curve data, not on the bare integer. In the 2024 version Theorem 5 states a bound on distinct factors; the estimate used in its proof bounds factors counted **with multiplicity**. For the prime-order semiprimality case that stronger reading is also explicit in [the abstract of the later ePrint 2026/2620](https://opencryptology.org/2026/2620). It is not a novelty claim here or a defect in the stated semiprimality conclusion.

The main additions below are a converse for **existence** of a common order witness, an exact finite prime-support description, and its density including the leading constant as the prescribed order grows. Only the certificate's forward mathematical meaning is analyzed. No search for witnesses, divisors, point counts for unknown residue fields, or generating or recovery procedure is provided. In particular, this is not an analysis of the other sections of either paper.

## 1. Fixed-input certificate and its multiplicity conclusion

Let $N>1$ be an integer with $\gcd(N,6)=1$. A short Weierstrass model $E:y^2=x^3+Ax+B$ over $\mathbb Z/N\mathbb Z$ is required to have unit discriminant. An order-$M$ witness for an integer $M\ge2$ is an affine section $P=(x:y:1)$ with $[M]P=O$ whose reduction has **exact** order $M$ at every prime $p\mid N$. The order check in the source uses points annihilated by distinct certified primes; one can equivalently sum those points for the squarefree order, since orders that are relatively prime remain so in every fibre. For general $M$ the local exact-order assertion means that none of $[M/\ell]P$ is the identity in any residue field for each prime $\ell\mid M$. It is not enough that these multiples are nonidentity somewhere. The prime divisors used in that check are those of the **supplied order**, which must themselves be justified, not those of the integer under certification.

For any prime factor $p$, good reduction and local order give
$$
M\mid \#E(\mathbb F_p),
\qquad M\le(\sqrt p+1)^2.
$$
Thus if $m\ge2$ and $M>(N^{1/(2m)}+1)^2$, each prime factor exceeds $N^{1/m}$. If $\Omega(N)\ge m$, choose $m$ factors from the multiset with multiplicity. Their product exceeds $N$ but divides $N$, a contradiction. Therefore $\Omega(N)\le m-1$. For $m=3$, a separate compositeness condition gives $\Omega(N)=2$; a separate nonsquare condition makes the two primes distinct, if that is part of the meaning of semiprime. Merely having at most two *distinct* primes, even if composite and nonsquare, would not suffice.

The numerical comparison need not depend on a floating-point radical. It is equivalent to $(\sqrt M-1)^{2m}>N$. Write $(M+1-2\sqrt M)^m=U-V\sqrt M$ with nonnegative integers $U,V$ by binomial expansion (or multiplication in the formal quadratic ring, which also works for square $M$). It suffices to check $U-N>0$ and $(U-N)^2>M V^2$. Indeed $V\ge0$ and the first sign check is necessary before squaring. For $m\le\lceil\log_2(N+1)\rceil$ the integers needed have $O(m\log M+\log N)$ bits, since $U+V\sqrt M=(\sqrt M+1)^{2m}$. Exact arithmetic therefore gives polynomial bit cost in the lengths of the two integers for this comparison. For larger $m$ the conclusion $\Omega(N)\le m-1$ already holds without a certificate. This counts only the numerical threshold check, not finding witness data or justifying auxiliary primality claims.

## 2. Exact converse for a free choice of curve and prime-to-modulus order

Fix $M\ge2$, and define the allowed-prime set
$$
\mathcal P_M=\left\{p\text{ prime}:p\ge5,\ p\nmid M,\ 
[p+1-\lfloor2\sqrt p\rfloor,\ p+1+\lfloor2\sqrt p\rfloor]
\cap M\mathbb Z\ne\varnothing\right\}.
$$
There exists an order-$M$ witness with $\gcd(N,6M)=1$ and an otherwise freely chosen short Weierstrass model if and only if every prime factor of $N$ belongs to $\mathcal P_M$. In particular, writing $r_M=\min\mathcal P_M$, the strongest uniform bound on the multiplicity count for these certificates on $2\le N\le X$ is exactly $\lfloor\log X/\log r_M\rfloor$ whenever $X\ge r_M$. This statement is existential: it does not presume the factors of $N$ or the value $r_M$ are given to a verifier.

Necessity was proved in §1. For sufficiency, take an integer $h$ in the stated interval divisible by $M$. It is positive. With $t=p+1-h$ we have $|t|\le2\sqrt p<p$ for $p\ge5$. If $t\ne0$, [Waterhouse, Theorem 4.1](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf) gives existence of the isogeny class, and [Voloch, Theorem and Lemma 1](https://www.numdam.org/item/10.24033/bsmf.2107.pdf) give a cyclic group of order $h$ among its realizations. If $t=0$ and $p\equiv1\bmod4$, Waterhouse gives existence; the usual elliptic group form $C_u\times C_v$, $u\mid v$, $u\mid p-1$, then forces $u=1$: $u\mid\gcd(p-1,p+1)=2$ and $4\nmid p+1$. The stated restriction on $u$ follows from full rational $u$-torsion and the Weil pairing for the prime-to-$p$ part, with the characteristic part of rank at most one. If $t=0$ and $p\equiv3\bmod4$, use $y^2=x^3+x$. The quadratic-character sum cancels between $x$ and $-x$, giving $p+1$ points, and $x(x^2+1)$ has exactly one root in $\mathbb F_p$. The same restriction on $u$ then rules out $u=2$. This handles all prime fields in the definition. The realizability theorem is not a claim that every **supplied** curve of the right cardinality has the required order for composite $M$, still less that every curve realizes that cardinality.

For each $p^e\parallel N$, choose such a residue curve and a point of exact order $M$ on it. The residue coefficients have short Weierstrass lifts with unit discriminant. For any such lift, $E(\mathbb Z/p^e)\to E(\mathbb F_p)$ is onto by smoothness, and its kernel $K$ is a finite $p$-group: each additional level has a fibre of size $p$, by the one-dimensional tangent space. The map $[M]$ is an automorphism of $K$. It follows that reduction maps the $M$-torsion bijectively: the error $[M]R$ of any point above an $M$-torsion residue is in $K$ and there is precisely one correction in $K$ with this $[M]$-image. Reduction therefore preserves the exact order of a torsion lift. Its affine chart is unchanged since the residue is not the identity. The Chinese remainder theorem gives the global curve and section, simultaneously affine in all factors. This is an existence argument for **prime-to-modulus** order; in residue characteristic dividing $M$ the kernel argument cannot be used. Nor does it assert that an arbitrary submitted curve has a witness whenever its modulus passes the interval condition.

The extremal count follows because every allowed prime is at least $r_M$. Conversely every power of $r_M$ admits the witness by the same argument, so the largest such power below $X$ attains equality. The set is nonempty, for example by the cofinite-prime statement in §3.

## 3. Density of the existence predicate, not of semiprimality proofs

Let $\mathcal B_M$ be the complement of $\mathcal P_M$ among the primes. For $p>M^2$ the integer Hasse interval contains at least $M$ consecutive integers, $p\ge5$ and $p\nmid M$. Thus $\mathcal B_M\subseteq\{p\le M^2\}$. For **fixed** $M$, the density among all integers is exactly
$$
\delta_M=\prod_{p\in\mathcal B_M}(1-1/p).
$$
Indeed the existence predicate of §2 is avoidance of a finite set of prime divisors, so its count up to $X$ is $X\delta_M+O(2^{|\mathcal B_M|})$ by finite inclusion-exclusion. The density of $N>1$ is of course unchanged by the convention at $N=1$.

As $M\to\infty$ through **all integers**,
$$
\delta_M=\frac{e^{-\gamma}}{2\log M}
\left(1+O\left(\frac1{\log M}\right)\right). \tag{1}
$$
To see the constant, compare with the product over all primes up to $M^2$. The ratio is the product of $(1-1/p)^{-1}$ over the allowed primes at most $M^2$. If such a prime $p$ has a multiple $kM$ in its Hasse interval, then $1\le k\le2M$ and, for sufficiently large $M$,
$$
p\in[(\sqrt{kM}-1)^2,(\sqrt{kM}+1)^2].
$$
Indeed the Hasse inequality is equivalent to $\sqrt p$ differing by at most one from $\sqrt{kM}$ after rearranging the two bounds; all numbers considered here have square roots bigger than one. This interval has length $4\sqrt{kM}$ and lower endpoint at least $kM/4$ for $kM\ge4$. The short-interval upper bound [Montgomery–Vaughan 1973, Theorem 2, (1.12)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3), applied with endpoint padding of at most two, gives $O(\sqrt{kM}/\log(kM))$ primes in the interval. Hence
$$
\sum_{\substack{p\le M^2\\p\in\mathcal P_M}}\frac1p
\ \ll\ \sum_{k\le 2M}\frac1{\sqrt{kM}\log(kM)}
\ \ll\ \frac1{\log M}.
$$
No overlap correction is needed in this upper bound. The logarithm of the product ratio is consequently $O(1/\log M)$, and [Mertens' prime product theorem](https://doi.org/10.1515/crll.1874.78.46) in its classical $1+O(1/\log x)$ form, at $x=M^2$, gives (1). The excluded small characteristics and factors of $M$ are already in $\mathcal B_M$ and must **not** be removed again from this product.

These are two separate limits: count integers with a fixed order $M$, then vary that prescribed order in the resulting density. They do not give a uniform count for orders comparable with a power of $N$. Furthermore, for fixed $M$ and fixed $m$ the threshold in §1 leaves only finitely many $N$, namely $N<(\sqrt M-1)^{2m}$. Formula (1) is for existence of the order witness, not for meeting that threshold, for semiprimality, or for producing a witness in polynomial time. There is no contradiction between a positive density in the first sense and a zero density in the second.

## 4. Fixed finite checks

For $M=13$, the least allowed prime is $7$. For instance, $y^2=x^3+3$ has $13$ points over $\mathbb F_7$; the different curve $y^2=x^3+x$ has $8$. The former supports an order-$13$ witness over every $7^e$, while the latter does not support one even over $\mathbb F_7$. The nonsquare $7^3$ has a witness and $\omega=1$, but $\Omega=3$; it does not meet the strict order threshold for $m=3$. A separate toy is $329=7\cdot47$, with order $13$ locally possible (e.g. the short model with coefficients $(1,6)$ has $52$ points over $\mathbb F_{47}$). For this toy the real-valued $m=3$ threshold also fails, but the exact allowed-prime bound $329<7^3$ yields $\Omega\le2$ from the order-witness premise. These are fixed examples, not routines for processing arbitrary moduli.

The self-check below only counts points on explicitly supplied small fields and checks bounded interval and density identities.

~~~~python
from fractions import Fraction
from math import gcd, isqrt

def field_count(p, a, b):
    assert (4*a**3 + 27*b**2) % p
    return 1 + sum((y*y-x**3-a*x-b) % p == 0
                   for x in range(p) for y in range(p))

assert [field_count(*z) for z in ((7,0,3), (7,1,0), (47,1,6))] == [13,8,52]
assert isqrt(4*5)+5+1 < 13
assert 7*47 == 329 < 343 == 7**3
U, V = 4928, 1280  # (14-2sqrt(13))^3 = U-Vsqrt(13)
assert (U-329)**2 < 13*V*V and U > 329
assert (U-343)**2 < 13*V*V and U > 343
assert (U-49)**2 > 13*V*V and U > 49

checked = 0
for m, fixture, mass in (
    (2, (2,3), Fraction(1,3)),
    (3, (2,3), Fraction(1,3)),
    (6, (2,3), Fraction(1,3)),
    (13, (2,3,5,13), Fraction(16,65)),
    (24, (2,3,5,7,11,13), Fraction(192,1001)),
):
    bad = []
    for p in range(2, m*m+1):
        if any(p%a == 0 for a in range(2, isqrt(p)+1)):
            continue
        w = isqrt(4*p)
        lo, hi = p+1-w, p+1+w
        hit = hi//m > (lo-1)//m
        assert hit == any(h % m == 0 for h in range(lo, hi+1))
        if p < 5 or m % p == 0 or not hit:
            bad.append(p)
        checked += 1
    assert tuple(bad) == fixture
    q = 1
    for p in fixture:
        q *= p
    assert Fraction(sum(gcd(r,q) == 1 for r in range(q)), q) == mass
print("PASS: 3 fixed field counts; 3 threshold checks;", checked,
      "fixed prime intervals; 5 complete-period measures")
~~~~
