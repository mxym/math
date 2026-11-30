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

## A classical 2-adic lift that does separate the Korselt block

The preceding collision is specific to the single Fermat exponent and all
its multiples.  On an odd squarefree Carmichael number there is a standard
strong-witness refinement.  Write

$$
 N-1=2^s u,\qquad u\text{ odd},
$$

and for a unit base put
$\nu_{p,a}=v_2(\operatorname{ord}_p(a))$.  Then for
$0\le j\le s$,

$$
 G_{a,j}=\gcd(N,a^{2^j u}-1)
 =\prod_{\substack{p\mid N\\\nu_{p,a}\le j}}p.           \tag{10}
$$

All local orders divide $N-1$ by Korselt's criterion, so removing the
$2$-part leaves precisely the threshold in (10).  Consequently the chain
$G_{a,0},\ldots,G_{a,s}$ partitions the prime factors according to their
$2$-adic order valuations.  It gives a nontrivial split exactly when these
valuations are not all equal.  This is the classical Miller--Rabin / strong
pseudoprime criterion, restated as an exact factor partition rather than a
new witness theorem.

Unlike the Fermat fingerprints, this refinement has no all-base Korselt
collision.  For distinct odd primes $p,q\mid N$, CRT can choose a unit that
is $1$ modulo $p$ and a primitive root modulo $q$; its two valuations are
$0$ and $v_2(q-1)\ge1$.  Again this is only an existence statement using the
unknown factors.  Finding a small separating base is exactly the strong-
witness selection problem.

### The full prime-adic order signature

The same elementary threshold identity is not special to $2$.  Let
$\ell$ be any prime divisor of $N-1$, write
$N-1=\ell^s u$ with $\ell\nmid u$, and keep $N$ odd, squarefree and
Carmichael.  For a unit base define
$\nu^{(\ell)}_{p,a}=v_\ell(\operatorname{ord}_p(a))$.  Then

$$
 G^{(\ell)}_{a,j}=\gcd(N,a^{\ell^j u}-1)
 =\prod_{\substack{p\mid N\\\nu^{(\ell)}_{p,a}\le j}}p,
 \qquad 0\le j\le s.                                    \tag{11}
$$

Thus the prime-adic chain splits exactly when the local $\ell$-adic order
valuations are not all equal.  Refining by several $\ell$ and $a$ groups
the prime factors by their full tested valuation signatures.  In particular,
if bases $a\le A$ and primes $\ell\le L$ dividing $N-1$ give pairwise
different signatures for the prime divisors, these gcd chains factor $N$.
For $A,L\le(\log N)^c$ this is a deterministic polynomial-bit procedure:
trial division finds the relevant $\ell$, each chain has at most
$\log_2N$ levels, and all exponents have $O(\log N)$ bits.  A base sharing a
factor with $N$ is handled first by its ordinary gcd.

This is again an order identity and a sufficient-class theorem, not a
uniform small-signature result.  It can nevertheless be strictly stronger
than the $2$-adic chain at the same base.  For example,
$561=3\cdot11\cdot17$ and $a=50$ have local $2$-adic order valuations
$(1,1,1)$, so (10) is trivial, whereas the $5$-adic valuations are
$(0,1,0)$ and $\gcd(561,50^{112}-1)=51$.

