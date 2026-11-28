# Euler flows for convolution of uniform progressions

The law of a sum of independent uniform finite arithmetic progressions need not distinguish its summands. We give its exact entire representation fibre, as a finite integral-flow problem. The same method decides whether a rational sparse law is in the model, and determines uniqueness and extremal numbers of factors, all in deterministic polynomial bit time. Arbitrary listed allowed lengths are permitted. With all lengths allowed, the factor-count set is an exact integer interval and explicit moves generate all ambiguity.

[PROOF.md](PROOF.md) contains the complete mathematical proof, including the extension of the structural statement to real supports. [UPSTREAM.md](UPSTREAM.md) distinguishes standard Euler products, positional systems and flow methods from the claims here. The model is an exact finite-law problem, not general positive convolution, generic sparse factorization, or integer factorization.

Replays (Python 3, standard library only):
```sh
python3 check_sparse_euler_recurrence.py
python3 check_transport_fibres.py
sha256sum -c SHA256SUMS
```
[RESULTS.txt](RESULTS.txt) records the finite replay results. The scripts do not replace the proof.
