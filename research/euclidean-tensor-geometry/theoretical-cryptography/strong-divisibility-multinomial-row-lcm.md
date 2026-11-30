# Maximal carries and row least common multiples for strong divisibility sequences

Let $(a_j)_{j\ge1}$ be a sequence of positive integers with
$\gcd(a_i,a_j)=a_{\gcd(i,j)}$. Write
$$
F(t)=\prod_{1\le j\le t}a_j,\qquad A(t)=\operatorname{lcm}_{1\le j\le t}a_j,
\qquad F(0)=A(0)=1.
$$
For an ordered weak composition $\mathbf r=(r_1,\ldots,r_k)$ of
$n\ge0$ into $k\ge1$ parts, put $M_a(\mathbf r)=F(n)/\prod_i F(r_i)$.
All extrema below are over such ordered tuples; zero parts are allowed.

The known binary forward identity is [Bousla–Farhi, Theorem 2.1
in the preprint](https://arxiv.org/abs/1907.06700), with the ordinary
integer case due to [Farhi](https://arxiv.org/abs/0906.2295).
[Knuth–Wilf](https://www2.math.upenn.edu/~wilf/website/dm36.pdf)
develop the rank-of-apparition and mixed-radix valuation mechanism
for generalized binomials. [Rowland, Theorem 3](https://arxiv.org/abs/1704.05872)
gives the ordinary multinomial valuation histogram by matrix products;
[Chand, Theorems 3 and 4](https://arxiv.org/abs/2508.18461) treats
strong divisibility sequences at ideal and acceptable primes.
[Ando–Sato (1991)](https://link.springer.com/chapter/10.1007/978-94-011-3586-3_2)
address GCD and LCM equalities for generalized coefficients; their
public [chapter preview](https://page-one.springer.com/pdf/preview/10.1007/978-94-011-3586-3_2)
contains the setup and the start of their examples, not the full
chapter. No priority claim concerning the unseen part is made.
Here the objectives are the closed whole-row formula for all
$k$, simultaneous local maximization, the converse to the binary
identity, and a rank-by-rank form of Chand's initial vector.

## 1. An extremum along a divisibility chain

For a positive modulus $q$, let $r\bmod q$ mean the residue
in $\{0,\ldots,q-1\}$. Define
$$
C_q(\mathbf r)=\left\lfloor\frac n q\right\rfloor
       -\sum_i\left\lfloor\frac{r_i}{q}\right\rfloor
       =\frac{\sum_i(r_i\bmod q)-(n\bmod q)}{q}.
$$
This is a nonnegative integer at most $k-1$. The numerator
is nonnegative because the sum of residues is a nonnegative
integer congruent to $n\bmod q$; the upper bound follows
from $\sum_i(r_i\bmod q)\le k(q-1)$.

For every finite chain of moduli, ordered by divisibility,
one composition simultaneously maximizes *all* these
$C_q$. More precisely, put
$$
U(q)=k(q-1)-\big((k(q-1)-n)\bmod q\big),\qquad
S(q)=\min(n,U(q)).
$$
Then the largest possible value of $\sum_i(r_i\bmod q)$
is $S(q)$ at each level, with one tuple attaining all the
values on the chain. Moreover, the number of tuples attaining
all of them has a product formula below.

Indeed, $U(q)$ is the largest integer at most $k(q-1)$
congruent to $n$ modulo $q$, and the residue sum is at most
$n$, so $S(q)$ is an upper bound. Add $q_0=1$ and a final
modulus $q_\ell>n$ that is a multiple of the previous
largest modulus; duplicates can be omitted. If an original
modulus already exceeds $n$, its residue condition is
automatic. Take $q_0<\cdots<q_\ell$ with successive ratios
$b_i=q_{i+1}/q_i$, for $0\le i<\ell$. The endpoint values
of $S$ are $0$ and $n$.

The residue subtracted from $k(q-1)$ in $U(q)$ is
$(-k-n)\bmod q$. On passing from $q_i$ to $q_{i+1}$,
this subtracted residue increases by $h q_i$ for some
$0\le h<b_i$. Thus
$$
0\le U(q_{i+1})-U(q_i)\le k(b_i-1)q_i.
$$
Clamping the two values to $n$ preserves both inequalities.
Since $S(q_i)\equiv n\pmod{q_i}$, the quantities
$$
D_i=\frac{S(q_{i+1})-S(q_i)}{q_i}
$$
are integers between $0$ and $k(b_i-1)$. Independently
in each column $i$, choose $k$ digits in $[0,b_i-1]$ summing
to $D_i$. Their mixed-radix sums give $k$ nonnegative
integers with total $n$ by telescoping. For each level $q_j$,
the sum of their lower digits is exactly $S(q_j)$. Conversely,
any tuple that attains all these residue sums must have those
column totals. Thus the number of simultaneously maximizing
tuples is
$$
\prod_{i=0}^{\ell-1}[X^{D_i}](1+X+\cdots+X^{b_i-1})^k. \tag{1}
$$

Let $s=n+k-1$. The maximum at a single modulus has the form
$$
C_q^{\max}=\left\lfloor\frac n q\right\rfloor
-\left(\left\lfloor\frac{s}{q}\right\rfloor-(k-1)\right)_+,
\qquad z_+=\max(z,0). \tag{2}
$$
To see this, let $x=\lfloor n/q\rfloor$, $y=\lfloor s/q\rfloor$,
and $r=n\bmod q$. The bound from the cap $k(q-1)$ is
$\lfloor(k(q-1)-r)/q\rfloor=k-1+x-y$, while the bound
from $n$ is $x$. Their minimum is (2).

The chain assumption is essential. For $n=4$ and $k=2$,
$C_2=1$ requires the two parts to be odd, whereas $C_3=1$
requires $(r_1,r_2)=(2,2)$. Maximizing separately across
incomparable moduli cannot generally be combined.

## 2. Whole-row formula

For a prime $p$ and a positive integer $e$, let $q_e$ be the
least positive index such that $p^e\mid a_{q_e}$, if there
is one. Strong divisibility implies that the indices with
this property are precisely the multiples of $q_e$. All
multiples work by divisibility, and if some index $j$ works
then the gcd of $j$ and $q_e$ also works, so minimality gives
$q_e\mid j$. In particular $q_e\mid q_{e+1}$ wherever
both exist; repetitions are allowed.

Consequently, with nonexistent ranks contributing zero,
$$
v_p(F(t))=\sum_e\left\lfloor\frac{t}{q_e}\right\rfloor,\qquad
v_p(A(t))=\sum_e \mathbf 1_{\{q_e\le t\}}, \qquad
v_p(M_a(\mathbf r))=\sum_e C_{q_e}(\mathbf r). \tag{3}
$$
Only finitely many ranks are relevant at any finite cutoff.
The nonnegativity also proves integrality of the coefficients.
For fixed $p$, Section 1 shows that the upper
bounds in (2) are attained simultaneously, so the maximum
valuation is the sum of their right-hand sides, with
repeated ranks counted with multiplicity. A tuple attains this
valuation exactly when it maximizes every distinct relevant
rank. Formula (1) counts such tuples using the distinct ranks
at most $n$, with $1$ and a terminal modulus inserted as
above if needed.

For each $q$, $\min(k-1,\lfloor s/q\rfloor)$ is the number
of $j$ with $1\le j\le k-1$ and $q\le\lfloor s/j\rfloor$.
Substituting this identity in (2), summing over ranks in
(3), and comparing valuations proves the whole-row identity
$$
\boxed{\displaystyle
\operatorname{lcm}_{r_1+\cdots+r_k=n} M_a(\mathbf r)
  =\frac{F(n)}{F(s)}
     \prod_{j=1}^{k-1} A\!\left(\left\lfloor\frac{s}{j}\right\rfloor\right),
\qquad s=n+k-1.} \tag{4}
$$
The case $k=1$ is immediate. At $k=2$ this is precisely
the known Bousla–Farhi identity $A(n+1)/a_{n+1}$.
The composition realizing the local maximum can depend on
$p$. For the ordinary row $n=4,k=2$ the LCM is $12$,
not itself a row entry.

## 3. The binary identity also characterizes strong divisibility

The following implication does not assume that the starting
sequence is a divisibility sequence. Let $a_1,\ldots,a_T$
be arbitrary positive integers. If the binary identity holds
for $0\le n<T$, then
$$
\gcd(a_i,a_j)=a_{\gcd(i,j)}\qquad(1\le i,j\le T).
$$
The converse also holds for such finite prefixes. In the
hypothesis one may even define the LCM of the initially
rational coefficients prime by prime by taking the maximum
valuation. It is an integer since each binary row contains $1$.

Here is the proof of the implication. Fix $p$, and write
$x_i=v_p(a_i)$, $B(t)=\sum_{i\le t}x_i$,
and $H_t=\max_{i\le t}x_i$. For $s\ge2$ the equation in row
$n=s-1$ reads
$$
\max\{H_{s-1}-x_s,0\}=V,\qquad
V=\max_{0\le j\le s-1}
      \big(B(s-1)-B(j)-B(s-1-j)\big). \tag{5}
$$
The right-hand side uses only the earlier prefix. Inductively,
suppose this prefix already satisfies the minimum-valuation
condition for strong divisibility. Its nonempty positive
levels are exactly the multiples, inside the prefix, of
their first indices, by the same gcd argument as above.
The first indices form a divisibility chain.

Extend these old levels to all positive indices by taking
all multiples of each of their first indices, and add no
higher levels. This gives a strong divisibility sequence
of powers of $p$ agreeing with the prior valuations; let
$\widetilde x_s$ be its valuation at $s$. It is at most
$H_{s-1}$. Applying the **forward** binary formula to
this extension shows that $V=H_{s-1}-\widetilde x_s$.
If $V>0$, (5) forces $x_s=\widetilde x_s$. If $V=0$,
all old first indices divide $s$ (also true vacuously if
there are no positive levels); (5) allows exactly
$x_s\ge H_{s-1}$. Any extra levels first occur at $s$, so
they still extend the chain. This proves the induction
from the one-term prefix. Applying it at every prime proves
the gcd identity. Conversely a strong finite prefix extends
by the same construction separately at each prime, and
the forward binary identity uses only indices in the prefix.

## 4. Rank-by-rank histograms and the initial vector

This section concerns the complete valuation polynomial at a
**specified prime**, rather than the LCM. Take distinct ranks
$1=q_0<q_1<\cdots<q_\ell$, with $q_\ell>n$ a sentinel,
and write $w_i$ for the number of levels with rank $q_i$
for $i<\ell$. The endpoint $q_0=1$ may be artificial and
its weight does not affect any answer. Only ranks at most
$n$ are needed. Let $b_i=q_{i+1}/q_i$, let
$t_i=\lfloor n/q_i\rfloor\bmod b_i$ be the digit of $n$,
and use the convention
$$
D_{b,k}(j)=[Y^j](1+Y+\cdots+Y^{b-1})^k,
$$
which is zero outside the degree range. For $c,d$ in
$\{0,\ldots,k-1\}$ define
$$
T_i(c,d)=D_{b_i,k}(t_i+b_i d-c)X^{w_i c}.
$$
If $e_0$ is the row vector concentrated at carry zero, then
$$
\sum_{\mathbf r}X^{v_p(M_a(\mathbf r))}
      =e_0T_0T_1\cdots T_{\ell-1}e_0^{\mathsf T}. \tag{6}
$$
At level $q_i$ the carry is $C_{q_i}(\mathbf r)$.
Given consecutive carries $c,d$, the sum of the column
digits must be $t_i+b_i d-c$ by the residue identity.
Every permitted path between the zero endpoint carries,
with a choice of digits in each column, gives one tuple
of sum $n$ by telescoping. Conversely every tuple determines
its path and digits. The weights place $w_i c$ in the
valuation at level $q_i$, proving (6). This is an explicit
mixed-radix transfer, not an assertion that all transitions
use the same base-$p$ matrices as in Chand's setting.
No condition that the sequence of radices is eventually
$p$ is needed. For example $a_j=2^{v_3(j)}$ is strong and
the ranks of $2^e$ are $3^e$.

For clarity, the very same formula gives the initial vector
in Chand, Theorem 4 and the remark following its proof.
Let $Q=\alpha(p^{s(p)})$, with $\alpha(p^j)$ the first
index of the $j$-th level. Use the distinct ranks of just
the first $s(p)$ levels, start with $q_0=1$, and end
at $q_\ell=Q$. Let $w_i$ be their multiplicities, now
including $w_\ell$, and form the matrices above using the
digits of $r$, where $0\le r<Q$, in place of those of $n$.
For an endpoint carry $\lambda$, the entries count tuples
$0\le r_j<Q$ with $\sum_j r_j=r+\lambda Q$, since
telescoping now gives exactly that total. For a rank $q_i$
the local term used in his initial vector is
$$
\lambda Q/q_i+\lfloor r/q_i\rfloor
                   -\sum_j\lfloor r_j/q_i\rfloor=C_{q_i}(\mathbf r);
$$
here $C_{q_i}$ refers to the composition with total
$r+\lambda Q$. At $Q$ the carry is $\lambda$, and his
initial-vector exponent subtracts one $\lambda$.
Thus, with $e_\lambda$ the row vector at state $\lambda$,
$$
u_{p,k,a,\lambda}(r)
  =X^{(w_\ell-1)\lambda}
       e_0T_0\cdots T_{\ell-1}e_\lambda^{\mathsf T}. \tag{7}
$$
For $Q=1$, only $\lambda=0$ is possible and the vector is
$e_0$. Formula (7) is a digit-wise evaluation of that
already-defined vector, with the terminal weight included.

## Finite checks

Direct integer computations tested (4) on 513 rows and
695,080 ordered weak compositions across the ordinary
integers, Fibonacci numbers, two integer $q$-integer
sequences and a synthetic strong divisibility sequence.
They tested 3,447 prime/row maxima and their counts
against (1)–(3). Further checks comprised 128 chains of
mixed moduli, 360 full and 612 endpoint valuation
histograms using direct digit or composition counts, and
all 16,384 length-seven valuation prefixes over
$\{0,1,2,3\}$ for the binary converse. The initial vector in (7)
was checked at a further 315 coordinates using 33,503 tuples
and including repeated ranks and $Q=1$. None is used
in place of an argument for an infinite range.
