# Binomial shadows of affine-linear hulls

An ordinary algebraic closure of integer exponents is not the right
invariant for their monomial observations. The proof identifies exactly
which finite union of affine-linear exponent spaces can be replaced
by a union of binomial cosets in the torus.

- Arbitrary finite monomial generators (including singular or
  noncommuting ones) and an explicit regular word filter give effective
  full and stabilized tail closures for nonzero algebraic inputs.
- Universal and eventual-universal character equality lie in
  deterministic polynomial bit time, including finite torsion.
- At fixed multiplicative rank and Laurent term count, polynomial
  tensor test sets suffice without computing the closure; rational
  modular checking gives coRP.
- With only a regular filter varying, any-hit and infinitely-many
  distinct hits are already undecidable for four fixed strictly
  positive 14 by 14 exponent matrices with entries 1 or 2.

The lower result is about formal word languages and a mathematical
orbit, and does not negate the universal algorithms. Prior linear
hull, weighted automata and correspondence results are distinguished
in UPSTREAM.md. Neither full closure computation nor expanded-value
arithmetic is claimed polynomial.

Run the following independent finite consistency controls:

```sh
sha256sum -c SHA256SUMS
python3 check_affine_shadows.py
python3 check_regular_observations.py
```

They check exact character rank, tensor representatives, small
torsion span tails and the fixed formal bit construction; they
are not implementations of the arbitrary linear-hull algorithm.
