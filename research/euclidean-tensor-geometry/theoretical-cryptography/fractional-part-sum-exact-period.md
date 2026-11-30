# The exact period of a rational fractional-part sum

This note determines the full minimum period of a finite rational linear
combination of unshifted fractional parts on the integers. It gives an
exact polynomial-bit algorithm that does not factor the denominators.
As an application to an integer \(N\), this particular form of periodic
encoding cannot reveal a proper divisor that is not already present in a
gcd of an explicit numerator with \(N\).

## Theorem

Let \(F(t)=\sum_{i=1}^m c_i\{r_i t\}\) for \(t\in\mathbb Z\), with
\(c_i,r_i\in\mathbb Q\) given in binary. Combine identical reduced
fractions \(r_i\bmod 1=u/d\), and ignore denominator one. For each
remaining denominator \(d\ge2\), let \(c_d(u)\) be the aggregate
coefficient at a unit numerator \(u\bmod d\), taking missing
coefficients as zero. Call the denominator active if this group
contributes a nonzero function.

* For \(d=2\), the group is active precisely when \(c_2(1)\ne0\).
* For \(d>2\), it is inactive exactly when
  \[
    \sum_{u\bmod d} c_d(u)=0
    \quad\hbox{and}\quad
    c_d(u)=c_d(-u)\ \text{for every unit }u\bmod d .
  \]

The minimum positive period of \(F\) is the least common multiple of
the active denominators, with empty least common multiple one. All
these tests and the period can be computed in deterministic polynomial
time in the total binary description length, with no enumeration of
residues of an unlisted numerator.

## Proof

Write \(s_{u,d}(t)=\{ut/d\}\). With the discrete Fourier convention
\(\widehat s(1)=d^{-1}\sum_{t\bmod d}s(t)\exp(-2\pi it/d)\),
substitute \(x=ut\bmod d\) and \(v=u^{-1}\bmod d\) in this sum.
The elementary identity
\(\sum_{x=0}^{d-1}xz^x=-d/(1-z)\) for \(z^d=1,\ z\ne1\) gives
\[
 \widehat s_{u,d}(1)
   =-\frac{1}{d(1-\exp(-2\pi i v/d))}
   =-\frac1{2d}+\frac{i}{2d}\cot(\pi v/d).
\]
The real part of the Fourier coefficient of the whole denominator
group vanishes exactly when the displayed coefficient sum is zero.
For \(d>2\), choose one representative from each pair \(\{v,-v\}\)
of units. The cotangents on those representatives are linearly
independent over \(\mathbb Q\) by the \(k=1\) case of
[Tadashige Okada's theorem, Acta Arithmetica 38 (1981), p. 341](https://doi.org/10.4064/aa-38-4-341-345).
Since inversion permutes the unordered pairs and cotangents are odd
under negation, the imaginary part vanishes exactly when
\(c_d(u)=c_d(-u)\) for every \(u\). If both tests hold, the entire
group is identically zero: pair the summands and use
\(s_{u,d}(t)+s_{-u,d}(t)=\mathbf1_{d\nmid t}\).
For \(d=2\), the Fourier coefficient is simply \(-c_2(1)/4\).
Thus every active group has a nonzero Fourier coefficient at a
character of order exactly its denominator.

Let \(M\) be the least common multiple of the active denominators and
consider Fourier coefficients on \(\mathbb Z/M\). For an active
denominator \(d\) maximal under divisibility, a character of order
\(d\) can receive contributions only from groups with denominators
multiples of \(d\), hence only from this group. Its coefficient at
frequency \(M/d\) is the same as its nonzero coefficient at frequency
one on \(\mathbb Z/d\). Consequently any period must be a multiple
of every such maximal denominator, hence of \(M\). The reverse
divisibility is immediate as \(M\) is a common period.

Algorithmically, coefficient tests use only exact rational
arithmetic: the product of the input coefficient denominators is a
common denominator of bit length at most the total input length.
Group reduced slopes by denominator and numerator, and test every
present numerator and its negative, treating absent ones as zero.
All gcds, products, coefficient accumulations and the final lcm have
bit sizes polynomial in the input length. This requires neither
complex approximation nor factoring even one denominator.

## Scope and an arithmetic consequence

A cancellation really can remove a whole group:
\(\{t/5\}+\{-t/5\}-\{2t/5\}-\{-2t/5\}=0\). Adding \(\{t/3\}\)
gives period three rather than fifteen.

If all \(r_i=a_i/N\), every reduced denominator divides \(N\).
A period strictly between one and \(N\) implies that at least one
active group has denominator \(1<d<N\); any numerator producing
that denominator already satisfies \(\gcd(a_i,N)=N/d\).
This applies to an explicitly supplied finite list of these terms,
not to arbitrary periodic functions, shifted fractional parts, or
higher-dimensional Ehrhart enumerators. In particular it does not
give a new integer-factorization method. For the broader
fixed-dimensional Ehrhart period-testing problem, see
[Kevin Woods, *Computing the Period of an Ehrhart Quasi-Polynomial*](https://doi.org/10.37236/1931).
