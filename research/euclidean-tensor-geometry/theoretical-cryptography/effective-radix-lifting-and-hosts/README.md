# The first-overflow threshold for guarded radix-lift fibres

Fix an integer radix b. If coefficients are below b, a positive integer has at most one radix lift and any polynomial-time guard can be checked directly. Allowing the single extra symbol b is enough to encode every fixed polynomial-time verifier while preserving exactly how many witnesses it accepts. Thus one fixed rule has NP-complete existence and #P-complete counting; global uniqueness or polynomial ambiguity gives the corresponding UP and FewP boundaries. By contrast finite-state rules permit exact counting and rank reconstruction at any fixed coefficient bound by dynamic programming on carries.

This is a result about raw equal-evaluation coefficient words, not about recovering genuine prime digit lifts. The proof includes a separate positive appendix: explicit finite rational algebras can generate effective hosts that cover true prime digit polynomials, with a quantitative degree/signature capacity bound. It uses the classical multiplication-matrix eigenvalue theorem and does not claim new machinery for that standard step, an unrestricted factoring algorithm, or an unrestricted factoring lower bound.

[Proof](PROOF.md) · [Sources and scope](UPSTREAM.md) · [Fixed checks](RESULTS.txt)

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_finite_algebras.py`, and `python3 -B verify_guard_and_automaton.py`.
