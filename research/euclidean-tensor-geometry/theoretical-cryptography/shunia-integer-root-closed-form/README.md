# Shunia's integer-root arithmetic term

We prove Shunia's Conjecture 6.1 for its whole printed range. The same formula occurs in [Shunia, arXiv:2404.00332v6, p. 9](https://arxiv.org/pdf/2404.00332v6) and [Prunescu–Shunia, arXiv:2510.26939v1, p. 14](https://arxiv.org/pdf/2510.26939v1). For a positive integer n > 2 and 2 ≤ m ≤ floor(log₂ n)+1 with n not an exact m-th power, the given quotient of modular remainders has the prescribed integer part. The proof uses binomial residue-class mixing and finite, uniform error bounds, not just convergence for fixed parameters.

A separate theorem settles the earlier, shorter square-root formula in [Shunia, arXiv:2407.03357v3, Lemma 9](https://arxiv.org/pdf/2407.03357v3): it works for every nonsquare n ≥ 3 and its sole printed-domain exception is n=2, where the expression returns 0 rather than 1.

[Proof](PROOF.md) · [Source versions](UPSTREAM.md) · [Reproduction results](RESULTS.txt)

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_direct.py`, and `python3 -B verify_coefficients.py`. These are fixed, exact arithmetic checks. The theorem is an arithmetic closed form, not a new bit-complexity algorithm for roots or for factoring.
