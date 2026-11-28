# Finite projective orbits without orbit enumeration

For invertible linear dynamics over an explicitly encoded number field, finiteness of one projective orbit has a deterministic polynomial bit-time test. The algorithm computes the algebra that fixes every orbit line, then uses conjugation on its commutant to represent the faithful action in polynomial dimension. It does not list the orbit, which can require superpolynomial output.

Consequently, deciding whether a weighted automaton admits a deterministic equivalent is in P when the letter matrices of its minimal representation are invertible. For a separate exact zero-language application, uniformly expanding switched integral recurrences have universal finite memory exactly when the observation kernel has finite orbit. The resulting switched decision is bit-polynomial for fixed kernel dimension or codimension; for arbitrary kernel rank a two-good-prime certificate gives a coNP upper bound without forming an exterior representation. No general singular-transition or nonexpanding claim is made.

Reproduce the exact fixtures with `sha256sum -c SHA256SUMS`, `python3 -B verify_projective_quotients.py`, and `python3 -B verify_weighted_and_switched.py`. The scripts need only the Python standard library; the general proof uses the published matrix-group finiteness theorem, not the finite-fixture enumeration.
