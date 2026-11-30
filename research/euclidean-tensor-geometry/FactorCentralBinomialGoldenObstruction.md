# A golden-ratio obstruction for scaled central-binomial gcd banks

## Scope

For a squarefree integer `N` and a positive integer `a`, consider

\[
H_a(N):=\gcd\!\left(N,{2aN\choose aN}\right).
\]

Kummer's theorem makes this an exact local carry selector.  A tempting
strategy is therefore to test all small multipliers `a` and hope that one
of their carry patterns separates the prime divisors of `N`.

The theorem below rules out that particular strategy on an infinite family
of balanced semiprimes.  It is **not** a lower bound for computing a single
`H_a`, for arbitrary binomial selectors, or for integer factorization.

## The theorem

Let

\[
\varphi=\frac{1+\sqrt5}{2}.
\]

### Theorem (simultaneous obstruction)

For every real `eta` with

\[
0<\eta<\frac{19}{80},
\]

there are infinitely many pairs of odd primes `p<q`, with

\[
\frac qp\longrightarrow\varphi,
\]

such that, for `N=pq`,

\[
H_a(N)\in\{1,N\}
\qquad(1\le a\le p^\eta).
\]

In particular, for every fixed `C>0`, there are infinitely many balanced
semiprimes `N=pq` for which

\[
H_a(N)\in\{1,N\}
\qquad\left(1\le a\le (\log N)^C\right).
\]

Both prime factors in this family exceed `(log N)^K` for every fixed `K`.

## Proof

### 1. Exact two-digit carry criterion

Fix odd primes `p<q<2p`, put `r=q/p`, and let `1<=a<=A`.  Suppose

\[
p>4A+2.
\]

For the prime `p`, Kummer's theorem says that `p` divides
`binom(2aN,aN)` exactly when adding `aq` to itself in base `p` creates a
carry.  Write

\[
aq=u p+v,\qquad 0\le v<p.
\]

Here `u=floor(ar)<2A`.  A units carry occurs exactly when `2v>=p`.
Even if that carry occurs, the next digit is at most `2u+1<4A+1<p`, so
there is no higher carry.  Since `p` is odd,

\[
p\mid {2aN\choose aN}
\quad\Longleftrightarrow\quad
\{ar\}>\frac12.                                      \tag{1}
\]

The same argument in base `q`, now writing `ap=u'q+v'` and using
`u'=floor(a/r)<A`, gives

\[
q\mid {2aN\choose aN}
\quad\Longleftrightarrow\quad
\{a/r\}>\frac12.                                     \tag{2}
\]

This proves both that only two digits matter and that a units carry cannot
propagate into an unaccounted higher carry.

### 2. Stability at both discontinuities

The indicator `1_{{x}>1/2}` changes when `x` crosses either an integer
(the `1 -> 0` wrap) or a half-integer (the `0 -> 1` crossing).  Thus its
full boundary set is `(1/2)Z`, not merely `Z+1/2`.

The golden ratio stays quantitatively away from all of those boundaries.
There is an absolute constant `c>0` such that

\[
\operatorname{dist}\!\left(a\varphi,\frac12\mathbb Z\right)
\ge \frac c a                                             \tag{3}
\]

for every positive integer `a`.  Here is an elementary proof.  Put
`y=m/(2a)`.  If `y` is in a fixed bounded neighbourhood of `phi`, then

\[
|y^2-y-1|
=\frac{|m^2-2am-4a^2|}{4a^2}
\ge\frac1{4a^2},
\]

because the numerator is a nonzero integer.  Factoring
`y^2-y-1=(y-phi)(y+1/phi)` and bounding the second factor gives
`|a phi-m/2| >= c/a`.  Outside that neighbourhood the same inequality is
immediate after decreasing `c`.

Also `1/phi=phi-1`, so

\[
\{a\varphi\}=\{a/\varphi\}                              \tag{4}
\]

for every integer `a`.  From (3), there is an absolute `c_0>0` such that,
whenever

