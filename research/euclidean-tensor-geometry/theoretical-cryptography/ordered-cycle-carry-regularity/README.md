# Graph-directed arithmetic equality and finite memory

Consider finite words updated along a finite directed graph by a nonzero algebraic scalar, or a commuting invertible matrix, plus a digit. When is testing for an exact final zero a finite automaton problem regardless of the finite digit alphabet? The answer is exactly an ordered pair of locally incompatible cycles. Archimedean and finite places have different strictness, and a nonregular case has a further polynomial-versus-exponential finite-horizon memory distinction.

- [PROOF.md](PROOF.md): full theorem, local controllability, bit-polynomial rational-label structural test, commuting nilpotents and the finite-horizon trichotomy.
- [UPSTREAM.md](UPSTREAM.md): primary references and nearby finite/infinite numeration scopes.
- [RESULTS.txt](RESULTS.txt): deterministic exact replay.

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_cycle_test.py`, and `python3 -B verify_productive_carries.py`. Standard library only. The collision and canonical-choice consequence compares words on the **same edge schedule**, testing the entire state. It is not an infinite normalization, arbitrary-matrix, or partial-readout analysis. The bit bound concerns the rational scalar structural test, not compiling a DFA.
