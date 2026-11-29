# Initial distributions from finite Markov occupation counts

For a fixed irreducible transition matrix, the first and second raw
moments have the same initial-distribution fibres as the exact
labelled count law, at every horizon. At a nonzero residue of the
period the fibre is a singleton. At zero residue the only ambiguity
is the redistribution of conditional stationary mass among explicitly
testable reversible cuts. At least three such cuts force all their
incoming blocks to be rank one. Two need not have rank one.

The proof uses an odd-polynomial test for bipartite reversibility and
actual path reversal after grouping entire cyclic segments. It does
not assume positive edges or apply to unknown transition matrices.
See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md).

Reproduce the finite checks with Python 3 and SymPy 1.14.0:
```sh
python check_exact_fibres.py
python check_odd_and_segment_reversal.py
sha256sum -c SHA256SUMS
```
