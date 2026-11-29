# Sparse radix systems: carry boxes and exact observation fibres

This is a theorem about formal power series over finite fields and abstract coefficient observations. The written equations may have many solutions, the degree and radix may be binary-encoded, and observations may be restricted by a regular mask.

- The exact smallest coordinate boxes of reachable carry shifts can be computed without enumerating the shifts.
- Given a small carry set (or a small box certificate), the entire affine fibre, exact scalar query number, and earliest rank-increasing coefficient addresses are computable in deterministic polynomial bit time.
- Sparse forcing contributes only suffixes of its written monomials, so their degrees need not be small.
- Outside the certified regimes even one selected coefficient of a very small sparse system encodes a counting problem. This concerns binary-exponent descriptions and regular-masked equality, not global identity testing or general integer factorization.

The proof is self-contained in PROOF.md apart from standard finite-dimensional algorithms and a standard counting-complexity starting problem. UPSTREAM.md separates the established digit-section and weighted-automata tools from the new enabling parameter and fibre statements.

Exact finite consistency checks, standard Python 3 only:

    python3 check_carries_and_series.py
    python3 check_masked_rank_and_count.py
    sha256sum -c SHA256SUMS

RESULTS.txt records the outputs. Neither checker is required to accept the general proof.
