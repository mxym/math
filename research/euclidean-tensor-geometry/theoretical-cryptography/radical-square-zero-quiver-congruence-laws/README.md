# Finite congruence laws for radical-square-zero quivers

This note counts tuples of rectangular maps over a discrete valuation
ring modulo \(\pi^L\), under the equations that every composable
product of length two is zero. The quiver may branch and have
multiple arrows or loops. It also treats systems that split into
circular or ordinary complexes, including certain cases with only
some of the length-two products constrained.

* **Arbitrary radical-square-zero quivers.** The incoming image
  Smith profiles are counted exactly by independent module
  surjections. Pairing a profile's columns from both ends turns the
  count into a positive triangular transfer independent of \(L\).
* **Circular complexes.** A direct unit-pair cancellation chart
  gives a different two-depth recurrence, including the isomorphism
  type of the residual complex and simple formulas for periods
  one and two.
* **Asymptotics and jets.** Each transfer yields its exact
  generating function, all-depth leading constants (including
  parity), and a conditional profile limit. The same inputs give
  exact jet dimensions in every characteristic and the global log
  canonical threshold in characteristic zero. With at least two
  mutually annihilating loops, a single vertex has no logarithmic
  factor, in contrast to a single loop in dimension at least two.

The counts are for the raw equations modulo \(\pi^L\), not just their
solutions that lift to the DVR and not points of a silently reduced
orbit closure. We count tuples, not similarity classes. There is no
claim about general quiver relations.

See PROOF.md and UPSTREAM.md for full details and the precise
contribution boundary.

## Replay

Run with Python 3.10 or newer and no dependencies:

```sh
sha256sum -c SHA256SUMS
python3 verify_quiver_smith.py
python3 verify_paired_transfer.py
python3 verify_finite_counts.py
python3 verify_transfer_jets.py
```

Expected output is in RESULTS.txt.
