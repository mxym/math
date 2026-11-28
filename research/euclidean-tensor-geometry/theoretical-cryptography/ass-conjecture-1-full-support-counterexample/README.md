# A zero-probability counterexample to ASS Conjecture 1

For (p,q,r)=(7,11,5), none of the eleven shifts a makes the remainder of (X+a)^p modulo X^r−1 over F_q have full support. This refutes the universal positive-probability assertion in Conjecture 1 of Agrawal–Saxena–Srivastava, MFCS 2016. The proof has two nonzero-shift cases and one zero-shift case.

A short companion observation gives an exact support probability when r<p<2r, by counting distinct forbidden ratios in the subgroup of r-th powers. Neither assertion is an asymptotic statement for large primes, an algorithm for integer factorization, nor an assessment of a factoring algorithm's behavior.

Both finite verifiers use only Python's standard library and take no inputs. Run `sha256sum -c SHA256SUMS`, `python3 -B verify_quotient.py`, and `python3 -B verify_forbidden_ratios.py`. See PROOF.md, UPSTREAM.md, and RESULTS.txt.
