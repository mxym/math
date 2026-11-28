# Exact replay

```
sha256sum -c SHA256SUMS
python3 -B check_sign_encodings.py
python3 -B check_dependency_basis.py
python3 -B check_rational_entropy_spectrum.py
```

The first checker verifies both claimed reductions symbolically in integer logarithms, including ties, unit-only/empty input, large bases and huge binary exponents. It does not expand any product of powers at those exponents. The second independently checks gcd refinement, reconstructs the individual input bases, and checks exact entropy dependencies from product laws and fixed thresholds.

```
single-threshold identities / dyadic-star identities / listed marginal atoms: 337 337 20215
exact dependence panels / gcd refinements / coprime atoms / large bases: 280 7146 1693 4
```

The third checker verifies the cancelled rational seed, divisibility of the target denominator, and exact fair-tree refinement for small and large precision targets. It compresses the fair tree in cases where an explicit list of leaves would be unnecessary for verifying the expected depth.

```
rational targets / seed atoms cumulatively / compressed fair-tree steps / max denominator bits: 56 160012 317661 262172
fair-tree direct panels below two: 92
```
