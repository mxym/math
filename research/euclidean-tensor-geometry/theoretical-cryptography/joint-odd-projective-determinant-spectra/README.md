# Joint odd-primary spectra and small excess

For an arbitrary finite subgroup of rational projective linear matrices,
this package classifies the possible rational dimensions when *all*
chosen odd-primary positive determinant-image types are specified.
The permitted dimensions form the additive semigroup of all products
of their two local dimension generators. A sum of products can occur
even when the dimension does not itself factor into admissible
one-prime dimensions.

At the exact joint minimum, the even magnitude subgroup can be exactly
any subgroup of the square classes of the odd primes with noncyclic
types. When the odd types are elementary of even rank, the proof
also identifies the whole projective group there.

For one noncyclic odd prime with minimum dimension `d_p`, at
`m*d_p` and `1<=m<p`, the power needed to send all other
magnitude classes into the possible `sqrt(p)` class divides
`m`. This condition is exactly sufficient for a prescribed
cyclic complement.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_modules.py
python3 -B verify_spectra.py
```

These are abstract arithmetic statements, not claims about actual
cryptographic systems or the unrestricted dyadic spectrum.
