# Infinitely many exact square landings for $n+\tau(n)$

Let $\tau(n)$ be the number of positive divisors of $n$, and let $T(n)=n+\tau(n)$. We prove an unconditional statement about one step of this map, related to [Erdős Problem 414](https://www.erdosproblems.com/414).

**Theorem.** For all sufficiently large $Y$,
$$
\#\{k\le Y:\ \tau(k^2-j)=j\text{ for some }j\in\{448,1008\},\
                   k^2>j\}
\gg \frac{Y}{\log Y}.
\tag{1}
$$
Here $k$ is a positive integer and the implied constant is absolute. Thus there are infinitely many squares $k^2$ in the range of $T$, reached from within a bounded distance below the square. The theorem does not say that both deficits work infinitely often, that the deficit $2$ works infinitely often, or that any prescribed orbit visits these landings.

## 1. The two deficits use both possible outputs of a quadratic sieve

Put
$$
Q=2\cdot3^3\cdot19^6,\qquad A=64Q,\qquad B=144Q.
$$
Their prime powers give
$$
\tau(A)=8\cdot4\cdot7=224,\qquad
\tau(B)=6\cdot6\cdot7=252.
$$
Suppose $u$ is a positive integer such that $P=(u^2-7)/Q$ is an integer, coprime to $Q$, greater than $1$, and either prime or a product of two distinct primes. The two scaling identities are
$$
(8u)^2-448=AP,\qquad (12u)^2-1008=BP.
\tag{2}
$$
If $P$ is prime, $\tau(AP)=2\cdot224=448$, and so $T((8u)^2-448)=(8u)^2$. If $P$ is a product of two distinct primes, $\tau(BP)=4\cdot252=1008$, and so $T((12u)^2-1008)=(12u)^2$. The prime or semiprime alternative is not a parity assumption about the sieve. Either outcome creates a square landing, with a different fixed scaling.

The identity behind these constants is the divisor-count ratio $\tau(144Q)/\tau(64Q)=9/8$ and the scaling ratio $144/64=9/4$. Their factor of two difference accommodates exactly the change from $\tau(P)=2$ to $\tau(P)=4$.

## 2. An admissible quadratic with the required local conditions

Restrict $u$ to the following simultaneous congruences:
$$
u\equiv1\pmod2,\qquad
u\equiv14\pmod{81},\qquad
u\equiv6347129\pmod{19^7}.
\tag{3}
$$
The last residue may also be obtained by lifting the root $8$ of $X^2-7$ modulo $19$ to a root modulo $19^6$ and choosing a lift that is not a root modulo $19^7$. The root is simple modulo $19$. For the displayed representative, $(6347129^2-7)/19^6$ is an integer congruent to $3\bmod19$. Thus $v_{19}(u^2-7)=6$ throughout (3).

The other two local conditions are just as explicit. An odd $u$ has $u^2-7\equiv2\bmod8$, so $v_2(u^2-7)=1$. Also $14^2-7=189=7\cdot27$, so $v_3(u^2-7)=3$ and
$$
\frac{u^2-7}{27}\equiv1\pmod 3.
$$
Dividing this last expression by $2\cdot19^6$, which is $2\bmod3$, shows that $P\equiv2\bmod3$. Hence the quotient is coprime to $Q$ and can never be a square.

By the Chinese remainder theorem (3) is a single progression $u=a+Mt$, where $M=2\cdot81\cdot19^7$ and one may take
$$
a=112634186243,\qquad M=144807221718.
$$
Define
$$
G(t)=\frac{(a+Mt)^2-7}{Q}.
$$
This has integer coefficients because $Q\mid M$ and $Q\mid(a^2-7)$. It is irreducible over $\mathbb Q$ because the affine change with nonzero slope preserves the irreducibility of $X^2-7$; its leading coefficient is positive, and its constant coefficient is odd by (3). It has no fixed prime divisor: $2,3,19$ divide none of its values; for another prime $p$, both $Q$ and $M$ are invertible modulo $p$ and the congruence $G(t)\equiv0\bmod p$ has at most two residue classes, fewer than $p$. In particular its coefficients are primitive.

## 3. Counting and deduplication

Use [Iwaniec, *Almost-Primes Represented by Quadratic Polynomials*, Invent. Math. 47 (1978), p. 172, displayed estimate (1)](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0047/LOG_0016.pdf#page=3). For an admissible fixed irreducible integral quadratic with positive leading coefficient and odd constant coefficient, his result gives $\gg_G H/\log H$ positive integers $t\le H$ for which the positive value $G(t)$ is a $P_2$, that is, has at most two prime factors counted with multiplicity. The singular constant in his estimate is positive here by the absence of a fixed prime divisor and the standard quadratic Euler product. We can discard values $G(t)=1$ because the polynomial is nonconstant and increasing for $t\ge1$. The congruence $G(t)\equiv2\bmod3$ excludes prime squares, so all retained values fall into one of the two cases of (2).

Choose $H=\lfloor (Y/12-a)/M\rfloor$. For large $Y$ it is positive, $H\asymp Y$, and both $8u$ and $12u$ are at most $Y$ for $1\le t\le H$. Each branch is strictly increasing in $t$. The branches have no mutual collisions: since $u$ is odd, $v_2(8u)=3$ while $v_2(12u)=2$. Thus there are $\gg_G H/\log H\gg Y/\log Y$ distinct landing roots, proving (1). In particular, at least one of the two fixed deficits yields infinitely many roots; the argument need not identify which. The constant in (1) does not vary with $Y$ because the polynomial is fixed.

## 4. Scope and checks

The iteration question is attributed to Claudia Spiro in [Erdős–Graham, *Old and New Problems and Results in Combinatorial Number Theory*, p. 82](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf). [Eric Li's analysis, §12.1, Proposition 12.3 and Remark 12.4](https://arxiv.org/html/2606.17926v1#S12.SS1) distinguishes two conditions. First a square must have a predecessor in the preceding annulus, the **static** condition $0\in E_k$. Second the incoming orbit must actually pass through such a predecessor, a **dynamical** condition expressed as $0\in U_{k-1}$. Li notes that the static equation with deficit $2$ asks for primes of the form $k^2-2$. The proof above supplies the static condition unconditionally for a pair of fixed deficits. Indeed, for large $k$ each $k^2-j$ in (1) lies strictly between $(k-1)^2$ and $k^2$. It gives no inclusion in the dynamically propagated $U_{k-1}$, no parity assertion about an individual infinite orbit, and no coalescence theorem. The [finite frontier certificates of Mian and Siddique](https://arxiv.org/abs/2609.22298) concern a separate, finite verification of coalescence.

For a finite arithmetic check, these choices from progression (3) verify the two branches separately. The factors in the last column below were checked for primality by exact trial division; neither example nor the numerical root finder is needed for (1).

| $t$ | $k$ | $j$ | $G(t)$ |
| ---: | ---: | ---: | ---: |
| $1$ | $2059531263688$ | $448$ | prime $26088039198311$ |
| $2$ | $4826983556148$ | $1008$ | $474059\cdot134351149$ |

This is a research note with an elementary construction and a cited classical sieve theorem, not an externally refereed proof of the unrestricted iteration conjecture.
