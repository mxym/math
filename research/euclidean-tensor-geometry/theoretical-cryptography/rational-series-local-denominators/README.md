# Effective local denominators of rational series

Starting from a finite rational matrix readout, compute exactly the primes of unbounded coefficient denominators as the support of one (unfactored) integer. Compute the least common denominator on the remaining primes. The negative certificates are fixed actual word triples, with a lower bound holding in every bounded window of their periodic readout.

The result is about visible rational coefficients; it is not an integer-factorization algorithm or a claim about unseen matrix states. Classical integer-valuedness, minimal integral representations and matrix-monoid integrality are credited in [UPSTREAM.md](UPSTREAM.md).

Replay (Python 3 standard library only):

    sha256sum -c SHA256SUMS
    python3 -B verify_localized_trace.py
    python3 -B verify_periodic_windows.py
