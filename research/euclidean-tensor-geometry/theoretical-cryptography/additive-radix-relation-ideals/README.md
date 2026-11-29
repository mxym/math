# Compact relation ideals for additive radix series

For sparse additive radix equations the defining relations of all normalized formal solutions can be obtained without constructing the series or expanding a Frobenius power as a dense polynomial. A polynomial-time fold sends the input to ordinary polynomial coefficients in a single Frobenius operator. Its leading module positions give monic additive generators, and its nonpivot positions give an exact transcendence basis. The same calculation gives the field degree over that basis, including the pure-Frobenius finite case.

The proof also shows that adjoining first-order multiplicative solutions adds no mixed relations beyond the two marginal ideals. [PROOF.md](PROOF.md) gives the exact assumptions and binary encoding, and [UPSTREAM.md](UPSTREAM.md) distinguishes this compact presentation from classical dependence principles and arithmetic results on special values.

Replay uses only Python 3.8 or later:

```sh
python3 -B check_operator_folding.py
python3 -B check_compact_ideals.py
sha256sum -c SHA256SUMS
```

[RESULTS.txt](RESULTS.txt) gives exact finite results. The first checker compares the operator encoding with direct exponent orbit folding and polynomial gauges. The second obtains coefficients directly to test bounded normal monomials in mixed radix, pure radix, and joint additive and multiplicative examples. These finite checks do not replace the proof.
