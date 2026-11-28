# Exact finite checks

Both scripts use BigInt rational arithmetic in standard JavaScript, with no dependencies. Run `node check_fixed_alphabet.js` and `node check_relative_metrics.js`, then `sha256sum -c SHA256SUMS`.

Expected stdout:

```text
critical alphabet / laws / signed slopes / determinant ties: 486 13 24 4
factor/inverse panels / small overlaps / relative quotient panels: 432 328 150
```

The first enumerates the entire fixed alphabet and computes the four class energies and four covariance determinants exactly at rational perturbations of both signs, including their tied value per rank at the limiting uniform law. The second checks the determinant and inverse identities, including large singular individual signals, and Schur quotient covariance stability under relative weight perturbations and large coordinate scaling. Finite checks are not substitutes for the general bounds.
