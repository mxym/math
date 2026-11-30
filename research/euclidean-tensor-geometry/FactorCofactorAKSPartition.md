# A cofactor-localized AKS residual partition

This note records a deterministic, input-only factor partition obtained from
the polynomial congruence underlying the AKS primality test.  The AKS
congruence itself is classical.  The point here is an exact localization at
each prime divisor: modulo a prime $p\mid N$, the residual for exponent $N$
is a Frobenius permutation of the residual for the unknown cofactor $N/p$.
This gives a canonical factor splitter without knowing that cofactor.

Let

$$
 N=\prod_i p_i^{e_i},\qquad b=\lceil\log_2N\rceil,
$$

where the factorization is for analysis only.  For integers $r\ge2$ and
$a\ge0$, work in the cyclic polynomial ring

$$
 R_{N,r}=(\mathbb Z/N\mathbb Z)[X]/(X^r-1)
$$

and compute

$$
 P_{N,r,a}(X)=(X+a)^N-X^N-a
              =\sum_{j=0}^{r-1}c_jX^j\quad\hbox{in }R_{N,r}.       \tag{1}
$$

Define the coefficient content and its primary saturation by

$$
 h_{r,a}=\gcd(N,c_0,\ldots,c_{r-1}),\qquad
 D_{r,a}=\gcd(N,h_{r,a}^{,b}).                                  \tag{2}
$$

The power may be evaluated modulo $N$.

## Exact local selector

For a prime $p\mid N$, let

$$
 \varepsilon_{p;r,a}(N)=
 \mathbf 1\!\left[P_{N,r,a}(X)=0
 \text{ in }(\mathbb F_p[X]/(X^r-1))\right].                      \tag{3}
$$

Then

$$
 D_{r,a}=\prod_{\substack{p_i^{e_i}\parallel N\\
                    \varepsilon_{p_i;r,a}(N)=1}}p_i^{e_i}.         \tag{4}
$$

Indeed, $p$ divides $h_{r,a}$ exactly when every coefficient in (1)
vanishes modulo $p$.  If it does, the power $b\ge e_i$ supplies the whole
primary component; otherwise $p$ supplies none.

The local test has a more revealing cofactor form.  Suppose
$\gcd(N,r)=1$, fix $p\mid N$, and put $m=N/p$ (even when $p^2\mid N$).
In characteristic $p$, the freshman's-dream identity gives

$$
 P_{N,r,a}(X)
 = (X^p+a)^m-X^{pm}-a
 = \sigma_p\big((X+a)^m-X^m-a\big),                               \tag{5}
$$

where $\sigma_p(f(X))=f(X^p)$.  Since $p\nmid r$, multiplication by
$p$ permutes the exponents modulo $r$, so $\sigma_p$ is an automorphism of
$\mathbb F_p[X]/(X^r-1)$.  Consequently

$$
 \varepsilon_{p;r,a}(N)=1
 \iff
 (X+a)^{N/p}\equiv X^{N/p}+a\pmod{p,\ X^r-1}.                    \tag{6}
$$

Thus a computation made solely with $N$ selects the prime components whose
unknown cofactors pass a bounded AKS-type congruence modulo that component.
If $1<\gcd(N,r)<N$, the preliminary gcd has already factored $N$; otherwise
(5) applies to every prime divisor for the tested $r$.

## Partition and bit complexity

Fix budgets $R,A$.  Give each distinct prime divisor the Boolean fingerprint

$$
 \mathcal A_{R,A}(p)=
 \big(\varepsilon_{p;r,a}(N)\big)_{
          2\le r\le R,\ 0\le a\le A}.                            \tag{7}
$$

Starting from the single block $N$, refine by the divisors $D_{r,a}$.
Exactly as for any family of whole-primary-component selectors, the final
blocks are

$$
 \prod_{\mathcal A_{R,A}(p_i)=v}p_i^{e_i},                        \tag{8}
$$

one for every occurring fingerprint $v$.  Hence pairwise distinct
fingerprints give the complete prime-power factorization.

For every fixed $c$, this yields a deterministic polynomial-bit factoring
algorithm on the class where separation holds for $R,A\le b^c$.  Binary
exponentiation in $R_{N,r}$ uses $O(b)$ cyclic polynomial multiplications;
even naive multiplication takes $O(r^2)$ coefficient operations modulo
$N$.  There are $O(RA)$ tests, followed by gcds, exact roots and
deterministic primality tests.  All parameters and candidates are generated
directly from $N$ by enumerating $r,a$; no unknown factor or local primitive
root is used to choose them.

## Separation from the order-signature mechanism

The selector is not a multiplicative-order threshold.  For example,

$$
 N=65700513721=2221\cdot4441\cdot6661                              \tag{9}
$$

is Carmichael and has
$\operatorname{ord}_{2221}(2)=\operatorname{ord}_{4441}(2)
=\operatorname{ord}_{6661}(2)=2220$.  Thus the complete prime-adic order
signature at base $2$ is constant.  Nevertheless the input-generated test
$(r,a)=(8,1)$ gives

$$
 D_{8,1}=4441.                                                     \tag{10}
$$

Smaller toy examples include $D_{4,2}=51$ for $N=561$ and
$D_{3,2}=65$ for $N=1105$.

## Scope and prior art

The polynomial congruence (1), its efficient evaluation modulo $X^r-1$,
and the Frobenius step used in (5) are classical AKS ingredients; no
priority claim is made for them.  See Agrawal, Kayal and Saxena,
[*PRIMES is in P*](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n2-p12.pdf).
The contribution claimed here is only the exact cofactor-local selector,
primary saturation, and canonical partition statement (4)--(8).

No theorem here says that polylogarithmic $R,A$ separate every integer.
The AKS primality theorem proves that a suitable family detects
compositeness, not that coefficient contents must split distinct prime
components.  A residual can be nonzero modulo every prime divisor, yielding
$D_{r,a}=1$, or zero modulo all of them, yielding $D_{r,a}=N$.  Establishing
a uniform cofactor-separation theorem is the remaining gap.

The companion `verify_factor_cofactor_aks_partition.py` checks (4)--(8),
including repeated-prime saturation and the examples (9)--(10), on fixed
toy ranges.  It is finite verification of the identities, not evidence for
uniform separation.
