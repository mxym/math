# Effective divisors for fixed expanding toric bases

For every **fixed** nonnegative expanding input exponent matrix, and
every signed integer output coupling, this note computes the complete
formal Laurent relation lattice in deterministic polynomial bit time.
The input matrix needs no inequality between its least singular value
and its `p`-primary Smith invariants, and can have a non-rational
spectrum or nontrivial Jordan blocks.

The essential step replaces a single reduced-Newton-width growth
estimate by four shape mechanisms: changing archimedean ratios,
changing `p`-adic depth differences, positive normalized mass
growth, and an exact unipotent shear. The last mechanism can require
long ancestry, but its reduced forward transforms have only polynomial
degree. The result extends the earlier full structural theorem by
computing its residual lattice and not only the finite radical part.

The variable count and base matrix are fixed; labels use dense
polynomials and written binary multiplicities. Outputs are compact
products, not a dense Gröbner basis or evaluation at a specialized
point. See [PROOF.md](PROOF.md) for the precise model,
[UPSTREAM.md](UPSTREAM.md) for pinned dependencies.

```sh
python3 verify_support_congruences.py
python3 verify_newton_clocks.py
sha256sum -c SHA256SUMS
```

These standard-library scripts test exact finite controls, not the
universal complexity theorem.
