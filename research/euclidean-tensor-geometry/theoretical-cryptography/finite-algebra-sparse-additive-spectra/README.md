# Sparse additive spectra on rational finite-algebra networks

A bounded-width tree of finite algebra constraints can describe exponentially many configurations. If a sum of local observables takes only D distinct values on those configurations, this theorem computes the values as the roots of a squarefree rational polynomial and their exact multiplicities as a second polynomial. It does not need small intermediate support or a full algebraic-root enumeration. The central steps are rational trace pushforward of truncated moment jets, a uniform bit-size bound for those jets, and classical sparse reconstruction.

The complex case assumes a support bound. For real spectra the computation also detects when the supplied bound is too small. There is a conditional host-cover application to prime digit polynomials, illustrated by finite abstract arithmetic; it is not an algorithm for general integer factorization.

[Proof](PROOF.md) · [Prior work](UPSTREAM.md) · [Fixed checks](RESULTS.txt)

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_trace_jets.py` and `python3 -B verify_additive_spectrum.py`.
