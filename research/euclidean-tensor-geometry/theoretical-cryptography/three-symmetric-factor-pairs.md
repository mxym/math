# Three symmetric integer factor pairs from their product

## Statement

Fix two positive integers $K,A$. Given an ordinary positive integer $N$, let $L$ be its binary length. Consider representations

$$
N=\prod_{i=1}^3(q-t_i)(q+t_i),\qquad
q=p^a\ge 4K+8,\quad a\ge 1,\quad p\ \text{prime},\qquad
t_i\in\mathbb Z,\quad t_i^2\le Kq.                                      \tag{1}
$$

The prime $p$ is allowed if either $p\le (L+2)^A$ or $p\equiv3\pmod4$. Neither the center, its prime and exponent, nor the offsets are supplied. The value of $q$ is a center of integer pairs, not a modulus being factored.

1. There is a uniform deterministic bit-polynomial procedure, with $K,A$ fixed, which outputs a checked proper divisor if (1) holds. Whenever it reports a divisor on another input, that divisor is checked as well.
2. For any given $N$, all normalized representations (1) with $\gcd(N,q)=1$ can be listed in deterministic bit-polynomial time. Normalization replaces the $t_i$ by absolute values and sorts them. In particular this lists all normalized representations for a squarefree $N$. It need not list the representations with $p\mid N$; in that case the first conclusion only requires a proper split.
3. For each fixed real $D>0$, the number $R_D(X)$ of **distinct squarefree** $N\le X$ satisfying (1) and having no prime divisor at most $(\log N)^D$ obeys
$$
R_D(X)=\Theta_{K,A,D}\!\left(
           \frac{X^{5/12}}{\log X\,(\log\log X)^6}\right).               \tag{2}
$$
Here and in the counting proof $\log$ is natural. This is a two-sided order of growth, not a leading constant.

The represented integers are a zero-density class (even without the roughness and squarefreeness restrictions their cardinality up to $X$ is $O_K(X^{5/12})$). The output is a proper divisor, or, in the coprime case, the indicated six integer blocks; the blocks need not be prime. No algorithm for general integer factorization, or for all squarefree integers, follows.

## 1. Recovering the center and the first symmetric sum

Put $B=q^2$ and $r_i=t_i^2$. Each pair contributes $B-r_i$. The hypotheses give $q-K>0$ and
$$
(q-K)^2\le q^2-Kq\le B-r_i\le q^2.
$$
Thus $N^{1/6}\le q\le N^{1/6}+K$. Exact integer sixth powers identify this interval, which contains at most $K+1$ integers. Test the lower bound on $q$ and test the prime-power condition by enumerating $1\le a\le\lfloor\log_2q\rfloor$, using exact integer roots and deterministic primality testing. Retain only the permitted primes. If an admitted $p\mid N$, then $p$ itself supplies a checked split, as long as $p<N$. This last inequality necessarily holds for a represented $N$: $q\pm t_i\ge q/2$ and $N\ge(q/2)^6>q\ge p$. This shortcut need not certify that the tested representation exists. For the listing conclusion, skip a noncoprime center and continue to all the other centers rather than taking this shortcut.

For the coprime representations, let $e_1,e_2,e_3$ be the elementary symmetric functions of the $r_i$. Expanding gives
$$
N=B^3-e_1B^2+e_2B-e_3,\qquad
W:=\frac{B^3-N}{B^2}=e_1-\frac{e_2}{B}+\frac{e_3}{B^2}.                 \tag{3}
$$
We have $e_2B\ge e_3$ because $0\le r_i<B$, and $e_2\le 3K^2q^2=3K^2B$. Consequently
$$
W\le e_1\le W+3K^2.                                                     \tag{4}
$$
Use exact rational comparisons for (4). In particular there are at most $3K^2+1$ first-coefficient choices. No recovery of the other coefficients from high digits alone is asserted.

## 2. Recovering the last coefficient and verifying the blocks

Write $T=|t_1t_2t_3|$. The last coefficient of (3) is the square $e_3=T^2$, and therefore
$$
T^2\equiv-N\pmod{p^{2a}},\qquad 0\le T\le\left\lfloor\sqrt{K^3q^3}\right\rfloor. \tag{5}
$$
For a retained center in the coprime case this is a congruence for a unit. For odd $p\equiv3\pmod4$, a possible square root of $v=-N\bmod p$ is $v^{(p+1)/4}\bmod p$ by Euler's criterion. Test its square; if it works, the roots are it and its negative, otherwise there are none. For the other permitted odd primes enumerate residues modulo $p$, which costs a polynomial in $L$ because $p\le (L+2)^A$. For each such root, to pass from $p^j$ to $p^{j+1}$ write the lift as $x+c p^j$. The linear condition on $c\bmod p$ has a unique solution since its coefficient $2x$ is invertible. Thus at most two unit roots are retained at every odd-prime stage.

