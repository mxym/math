# A deterministic Fermat residual-order partition of the prime-power factors

This note gives an exact, input-only partition procedure for an arbitrary
integer.  It is a sufficient-condition result for classical deterministic
factoring, not a general factoring algorithm.  In particular, no claim is
made that the small residual-order fingerprints below separate every input.

Let

$$
 N=\prod_{i=1}^s p_i^{e_i},\qquad b=\lceil\log_2N\rceil,
$$

where the factorization is used only in the analysis.  Fix positive search
budgets $A\ge2$ and $K\ge1$.  For $2\le a\le A$ and $1\le k\le K$ compute

$$
 r_{a,k}=a^{k(N-1)}\bmod N,
 \quad h_{a,k}=\gcd(N,r_{a,k}-1),
 \quad D_{a,k}=\gcd(N,h_{a,k}^{b}).                     \tag{1}
$$

The power in the last gcd can itself be taken modulo $N$.  Starting from the
single block $N$, refine every current block $C$ into
$\gcd(C,D_{a,k})$ and its complementary quotient whenever both are
nontrivial.  All operations in (1) use only $N,A,K$.

## Exact local description

For a prime $p\mid N$, define

$$
 t_{p,a}=\begin{cases}
 \operatorname{ord}_p(a)/\gcd(\operatorname{ord}_p(a),N-1),&p\nmid a,\\
 \infty,&p\mid a.
 \end{cases}                                             \tag{2}
$$

Here $\infty$ divides no positive integer.  Then

$$
 D_{a,k}=\prod_{\substack{p_i^{e_i}\parallel N\\t_{p_i,a}\mid k}}
             p_i^{e_i}.                                  \tag{3}
$$

Indeed, if $p\mid a$, then $a^{k(N-1)}-1\equiv-1\pmod p$.
Otherwise, with $d=\operatorname{ord}_p(a)$,

$$
 p\mid h_{a,k}
 \iff d\mid k(N-1)
 \iff \frac d{\gcd(d,N-1)}\mid k.
$$

If $p\mid h_{a,k}$, raising to the power $b$ supplies at least $e$ copies of
$p$, because $e\le\log_2N\le b$; if $p\nmid h_{a,k}$ it supplies none.  This
proves (3).  The saturation in (1) is essential for repeated prime factors:
for example, at $N=27,a=2,k=1$ the unsaturated gcd is only $3$, while
$D_{2,1}=27$.

## The partition theorem

Give each distinct prime divisor $p$ the fingerprint

$$
 \mathcal F_{A,K}(p)=
 \big(\mathbf 1_{t_{p,a}\mid k}\big)_
 {2\le a\le A,\ 1\le k\le K}.                            \tag{4}
$$

**Theorem.**  The final blocks produced by the refinement are exactly

$$
 \prod_{\mathcal F_{A,K}(p_i)=v}p_i^{e_i},               \tag{5}
$$

one for every fingerprint value $v$ occurring among the prime divisors of
$N$.  In particular, if the fingerprints of the distinct prime divisors are
pairwise different, the procedure returns the full collection of prime-power
components $p_i^{e_i}$.

**Proof.**  Equation (3) says that every splitter $D_{a,k}$ is a union of
whole primary components $p_i^{e_i}$, never a partial component.  Hence all
blocks throughout the refinement are unions of primary components.  Two
components stay together precisely when every splitter either contains both
or contains neither, which by (3) is equality of the bit vectors (4).
Conversely, the first coordinate at which two fingerprints differ separates
their components.  This proves (5).

Once a block is known to be $p^e$, its prime and exponent can be recovered
without a factoring oracle by testing $1\le e\le b$ with exact integer roots
and deterministic primality testing.