\[
|r-\varphi|<\frac{c_0}{A^2},                            \tag{5}
\]

neither `ar` nor `a/r` crosses any point of `(1/2)Z` as `r` moves from
`phi` to its stated value, for any `1<=a<=A`.  Indeed,

\[
|ar-a\varphi|\le a|r-\varphi|,
\]

and, since `r>1`,

\[
\left|\frac a r-\frac a\varphi\right|
=\frac{a|r-\varphi|}{r\varphi}
\le a|r-\varphi|.
\]

Equations (3)--(5) therefore imply

\[
\mathbf 1_{\{ar\}>1/2}=\mathbf 1_{\{a/r\}>1/2}
\qquad(1\le a\le A).                                  \tag{6}
\]

This explicitly controls both half-integer crossings and the `0/1` wrap
of the fractional part.

### 3. Infinitely many prime pairs

Baker, Harman and Pintz proved that, for all sufficiently large `x`, the
interval

\[
[x-x^{0.525},x]
\]

contains a prime (Theorem 1 of *The Difference Between Consecutive Primes,
II*, Proc. London Math. Soc. 83 (2001), 532--562).

Take any sufficiently large prime `p`, set `x=phi p`, and choose a prime
`q` in that interval.  Then

\[
0\le\varphi-\frac qp
\ll p^{-0.475}=p^{-19/40}.                              \tag{7}
\]

For large `p` we also have `p<q<2p`.  Fix any
`eta<19/80` and put `A=floor(p^eta)`.  Because

\[
2\eta<\frac{19}{40},
\]

equation (7) is `o(A^{-2})`, so (5) holds for all sufficiently large `p`.
Also `p>4A+2`.  Combining (1), (2), and (6), the primes `p` and `q` have
the same divisibility bit in every `H_a(N)` with `a<=A`.  Since `N=pq`,
each such gcd is consequently either `1` or `N`.

There are infinitely many choices of the starting prime `p`, proving the
first statement.  For a fixed `C>0`, `(log N)^C<p^eta` eventually, which
proves the stated polylogarithmic corollary with the quantifiers

\[
\forall C>0\;\exists N_0(C)\;\exists\text{ infinitely many }N>N_0(C).
\]

Finally `q/p -> phi`, so `p` and `q` are both comparable to `sqrt(N)` and
hence dominate every fixed power of `log N`.

## What this does and does not establish

The result blocks one concrete repair of the central-binomial selector:
enumerating every multiplier in a polynomial-in-bitlength bank.  In fact,
the proved bank is much larger, of size `p^eta=N^{eta/2+o(1)}` for every
`eta<19/80`.

It does **not** show that `H_a(N)` is hard to compute, that another family
of binomial coefficients must fail, or that factoring has any particular
lower bound.  A factorization-free fast algorithm for even one useful
`H_a` could still be significant.

## Prior-art boundary

* Kummer's carry theorem is classical.
* `gcd(n,binom(2n,n))` is OEIS A071416.
* Cui and Yang, *The distribution of greatest common divisors of binomial
  coefficients and their upper indices*, arXiv:2611.25794, study fixed
  `d,j` asymptotics for `gcd(m,binom(dm,jm))` using simultaneous carry
  conditions.
* Baker--Harman--Pintz supply the short-interval prime input used above.

Searches by the exact scaled gcd, simultaneous Kummer carry, and
golden-ratio formulations did not locate this growing-bank obstruction.
That negative search is not a claim of bibliographic completeness.  The
claim here is only the theorem proved above, not novelty of the underlying
gcd or carry criterion.

## Verification

Run

```bash
python3 verify_factor_central_binomial_golden_obstruction.py
```

The script checks the Legendre/Kummer divisibility identity, the exact
two-digit reduction including higher-digit carries, and several finite
prime-pair banks near the golden ratio.  These checks are independent of,
and do not replace, the asymptotic Baker--Harman--Pintz input.

