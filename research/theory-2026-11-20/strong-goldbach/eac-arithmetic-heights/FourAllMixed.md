# Four labels, four mixed rows up to $10^{27}$

**Computational Theorem 10.** For each even $4\le N\le10^{27}$ there is no [Bożek exceptional autonomous component](https://arxiv.org/pdf/1909.09900) on four vertices with all four rows mixed. In fact, among the corresponding formal systems on pairwise coprime odd labels greater than 1, if the two smallest labels are prime, exactly 18 systems survive up to relabelling. In all 18 the two larger labels are composite. The calculation uses elementary congruences and finite integer operations. It is independent of the $abc$ preprint.

Consequently the [score in Theorem 6](PrimeTensor.md), when used on any such four-label formal system in this interval, satisfies $S\ge1$, and $S\ge2$ when the two smallest labels are prime. This inference uses the local functional rules for the score. The numerical exclusion itself uses none of them.

This concerns four rows each having at least two **distinct** output labels. Four-vertex systems with either two or three mixed rows, and larger components, are outside this computation. Compare [the earlier four-label asymptotic bound](../EACFourLabels.md) and [the three-label finite search](FiniteRange.md).

## 1. An all-size incidence bound

Order $k$ distinct pairwise coprime odd labels greater than 1 as $p_1<\cdots<p_k$. Assume $U_i=N-p_i$ is a monomial on these labels, no label divides its own row and all labels are used. Write $r_i$ for the number of distinct labels used in row $i$. For $1\le\ell\le k$,
$$
                     \sum_{i=1}^\ell r_i\le k-1+\binom\ell2.         \tag{1}
$$
For $j>\ell$, label $p_j$ divides at most one of the first $\ell$ rows, by subtraction. For $2\le j\le\ell$ it divides at most one earlier row and at most $\ell-j$ later rows in the prefix. The smallest label occurs at most $\ell-1$ times. This gives (1).

Let $r=\min_i r_i$. Taking $\ell=r$ shows $k\ge1+r(r+1)/2$. At equality, $\ell=r+1$ also gives equality in (1). In particular each of the first $r+1$ rows uses exactly $r$ labels, and every label $p_j$ with $j\le r+1$ occurs in each later row of that prefix. This forces
$$
        p_{j+1}-p_j\ \ge\ 2\prod_{i<j}p_i,\qquad 2\le j\le r.
$$
Indeed all those earlier labels divide both rows. The four-label problem is the equality case $r=2$.

## 2. Determining the four rows

Name the largest label $d$. It divides a unique row with source $a$, by subtraction and the assumption of column coverage. Call the remaining two labels $b<c$. The rows with sources $b,c$ must use $a,c$ and $a,b$ respectively. Hence $a\mid c-b$ and $a<c$. Since $c$ divides the row with source $b$, it cannot divide the row with source $a$ as well. Thus $a,b$ are the two smallest in some order, and
$$
 N=a+b^e d^f=b+a^g c^h=c+a^i b^j,                                   \tag{2}
$$
with six positive exponents. Also $N-d$ must be supported on $a,b,c$ and use at least two of them.

As $b\mid c-a$ and $a\mid c-b$, coprimality gives
$$
 c=a+b+u ab,\qquad u\ge1\text{ odd}.
$$
A negative $u$ is impossible since $ab>a+b$, and $u=0$ has the wrong parity. Reducing (2) modulo $b$ gives $a\equiv a^{g+h}\pmod b$. Put $t=g+h$. We obtain
$$
 b\mid a^{t-1}-1,\qquad a^t b^h<N.                                  \tag{3}
$$

**The case $t=2$ never occurs.** Here $g=h=1$, so $b\mid a-1$ and $b<a$. Now $b^e d^f=N-a=ac+b-a<ac$ and $d>c>a$. Thus $f=1$ and $L=b^e<a$. If $a\mid N-d$, then $d\equiv b\pmod a$. The equality $N=a+Ld$ implies $L\equiv1\pmod a$, impossible since $1<L<a$. Otherwise $N-d$ must use both $b$ and $c$. Thus $d\equiv b\pmod c$ and $c\mid a+(L-1)b$. The latter number is positive and smaller than $a+ab<c$. This exhausts the two alternatives at every height.

## 3. A bounded search with no outer loop over centers

For $X=10^{27}$ let $B=\lfloor(X/3)^{1/3}\rfloor$. In this paragraph assume only $a,b$ are prime. Use [four_mixed.cpp](four_mixed.cpp).

1. Enumerate odd primes $a\le B$ and $t\ge3$ with $3a^t\le X$. By (3) enumerate odd prime divisors $b\le C=\lfloor X/a^t\rfloor$ of $a^{t-1}-1$. The code takes the union of those from $a-1$ and $(a^{t-1}-1)/(a-1)$ and removes duplicates. Trial primes through $B$ suffice even when a candidate $b$ is larger. Indeed for each factor $n\le a^{t-1}-1$, $z=\min(C,\sqrt n)$ satisfies $3z^3\le a C n\le X$. After removing factors up to this limit a residue greater than 1 and at most $C$ is prime. For small factors the program uses the sieve directly.
2. Take $1\le h<t$, $g=t-h$, and $c_0=a+b+ab$. Discard $a^g c_0^h>X$. Enumerate $V=a^i b^j\le X$ for $i,j\ge1$. Equation (2) requires $V=a^g c^h-c+b$. This strictly increasing function of positive $c$ gives the lower cutoff $V\ge a^g c_0^h-c_0+b$.
3. If $h=1$ require exact division $c=(V-b)/(a^g-1)$. If $h\ge2$ the only possible $c$ is
$$
 1+\left\lfloor\sqrt[h]{\left\lfloor(V-b)/a^g\right\rfloor}\right\rfloor.
$$
Indeed $(c-1)^h\le c^h-c/a^g<c^h$, since $c^h-(c-1)^h\ge c$ for $h\ge2$. Check the equation exactly, the lower bound and progression for $c$, oddness, and $N=V+c\le X$.
4. Strip all factors of $b$ from $N-a$ to obtain $T=d^f$. This is exact because $b$ and $d$ are coprime. Enumerate $f\ge1$ until $\lfloor T^{1/f}\rfloor\le c$, retaining only exact powers and $d>c$. Divide $N-d$ repeatedly by $a,b,c$, retaining a residue of 1 with at least two distinct bases used. Allowing composite bases in this step cannot miss a pairwise coprime realization.

The sieve uses 32-bit indices and stores the least odd factor of a composite in 16 bits, as $\sqrt B<27000$. Products in the search use unsigned 128-bit integers. All growing power loops test the quotient cutoff before multiplying. In particular the lower cutoff is updated as $(\mathrm{lower}/a)c_0$ with exact division and a size check before multiplication. Floating point supplies a starting guess for roots of order at least two. Integer comparisons correct it in both directions and overflow is prevented by saturation at $X+1$. No acceptance or rejection relies on the accuracy of the guess.

## 4. Results and certificates

| Quantity | Count |
| --- | ---: |
| Sieve endpoint $B$ | 693,361,274 |
| Odd primes in the sieve | 35,926,739 |
| Pairs $(a,t)$ | 36,250,441 |
| Triples $(a,t,b)$ | 96,122,831 |
| Choices including $h$ after the lower size test | 136,434,392 |
| Powers $V$ after the lower cutoff | 772,198,601 |
| Candidates passing the progression and size checks on $c$ | 9,994 |
| Exact first three-label systems before deriving $d$ | 188 |
| Exact $d$ values before the final row | 161 |
| Formal survivors | 18 |
| All-prime survivors | 0 |

The [complete short output](four_mixed_27.txt) is checked by [check_four_mixed.py](check_four_mixed.py). Every survivor has $a=3$, $b=13$, $N-3=169d$, $N-13=729c$, and the two other rows each use both 3 and 13. The checker verifies the four equations, ordering, coprimality and parity. These edges give strong connectivity. The checker also verifies that all and only these tuples arise within the range from the corresponding [known balanced multiplier](../EACFourLabels.md), by enumerating $W=56N+1=3^\alpha13^\beta$ with $\alpha\ge6,\beta\ge2$. This second enumeration checks the output family. Completeness outside that family rests on Sections 2 and 3.

For each of the 36 larger labels $x$, integer arithmetic verifies $56x+1=z^2$ and $1<\gcd(x,z-1)<x$. Thus none is prime. For example the first tuple is
$$
 (N,a,b,c,d)=(271044400,3,13,371803,1603813)
$$
with $c=163\cdot2281$ and $d=23\cdot103\cdot677$. The example has four mixed formal rows but fails the required primality condition.

## 5. Reproduction

Use a compiler supporting unsigned 128-bit integers. Run from this directory. The full sieve uses about 0.9 GB of memory.

```sh
work=$(mktemp -d)
clang++ -std=c++17 -O3 four_mixed.cpp -o "$work/four"
"$work/four" 27 > "$work/full.txt"
cmp "$work/full.txt" four_mixed_27.txt
python3 -B -O check_four_mixed.py "$work/full.txt" --digits 27
"$work/four" 9 > "$work/small.txt"
python3 -B -O check_four_mixed.py "$work/small.txt" --digits 9
```

The final control scans $c$ in its arithmetic progression directly through $10^9$, including $t=2$, checking 10,434,282 entries. It recovers the same single survivor as the main search in that range. The C++ search also agreed through $10^{24}$ under undefined-behavior sanitization. The whole calculation has not been formally verified.