**Bit-complexity corollary.**  For every fixed $c$, on the class of integers
whose fingerprints are pairwise distinct for some
$A,K\le b^c$, complete factorization is deterministic in
$\operatorname{poly}(b)$ bit operations from $N$ alone.  Modular
exponentiation in (1) uses exponents of $O(b+\log K)$ bits, there are
$(A-1)K$ splitters, and there are at most $b$ current blocks.  Integer roots,
gcds and deterministic primality testing all have polynomial bit cost.

This is a genuine many-prime and repeated-prime statement: it neither assumes
that $N$ is squarefree nor asks for its squarefree core.

## Relation to order smoothness

Define the local Korselt defect

$$
 \kappa_p(N)=\frac{p-1}{\gcd(p-1,N-1)}.                  \tag{6}
$$

For every base coprime to $p$, one has
$t_{p,a}\mid\kappa_p(N)$.  Moreover, as the residue of $a$ ranges over
$(\mathbb Z/p\mathbb Z)^*$, the values of $t_{p,a}$ are exactly all divisors
of $\kappa_p(N)$, and a primitive root gives the maximum value
$\kappa_p(N)$.  Indeed, if $v_\ell(p-1)=\alpha$,
$v_\ell(N-1)=\beta$, and the local order has exponent
$\delta\le\alpha$, then the exponent in $t_{p,a}$ is
$\max(0,\delta-\beta)$.  Every value from $0$ through
$\max(0,\alpha-\beta)$ occurs as the order ranges through the divisors of
$p-1$ in the cyclic group.

Thus a small residual order is not the same promise as a smooth $p-1$.
Large prime powers in $p-1$ can already be absorbed by $N-1$, making
$t_{p,a}$ small, while a smooth $p-1$ can still leave a numerically large
residual order.  In Pollard's $p-1$ template one chooses a smooth exponent
$M$ and tests $\gcd(N,a^M-1)$.  Here $M=k(N-1)$, and the exact local
condition is $t_{p,a}\mid k$.  Choosing
$k=\operatorname{lcm}(1,\ldots,B)$ selects exactly the components whose
residual orders divide that lcm.  The full sweep $1\le k\le K$ instead
records the truncated divisibility profile and distinguishes different
residual orders up to $K$.

## Exact interpretation of the budget $K$

For a fixed base $a$, the bits
$\big(\mathbf1_{t\mid k}\big)_{1\le k\le K}$ have the following simple
form.  If $t\le K$, the first $1$ occurs at $k=t$; if $t>K$ or
$t=\infty$, all bits are zero.  Therefore two primes $p,q$ are separated by
some $k\le K$ at the base $a$ if and only if

$$
 t_{p,a}\ne t_{q,a}
 \quad\hbox{and}\quad
 \min(t_{p,a},t_{q,a})\le K,                              \tag{7}
$$

with the evident convention for $\infty$.  Thus the theorem's hypothesis is
equivalently a pairwise small-residual-order condition, not an opaque
condition on the computed gcds.

For a product of two distinct primes $N=pq$, (2) becomes

$$
 t_{p,a}=\frac{\operatorname{ord}_p(a)}
 {\gcd(\operatorname{ord}_p(a),q-1)},\qquad
 t_{q,a}=\frac{\operatorname{ord}_q(a)}
 {\gcd(\operatorname{ord}_q(a),p-1)},                    \tag{8}
$$

when $a$ is coprime to $pq$.  This follows from
$pq-1\equiv q-1\pmod{\operatorname{ord}_p(a)}$ and its symmetric version.
At $k=1$, simultaneous local acceptance is exactly the ordinary Fermat
pseudoprime collision.  The larger-$k$ family resolves the full truncated
residual order rather than recording only that single bit.

## The infinite-base endpoint and its exact obstruction

There is also a sharp description of what this family could reveal if base
selection were free.  Call a prime divisor $p\mid N$ a **Korselt-local
prime** when

$$
 p-1\mid N-1.                                             \tag{9}
$$

Consider the acceptance fingerprints at $k=1$ over *all* bases $a$ coprime
to $N$.  Their equivalence classes are exactly

