# Linear character profiles over truncated local fields

The one-dimensional part of the complex representation spectrum of a split reductive group over a truncated local field is an exact arithmetic observable. It is controlled by torus units and the Smith invariants of the coroot lattice.

This packet gives a direct formula for the p-power torsion at every mixed-characteristic level using just the best approximation depth to a primitive root of each cyclotomic order. Conversely, the family of one-dimensional character counts of projective general linear groups recovers the entire filtered principal-unit module, even though the quotient transition maps are not part of the input. The inverse proof uses Pagano's prior classification and detects its defining jump-set corners by count deficits.

The applications include sharp first-disagreement levels for linear characters in the unramified/equal-characteristic comparison, and a pair of mixed fields at each prime with equal ramification index, residue degree, and roots-of-unity group but different linear counts in an explicit transient window. This is about linear multiplicities, not the full spectrum and not reconstruction of the local field itself.

See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md).

## Replay

Python 3.8+ standard library only; no network or optional package is needed.

```sh
sha256sum -c SHA256SUMS
python3 verify_unit_torsion.py
python3 verify_filtered_inverse.py
```

See [RESULTS.md](RESULTS.md) for exact expected output.
