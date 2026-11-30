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
 \quad D_{a,k}=\gcd(N,h_{a,k}^{,b}).                    \tag{1}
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

## Exact interpretation of the budget $K$

For a fixed base $a$, the bits
$\big(\mathbf1_{t\mid k}\big)_{1\le k\le K}$ have the following simple
form.  If $t\le K$, the first $1$ occurs at $k=t$; if $t>K$ or
$t=\infty$, all bits are zero.  Therefore two primes $p,q$ are separated by
some $k\le K$ at the base $a$ if and only if

$$
 t_{p,a}\ne t_{q,a}
 \quad\hbox{and}\quad
 \min(t_{p,a},t_{q,a})\le K,                              \tag{6}
$$

with the evident convention for $\infty$.  Thus the theorem's hypothesis is
equivalently a pairwise small-residual-order condition, not an opaque
condition on the computed gcds.

For a product of two distinct primes $N=pq$, (2) becomes

$$
 t_{p,a}=\frac{\operatorname{ord}_p(a)}
 {\gcd(\operatorname{ord}_p(a),q-1)},\qquad
 t_{q,a}=\frac{\operatorname{ord}_q(a)}
 {\gcd(\operatorname{ord}_q(a),p-1)},                    \tag{7}
$$

when $a$ is coprime to $pq$.  This follows from
$pq-1\equiv q-1\pmod{\operatorname{ord}_p(a)}$ and its symmetric version.
At $k=1$, simultaneous local acceptance is exactly the ordinary Fermat
pseudoprime collision.  The larger-$k$ family resolves the full truncated
residual order rather than recording only that single bit.

## What remains open

The theorem does **not** prove that polynomial budgets $A,K$ always suffice.
Primes whose residual orders exceed $K$ at every tested base have identical
all-zero local fingerprints, and equal small residual orders can also collide.
No unconditional theorem here supplies a separating polylogarithmic base for
every pair of prime divisors.  Thus (1)--(7) isolate a concrete deterministic
selection condition, but do not close worst-case classical integer
factorization.  The construction is independent of carry-Fourier completion:
it uses no digit-product aggregation, and in particular does not repair the
integer-equality aliasing in that approach.

The companion `verify_factor_fermat_residual_partition.py` exhaustively checks
(3)--(7), the refinement theorem, repeated-prime saturation and the
semiprime specialization on fixed toy ranges.  The checker is evidence for
the finite identities only; it is not evidence that the separation condition
holds at all sizes.