At $p=2$ start with the unit residue modulo 2, test both binary lifts of each root at each step, and retain only roots. There are at most four. Indeed for any fixed odd root $x$ modulo $2^j$ and any other odd root $y$, the product $(x-y)(x+y)$ is divisible by $2^j$. Exactly one of the two even factors is divisible by 4 and the other has valuation 1, so $y\equiv\pm x\pmod{2^{j-1}}$ for $j\ge3$. The two lower exponents are immediate. These arguments do not involve nonunit square roots. A prime dividing $N$ was handled separately, and if it divides $N$ in (1) then it divides one $t_i$ and its square divides $N$. This is why squarefree inputs in (1) never require the nonunit branch.

For each root residue modulo $B$, the interval in (5) contains at most $1+K^{3/2}q^{-1/2}$ representatives rounded up, which is $O_K(1)$. Enumerate those integers, not the residues of each individual offset. After choosing $T$ and $e_1$, compute
$$
e_2=\frac{N-B^3+e_1B^2+T^2}{B}.
$$
Discard nonintegral candidates. The three $r_i$ must be the roots, with multiplicities, of
$$
Z^3-e_1Z^2+e_2Z-T^2.
$$
Exact rational polynomial factorization gives its integer roots, including multiplicities if present. Keep only a full triple of nonnegative integer squares at most $Kq$. Take their exact nonnegative square roots, sort, and check (1) by multiplication over the ordinary integers. Every reported block $q\pm t_i$ is greater than one and is strictly less than $N$ on a verified representation. A true representation occurs among the enumerated centers and coefficient choices, proving both extraction and completeness of the coprime list. Duplicates can be removed by comparing the finite normalized tuples.

The integers in the displayed arithmetic have $O_K(L)$ bits: in particular $q\le N^{1/6}+K$, $B=q^2$, and the cubic coefficients have this length even on rejected guesses. Exact $a$-th root searches can use capped comparisons against $q$ (or use the upper bound $2^{\lceil\operatorname{bits}(q)/a\rceil}$ for the candidate base), avoiding any larger intermediate powers. There are $O_K(1)$ centers, $O(L)$ exponents and lift levels, and $O_K(1)$ choices for (4) and (5). The only residue enumeration has numerical length at most $(L+2)^A$; modular powers, exact division, Euclidean inversion, root comparisons, AKS primality, and rational factoring of a fixed-degree polynomial cost polynomial bit time. This counts construction and verification as well as the size of the resulting list. The same proof bounds the number of normalized coprime representations of any one integer by an absolute constant depending on $K$.

## 3. The small-prime sieve for the offsets

For the counting lower bound take $q$ prime, $q\equiv3\pmod4$, and choose $t$ from any fixed positive-length interval on the $\sqrt q$ scale. Let $Y=(\log q)^E$ with fixed $E>0$. For sufficiently large $q$, each prime $\ell\le Y$ excludes the classes $t=\pm q\bmod\ell$: their number is $\rho_2=1$ or $\rho_\ell=2$ for odd $\ell$. Put
$$
V(Y)=\prod_{\ell\le Y}\left(1-\frac{\rho_\ell}{\ell}\right)
     \asymp(\log Y)^{-2},\qquad
\mu(Y):=\sum_{\ell\le Y}\frac{\rho_\ell}{\ell}=2\log\log Y+O(1).            \tag{6}
$$
Both estimates follow from Mertens' theorems. For the product, the ratio to $\prod_{\ell\le Y}(1-1/\ell)^2$ is bounded above and below by constants because the odd-prime correction factors are $1-1/(\ell-1)^2$, with a fixed correction at 2.

Here is a direct truncation argument. For a set of $j$ distinct primes the prohibited conditions intersect in exactly $\prod \rho_\ell$ classes by CRT. Counting them on an interval of length $H$ incurs error $O(2^j)$ relative to $H\prod(\rho_\ell/\ell)$. Use the even and odd Bonferroni cutoffs of order $m\sim 100\log\log Y$. The total floor error in both cutoffs is $O((2Y)^{m+2})=q^{o(1)}$; the gap between the truncated main term and $HV(Y)$ is bounded by $H\mu(Y)^j/j!$ at the corresponding next order, hence is $o(HV(Y))$. For $H\asymp\sqrt q$ the floor error is also $o(HV(Y))$. Thus in each such interval the number of offsets avoiding all primes up to $Y$ in $(q-t)(q+t)$ is $(1+o(1))HV(Y)$, uniformly in the prime center and bounded interval placement. The same proof gives its upper bound when the cutoff is a fixed power of $\log X$ and the prime center is in $[X^{1/12},2X^{1/6}]$.

Choose $E>\max(2,D)$. After this sieve, a nonsquarefree $q-t$ or $q+t$ must be divisible by the square of a prime $\ell>Y$. For an interval of length $\asymp\sqrt q$ with $|t|\le \sqrt q$, this removes at most
$$
O\!\left(\frac{\sqrt q}{Y}+\frac{\sqrt q}{\log q}\right).
$$
Indeed each sign and prime removes at most $O(\sqrt q/\ell^2+1)$ offsets, and $\ell\le\sqrt{q+\sqrt q}$; sum the reciprocal squares and use the prime counting upper bound. This error is $o(\sqrt q\,V(Y))$. The factors $q-t,q+t$ are also coprime for $0<t<q$ in the sieved set: $t$ is even, both factors are odd, and their gcd divides $2q$ without being divisible by the prime $q$.

