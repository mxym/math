# Primary dimension spectra for finite rational projective determinant images

For an arbitrary finite rational projective group, take the positive
determinant-root classes modulo positive rationals. For an odd prime
`p), prescribe the type of the `p`-part by decreasing cyclic
exponents `e_1,...,e_r`. Set `L=sum(e_i)` and
`B=1+e_4+e_6+...` if `r>=2`, otherwise `B=0`.
The exact dimensions are positive nonnegative integer combinations of
`p^L` and `(p-1)*p^(L-B)`. The type result holds at 2 as well
when the class of `sqrt(2)` is excluded. With no exclusion, the
dyadic part has order dividing `2^(2*v_2(d))`, sharply.

Combining the primary results gives the absolute divisibility
`[K:Q] | d^2` for the least real lifting field in given rational
coordinates. Mixed-prime joint attainability and the full dyadic
type spectrum with the square-root-of-two class are not claimed.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_modules.py
python3 -B verify_spectrum.py
```

The finite replays independently check examples, primary combinatorics,
local primes, and the exact dyadic norm calculation. This is abstract
representation theory and number theory, not a cryptographic claim.
