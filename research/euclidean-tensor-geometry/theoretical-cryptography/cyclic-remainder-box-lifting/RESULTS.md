# Finite exact checks

```text
$ python3 verify_periods.py
accepted CRT incidence cycles: 3; maximal minors: 1149
rejected 12-column cyclotomic cycle: entries bounded by one; determinant two
$ python3 verify_box_lifts.py
integer boxes with all lattice candidates checked: 80; points: 308
explicit masked holes: 3; full binary alphabet distinction: 8 lengths
```

The period checker compares exact power-basis columns to an independently generated incidence configuration and checks every maximal minor in three finite periods. It also checks that the rejected period has entries of magnitude at most one but has a minor of determinant two. The fibre checker compares exhaustive integer-box images against independent exact rational feasibility from bounded fibre vertices, and checks three holes with explicit ambient-lattice witnesses. The eight binary-alphabet checks are not mask tests.

Both scripts use the standard Python library and no external solver. These are finite checks of the displayed mechanisms, not replacements for the all-length proof. Run `sha256sum -c SHA256SUMS` to verify the six payload files.