After choosing at most two such offset pairs, to keep a new pair coprime to the previous blocks, avoid primes dividing those blocks. Their product is at most $q^4$, and their primes exceed $Y$, so there are at most $4\log q/\log Y$ distinct primes to avoid. Each excludes at most $O(\sqrt q/Y+1)$ offsets on the new interval. The combined error is again $o(\sqrt q\,V(Y))$ by the choice of $E$. This argument allows the next interval to use the previous actual choices and is uniform in those choices.

## 4. Counting different integers

Write $Q=X^{1/6}$ and take the primes $q\equiv3\pmod4$ in $[Q/2,Q]$. The prime number theorem in this fixed progression gives $\gg Q/\log Q$ centers. For each, choose $t_1,t_2,t_3$ in the three disjoint intervals given by scaling $[1/4,1/2)$, $[1/2,3/4)$, and $[3/4,1]$ by $\sqrt q$, in that order. The preceding argument leaves $\gg \sqrt q/(\log\log q)^2$ choices at each step with every block squarefree, with the six blocks pairwise coprime, and with no prime divisor up to $Y$. The resulting $N$ is squarefree, obeys (1), and satisfies $N\le q^6\le X$. For sufficiently large $q$, $Y>(\log N)^D$ since $\log N\le6\log q$. Each $N$ occurs only $O_K(1)$ times, since its normalized coprime representations have this bound by §§1–2, and the chosen intervals are disjoint. This proves the lower bound of (2).

For the upper bound every representation of $N\le X$ has $q\le Q+K$. The centers $q<X^{1/12}$ contribute at most $O_K(X^{5/24})$ triples of absolute offsets, by summing $O_K(q^{3/2})$ over those centers. All nonprime prime powers up to $Q+K$ number $O(Q^{1/2}\log Q)$; even without sieving they contribute $O_K(Q^2\log Q)$ triples. Both bounds are of strictly smaller order than (2). For the remaining prime centers $q\ge X^{1/12}$ we have $\log N\ge(\log X)/4$ for large $X$, since $N\ge(q-K)^6$. Their offsets must avoid all primes up to $Y_-=(\tfrac14\log X)^D$, and $q>Y_-$ for large $X$. Apply the sieve upper bound to $0\le t\le\sqrt{Kq}$: there are $O_{K,D}(\sqrt q/(\log\log X)^2)$ possibilities, independently for each offset. There are $O(Q/\log Q)$ prime centers in total, even ignoring the condition on $p$. Multiplication of these bounds proves the upper estimate of (2). No conjecture about prime values of the blocks or independence of divisibility across different integers is required.

## 5. Checks and scope relative to prior methods

The mathematical mechanism is the simultaneous use of an $O_K(1)$ high-digit interval for the first symmetric sum and a restricted square constant term from the low digits. A direct expansion of a general product of three near-center blocks does not give (5). Width $\lvert t_i\rvert$ here can be on the order of $\sqrt q$, yielding pair shifts $t_i^2$ of order $q$; the proof does not enumerate offsets in these intervals or assume a supplied center. In the nonunit case no polynomial list of all possible square roots is claimed.

Earlier methods checked include Hittmeir, [Integer factorization as subset-sum problem, arXiv:2205.10074v2](https://arxiv.org/abs/2205.10074v2), which studies a modular hyperbola and a short-difference problem, and Harvey–Hittmeir, [A deterministic algorithm for finding $r$-power divisors](https://arxiv.org/abs/2202.12401), which searches for power divisors rather than arbitrary squarefree products of six blocks. The repository's prior clustered-polynomial and symmetric-function methods use different template or oracle promises; the offsets in (1) are independently varying. This is a scoped comparison, not a priority claim about elementary identities. Standard sources for the underlying tools are [Lenstra–Lenstra–Lovász, Factoring Polynomials with Rational Coefficients](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf) and Davenport, *Multiplicative Number Theory*, on the prime number theorem in progressions and Mertens' estimates.

Fixed finite arithmetic checks used $(K,p,a)$ equal to $(1,2,4),(1,5,2),(1,3,3),(1,2,5),(1,43,1),(1,7,2),(1,59,1),(2,5,2),(2,3,3),(2,2,5),(2,43,1),(2,7,2),(2,59,1)$. Listing the sorted nonnegative offset triples literally gave 1,658 triples across the fixed panels; 866 coprime product instances were matched exactly by the coefficient reconstruction, 784 nonunit product instances had $1<p<N$ and $p^2\mid N$, and 655 admissible adjacent nonmembers for the fixed center were rejected. Separately, all 4,598 unit targets for $(p,a)$ in $(2,1),(2,2),(2,4),(3,2),(5,2),(7,1),(7,2),(43,1)$ gave precisely the literal root sets modulo $p^{2a}$. These are only small constructed checks; the algorithms and counting estimates above are proved, not inferred from the checks.
