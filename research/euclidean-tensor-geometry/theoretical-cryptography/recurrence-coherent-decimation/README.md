# Coherent decimation: exactly when observations distinguish recurrences

For an invertible linear recurrence with readings on several arithmetic progressions having a common residue representative, this package gives two sharp thresholds:

- the least order of any nonzero sequence invisible to all the readings;
- the least per-sequence order at which two distinct sequences can have identical readings.

Over an algebraically closed field both are controlled by the prime-incidence hitting number (with one positive-characteristic exception for the pair threshold). Over the rationals each chosen odd prime has weight q-1, and the prime 2 costs differently for the two thresholds. The rational proof isolates one actual Galois orbit, giving a stronger pair result than an ordinary total-degree argument.

The result is for abstract exact observations. It does not address incompatible shifted progressions, finite transients, noisy numerical reconstruction, or arbitrary coefficient fields for the constructive result.

For aligned rational samples of an unknown recurrence of order at most d below the exact pair threshold, RECONSTRUCTION.md gives deterministic bit-polynomial reconstruction. It allows binary large periods and invisible individual roots. It needs neither the numerical threshold nor any integer factorization. Whether the strict order cap is below that threshold is also checkable without factoring the periods.

The three checkers use only Python 3's standard library. They cover explicit characteristic-root Jordan matrices, gcd-only incidence, rational-period observation ranks, and affine orbit counts:

    python3 check_split_char_and_incidence.py
    python3 check_rational_periods_and_orbits.py
    python3 check_rational_reconstruction.py
    sha256sum -c SHA256SUMS

PROOF.md contains the general threshold proof; UPSTREAM.md separates standard decimation and recurrence tools from the exact thresholds.
