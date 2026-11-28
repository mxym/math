# Arithmetic height under a positive-cost observation budget

For a finite family of multivariate exponential-polynomial observations over a number field, the running maximum of absolute Weil height has two sharp effective scales: a positive algebraic exponential rate and a rational polynomial exponent. A single genuine phase ray attains both with bounded gaps. This computes the extremal arithmetic height of the values, not how many different values appear.

- [PROOF.md](PROOF.md): phase, local winner, tied face, and synchronized lower-window theorem.
- [UPSTREAM.md](UPSTREAM.md): primary source locations and precise comparison.
- [RESULTS.txt](RESULTS.txt): deterministic exact fixture output (not used as proof).

From this directory run `sha256sum -c SHA256SUMS`, `python3 -B verify_budget.py`, and `python3 -B verify_windows.py`. The checkers use only the standard library and no downloaded inputs. No bit-polynomial algorithm, exact every-index profile, unrestricted noncommutative family, or distinct-value asymptotic is asserted.