* one singleton for every prime divisor that is not Korselt-local; and
* one class containing all Korselt-local prime divisors, if there are any.

For a Korselt-local $p$, every unit satisfies
$\operatorname{ord}_p(a)\mid p-1\mid N-1$, so its bit is always $1$.
Conversely, let $q$ be non-Korselt-local and let $p\ne q$ be any other prime
divisor.  By the Chinese remainder theorem, choose a unit $a$ that is $1$
modulo $p$, is a primitive root modulo $q$, and is $1$ modulo every other
distinct prime divisor of $N$.  The local bit at $p$ is $1$, whereas the bit
at $q$ is $0$, because $q-1\nmid N-1$.  Thus $q$ is separated from every
other prime.

This endpoint theorem does not give those CRT bases from $N$ without knowing
its prime divisors.  It instead identifies the precise information-theoretic
limit of all coprime-base Fermat splitters: the only surviving collision is
the Korselt-local primary block.  On a squarefree composite input, the whole
integer is that one block exactly in the Carmichael case (Korselt's
criterion).  Allowing nonunit bases removes the collision only by choosing a
base already sharing a factor with $N$, in which case the ordinary gcd has
already exposed that factor.

## What remains open

The theorem does **not** prove that polynomial budgets $A,K$ always suffice.
Primes whose residual orders exceed $K$ at every tested base have identical
all-zero local fingerprints, and equal small residual orders can also collide.
No unconditional theorem here supplies a separating polylogarithmic base for
every pair of prime divisors.  Thus (1)--(9) isolate a concrete deterministic
selection condition, but do not close worst-case classical integer
factorization.  Even unlimited coprime bases retain the exact Korselt-local
collision in (9).  The construction is independent of carry-Fourier completion:
it uses no digit-product aggregation, and in particular does not repair the
integer-equality aliasing in that approach.

## A rigorous infinite fixed-base obstruction

Fix any finite $A$.  Let $M$ be the product of the primes at most $A$.
Wright proved that every reduced residue class contains infinitely many
Carmichael numbers; in particular there are infinitely many Carmichael
numbers $N\equiv1\pmod M$.  Such an $N$ has no prime divisor at most $A$,
so every $2\le a\le A$ is a unit.  For every one of these bases and every
$k\ge1$,

$$
 a^{k(N-1)}\equiv1\pmod N,
 \qquad h_{a,k}=D_{a,k}=N.                               \tag{10}
$$

Hence no fixed finite base bank, even with an unbounded multiplier budget,
uniformly separates all inputs in this family.  This does **not** disprove a
base budget growing as a polynomial in $\log N$: the arithmetic-progression
theorem is being applied with fixed $M$, and no uniform quantitative relation
between $A$ and the resulting $N$ is asserted here.

## Relation to prior methods

The power-gcd mechanism is classical.  Pollard's original $p-1$ method is
the standard smooth-exponent instance [Pollard 1974](https://doi.org/10.1017/S0305004100049252).
Pomykała and Radziejewski explicitly organize related gcds as
Fermat--Euclid compositeness witnesses and identify small-base exceptional
characters as the selection obstruction in their stronger oracle setting
[*Integer factoring and compositeness witnesses*](https://nutmic2019.imj-prg.fr/confpapers/FactoringWitnesses.pdf).
The infinite obstruction (10) uses
[Wright's arithmetic-progression theorem](https://doi.org/10.1112/blms/bdt013),
together with Korselt's classical criterion.  Equations (2), (3), and (6)
are elementary order identities; no priority claim is made for them.  The
specific contribution of this note is the exact saturation and canonical
primary-component partition formulation, with a transparent sufficient
bit-complexity condition and its exact Korselt endpoint.

The companion `verify_factor_fermat_residual_partition.py` exhaustively checks
(3)--(9), the refinement theorem, repeated-prime saturation and the
semiprime specialization on fixed toy ranges.  The checker is evidence for
the finite identities only; it is not evidence that the separation condition
holds at all sizes.
