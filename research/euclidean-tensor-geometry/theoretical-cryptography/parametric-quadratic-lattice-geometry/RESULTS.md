# Exact finite checks

Run with the Python 3 standard library:

```sh
python3 verify_quadratic_neighborhoods.py
python3 verify_quadratic_fixtures.py
```

The first script uses rational size-reduced triangular data with anisotropic weights. It independently enumerates all sites within an exact Babai candidate radius and enumerates all short vectors at tested thresholds, checking that a fixed small coefficient box contains every closest site and preserves short-vector rank. Expected output:

```text
nearest panels, all closest sites, short-span panels, short vectors: 162 171 550 52400
```

The second checks weighted half-degree and same-leading-coordinate cancellation fixtures, the exact rational Euclidean circumradius, all tested competing site inequalities, and the triangle barycentric upper certificate. Expected output:

```text
weighted half-degree and primitive-leading cancellation panels: 96 96
exact Euclidean radius panels, site separations, barycentric bounds: 85 14365 7735
```

These are finite exact checks; the general statements use the proofs in [PROOF.md](PROOF.md).
