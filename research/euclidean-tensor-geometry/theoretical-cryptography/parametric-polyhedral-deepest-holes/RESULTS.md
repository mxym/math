# Exact finite checks

Run with the Python 3 standard library.

```sh
python3 verify_covering_arrangements.py
python3 verify_greedy_and_boundary.py
```

The first script enumerates the actual rational subdivision vertices for the planar non-EQP family and nearby parameter choices, compares the maximum to the closed formula, checks every vertex against the finite-template grid denominator, and checks the non-cancelled rational pole. Expected output:

```text
exact covering panels, arrangement lines, vertices, polynomial grids: 36 1344 1936 36
```

The second checks exact successive minima by greedy witnesses versus independent rank thresholds in small variable-rank lattice families. It also checks that the determinant test is linear in the new candidate, and verifies both residue families in the two-parameter primitive-kernel fixture. Expected output:

```text
variable rank/norm panels, exact vector tests, linear determinant identities: 72 1948 2160
two-parameter fixed-residue gcd panels: 2080
```

These are finite checks; the proof of eventual behavior uses the stated selection theorem and the parametric grid argument.
