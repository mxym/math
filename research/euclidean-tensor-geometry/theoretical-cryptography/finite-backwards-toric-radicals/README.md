# Finite backwards divisors and the radical part of toric Mahler systems

For any nonnegative input exponent matrix whose row sums are at least two
and whose eigenvalues all have modulus greater than one, this note
determines the form of every algebraic relation for a normalized
multiplicative system with arbitrary signed output coupling. It removes the
previous quantitative Smith expansion bound from the classification, but
not from the existing polynomial-time residual-lattice algorithm.

Finite backwards prime divisors are exactly Laurent support differences
in an ordinary Frobenius-slope eigenspace. Only those slopes that meet the
nonnegative orthant can contribute at the formal origin. They give an
explicit finite prime-to-characteristic radical factor. All remaining
algebraic monomials are rational. The exact Laurent relation ideal is
binomial, and the index between algebraic and rational monomial lattices
gives the finite field degree before adjoining the independent variables.

- [Statement and proof](PROOF.md)
- [Exact dependencies and nearby work](UPSTREAM.md)
- [Replay output](RESULTS.txt)

```sh
python3 verify_finite_backwards_supports.py
python3 verify_radical_factors.py
sha256sum -c SHA256SUMS
```

Both scripts use only the Python standard library. They test finite exact
identities and examples; the general statements are proved in the text.
