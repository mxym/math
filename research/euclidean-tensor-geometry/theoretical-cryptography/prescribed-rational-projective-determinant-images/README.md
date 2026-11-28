# Prescribed determinant images over the rationals

This package treats a specified finite group of **positive rational
radical classes**, not just its abstract type. If its odd part has
order `n_o`, and its 2-primary cyclic factors have orders `2^e_i`,
put

```text
d_* = n_o * 2^(sum(e_i) - floor(r/2)).
```

For each specified image the rational projective dimensions are
exactly all positive multiples of either `d_*` or `2*d_*`.
Theorem 1 gives a finite arithmetic test for which progression
occurs, using central fields of prescribed degree, an explicit bound
on root-of-unity phases, and splitting of rationalizable quaternion
tensors. It includes prescribed non-elementary images and shows
that the larger progression is sometimes mandatory.

For elementary classes, Section 4 gives smaller tests, including
a finite binary criterion when all supporting primes are 1 mod 8.
Section 5 realizes arbitrary decomposable binary local constraints
and specifies the separate symbolic NP/#P result. No polynomial-time
arithmetic lower bound, general group-order bound, or cryptographic
claim is made.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_local.py
python3 -B verify_hilbert.py
```

The checks use Python 3.10+ and integer arithmetic only.
They independently verify the local fixtures and the second
checks the symbolic construction on finite examples.
See UPSTREAM.md for primary sources and boundaries.
