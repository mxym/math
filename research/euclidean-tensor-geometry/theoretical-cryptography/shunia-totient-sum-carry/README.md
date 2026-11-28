# The exact carry in Shunia's totient sum

[Shunia's Conjecture 2](https://arxiv.org/pdf/2407.03357v3), p. 6, proposes a floor-of-sum expression for Euler's totient with a shift determined modulo 12. It fails first at n=770. We prove the exact set of failures and retain the same sum in a corrected, noncircular identity: for n≥3, round the returned residue up to the next even integer (leaving an even value unchanged).

The change is about a carry in the given arithmetic identity. This sum still has n−1 terms, and no fixed-length arithmetic term, faster totient computation, or efficient factoring algorithm is claimed.

[Proof](PROOF.md) · [Source versions](UPSTREAM.md) · [Exact checks](RESULTS.txt)

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_modular_sum.py`, and `python3 -B verify_laurent_counts.py`.
