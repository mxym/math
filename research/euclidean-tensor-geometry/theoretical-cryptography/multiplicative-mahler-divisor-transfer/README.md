# Multiplicative Mahler relations without factoring

For normalized rational labels in a fixed number of variables, this note computes the full Laurent relation lattice of first-order multiplicative Mahler products. The weights may differ and the radix and the weights are binary. If the radix has a nontrivial separable part, distinct weight blocks have no mixed relations and the resulting field is purely transcendental, with an explicit monomial basis. For a pure characteristic radix the lattice is instead a finite-index Kummer congruence, and its index is the exact field degree.

The proof uses reduced-divisor expansion, finite norm transfer on a Krylov space and a degree comparison across algebraic-matroid bases. The algorithm is deterministic bit-polynomial for fixed variable count and dense written labels, without polynomial factorization or coefficient-field extension. Rational constants and Laurent generators are returned compactly, not fully expanded.

Read [the proof](PROOF.md), [prior work](UPSTREAM.md), and [replay output](RESULTS.txt). The two standard-library Python replays are finite checks of the identities, not proofs of the theorem:

```sh
python3 check_divisor_transfer.py
python3 check_norms_and_kummer.py
```
