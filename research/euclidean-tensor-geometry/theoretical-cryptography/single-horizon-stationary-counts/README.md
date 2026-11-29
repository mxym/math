# One stationary occupation-count horizon

Pemmasani asks how many visits in a single stationary count law
determine the principal minors of a discrete Markov chain. For
positive holding probabilities we prove the worst-case order is
linear in the number of states: 3d-3 always suffice, and some
d-state chains agree at every horizon through floor(d/2) while
having different principal minors. A finer upper bound uses the
largest group with equal Pii/pi_i. The upper bound also recovers
the count laws at every horizon.

For a generic strictly positive chain, exactly three visits suffice
and identify the labelled transition matrix up to time reversal.
The exact universal thresholds for two and three states are two
and three, respectively, even on their zero-holding boundary.

This is an exact-law result. It does not treat estimation from a
sample, or claim a sharp worst-case constant or a general
zero-diagonal upper bound. The matrix transfer representation and
the all-horizon fibre are prior work; see UPSTREAM.md.

    python3 check_support_layers.py
    python3 check_markov_horizons.py
    sha256sum -c SHA256SUMS