If all prime divisors $\ell$ of $N-1$ are included, every chain at one
unit base $a$ is trivial exactly when $\operatorname{ord}_p(a)$ is the
same for every $p\mid N$: equality of all prime-adic valuations is equality
of the orders themselves.  For squarefree composite $N$, this is precisely
the established notion of an **overpseudoprime to base $a$**, equivalently
invariance of the order over all divisors $d>1$ of $N$.  Thus the full
prime-adic obstruction already has a name and literature; (11) is a factor-
partition restatement, not a new pseudoprime class.  See Shevelev et al.,
[*Overpseudoprimes, and Mersenne and Fermat Numbers as Primover Numbers*](https://www.math.bgu.ac.il/~shevelev/shevelev_et_alJIS2012.pdf).
There are Carmichael examples, not merely general overpseudoprimes.  A
fully explicit one is

$$
 65700513721=2221\cdot4441\cdot6661,
 \qquad \operatorname{ord}_{2221}(2)
 =\operatorname{ord}_{4441}(2)
 =\operatorname{ord}_{6661}(2)=2220.                    \tag{12}
$$

Each displayed prime minus one divides $65700513720$, so Korselt's
criterion applies.  Yet every complete prime-adic chain at base $2$ is
trivial by the equal orders.  This is a certified counterexample to using
that one base even when every prime divisor of $N-1$ is allowed; it is not
an asymptotic lower bound for a growing multi-base bank.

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
 \qquad h_{a,k}=D_{a,k}=N.                               \tag{13}
$$

Hence no fixed finite base bank, even with an unbounded multiplier budget,
uniformly separates all inputs in this family.  This does **not** disprove a
base budget growing as a polynomial in $\log N$: the arithmetic-progression
theorem is being applied with fixed $M$, and no uniform quantitative relation
between $A$ and the resulting $N$ is asserted here.

There is a narrow input-generated extension that is worth separating from a
genuinely adaptive rule.  Fix integer polynomials
$F_1(X),\ldots,F_r(X)$.  There are infinitely many Carmichael numbers $N$
for which every Fermat splitter (1) using a base $F_i(N)$ is trivial for
every $k$.  Put $c_i=F_i(0)$ and let $M$ contain every prime dividing a
nonzero $c_i$.  Choose a Carmichael number $N\equiv1\pmod M$ by Wright's
theorem.  Since

$$
 F_i(N)\equiv c_i\pmod N,                                \tag{14}
$$

a zero constant term gives $D_{F_i(N),k}=1$, while a nonzero constant term
is coprime to $N$ and gives $D_{F_i(N),k}=N$.  This only defeats a fixed
finite list of polynomial evaluation rules, which modulo $N$ were fixed
constants all along.  It says nothing about an arbitrary algorithm that
computes bases from the full binary representation of $N$, or about a list
whose length and defining rules grow with $N$.

## Relation to prior methods

The power-gcd mechanism is classical.  Pollard's original $p-1$ method is
the standard smooth-exponent instance [Pollard 1974](https://doi.org/10.1017/S0305004100049252).
Pomykała and Radziejewski explicitly organize related gcds as
Fermat--Euclid compositeness witnesses and identify small-base exceptional
characters as the selection obstruction in their stronger oracle setting
[*Integer factoring and compositeness witnesses*](https://nutmic2019.imj-prg.fr/confpapers/FactoringWitnesses.pdf).
The no-split endpoint of the complete prime-adic signature is the classical
overpseudoprime condition cited above.
The infinite obstruction (13) uses
[Wright's arithmetic-progression theorem](https://doi.org/10.1112/blms/bdt013),
together with Korselt's classical criterion.  Equations (2), (3), and (6)
are elementary order identities; no priority claim is made for them.  The
specific contribution of this note is the exact saturation and canonical
primary-component partition formulation, with a transparent sufficient
bit-complexity condition and its exact Korselt endpoint.

There is a precise quantitative distinction between enumerating small bases
and generating bases from the particular input.  Put

$$
 L(x)=(\log x)^{1/(3\log\log\log x)}.
$$

Alford, Granville and Pomerance proved that infinitely many Carmichael
numbers $N$ have least strong witness greater than $L(N)$.  For those inputs
every consecutive base below $L(N)$ is a unit and all the chains (10), as
well as all Fermat splitters (1), are trivial.  Their stronger bank theorem
says that, for every sufficiently large $x$ and every predetermined set
$W$ of at most $L(x)$ integers, more than
$x^{1/(35\log\log\log x)}$ Carmichael numbers $N\le x$ have no strong
witness in $W$.  Such a bank yields no nontrivial factor in (10) or (1).
See [*On the difficulty of finding reliable witnesses*](https://math.dartmouth.edu/~carlp/PDF/reliable.pdf),
Theorems 1 and 3.

These bounds are $(\log N)^{o(1)}$, not a fixed positive power of
$\log N$.  They also concern consecutive bases or a bank chosen independently
of the eventual input.  A family of test bases computed from $N$ itself is
not covered: proving a comparable lower bound there would require a genuine
algorithmic lower bound and is not inferred from the Carmichael construction.

The companion `verify_factor_fermat_residual_partition.py` exhaustively checks
(3)--(11), the refinement theorem, repeated-prime saturation and the
semiprime specialization on fixed toy ranges.  The checker is evidence for
the finite identities only; it is not evidence that the separation condition
holds at all sizes.
