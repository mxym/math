# Nonlinear weighted product values

For normalized signed binomial labels and a raw weight `tau >= 2`,
the paper classifies when a single weighted infinite product value at
any nonzero interior algebraic point is algebraic or transcendental,
under `b > tau^(sqrt(2))`. The criterion is exactly the same folded
signature that classifies functional rationality. The result also
finds every Laurent binomial relation over the algebraic numbers within a same-weight family,
without claiming the complete nonlinear joint ideal.

The proof uses an explicit quadratic function-level contact bound for
the nonlinear recurrence and a moving-radius Taylor height estimate,
followed by the product formula. It does not use a linear lifting
theorem for the raw weighted product.

```sh
python3 verify_integer_pade.py
python3 verify_resultant_contact.py
sha256sum -c SHA256SUMS
```

The finite exact tests illustrate constructions in [PROOF.md](PROOF.md);
[UPSTREAM.md](UPSTREAM.md) gives the exact prior comparison.
