# Exact finite checks

Run with the Python 3 standard library:

```sh
python3 verify_specialized_quotients.py
python3 verify_taylor_indices.py
```

The first script uses exact rational arithmetic for a two-grade family of observation kernels with five denominators, several exponents, and both signs in the lower-column slope. It checks direct integrality against coordinate congruences and their period, verifies quotient-nearest lifts and their uniform rounding error, and independently checks the two manuscript fixtures. Expected output:

```text
period tests, coordinate congruences, quotient lifts, lower panels: 1080 5400 7020 7020
exact parity-radius and coupled-minimum fixtures: 198 1980
```

The second script computes actual rational ranks of the truncated coefficient equations, independently of the derived laws. It checks the full fixed-linear-shape histogram, the sum formula on multiscale polynomial starts, and the two same-gap-degree spectra. Expected output:

```text
shape profiles and independent coefficient ranks: 56 184
multiscale profiles, indices, and same-gap-degree separation: 32 153 2
```

The scripts are finite exact checks; the asymptotic theorem and index laws are proved in the text.
