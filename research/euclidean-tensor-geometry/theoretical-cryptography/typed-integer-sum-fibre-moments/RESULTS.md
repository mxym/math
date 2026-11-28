# Finite exact checks

Run with Python 3 and the standard library:

    python3 check_sequential_spans.py
    python3 check_inverse_budget_and_rates.py
    sha256sum -c SHA256SUMS

Exact stdout from the first:

    joint spans / sequential cosets and entropy / exact simultaneous atoms: 3768 10968 11304

This checker enumerates up to three same-type candidates per planted word, computes the sequential span kernels by rational row reduction, verifies good-event quotient determinacy and the conditional-entropy bounds as integer-ratio products, and compares simultaneous collision probabilities with independent binomial atom bounds.

Exact stdout from the second:

    whole-output lattice budget panels: 480
    negative-endpoint binary types / row statistics: 23 1544
    order-one Rényi tilt partitions / exact type products: 4 5180
    interior rate-jump rational certificates: 2

This independently counts lattice points in small rational \(\ell^1\) balls, evaluates inverse moments and the nonextendable endpoint on finite binary types, checks a rational escort optimum against a grid of type products, and verifies the exact rational strict inequalities for the interior rate jump. These checks illustrate finite subclaims only; the limiting assertions are proved in PROOF.md.
