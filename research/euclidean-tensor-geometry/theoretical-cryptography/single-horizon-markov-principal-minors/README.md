# A uniform finite Markov count horizon

From any initial distribution, one complete exact count law with
\(L\ge25d^5\) determines all principal minors of an irreducible
\(d\)-state stochastic matrix, even when the comparator is allowed to
be reducible. The holding probabilities may vanish and periods are
allowed. The law also fixes all horizons in the same residue class
of the period, including every horizon in the aperiodic case.

The main argument combines one-coordinate determinant pencils with
the Brownawell–Masser function-field height bound. Normalizing the
curve estimates by the splitting extension and controlling a ratio
in the much smaller two-root field avoids a factorial horizon.
Perron log-derivatives rule out reducible comparators.

See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md). The earlier
linear bound and lower bound for stationary positive-holding chains
remain separate. This bound is sufficient, not optimal. No
approximate-data or compressed-input runtime claim is made.

Reproduce the finite checks with Python 3 and SymPy (version 1.14.0
used for the symbolic check):
```sh
python check_periodic_counts.py
python check_coordinate_pencils.py
sha256sum -c SHA256SUMS
```
The finite checks exercise the formulas and examples, not the
function-field height theorem.
