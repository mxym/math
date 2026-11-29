# Universal character tests selected by a context-free grammar

The output in this fixed arithmetic model is a single exact character
equality (or a finite list of them). When a context-free grammar selects
the words, both universality and eventual universality are EqSLP-complete:
they are polynomial-time equivalent to testing whether a constant integer
arithmetic circuit outputs zero. This contrasts with the deterministic
polynomial-time algorithm for explicit finite automata.

The main construction replaces doubly numerous complete derivations
by a polynomial interval of parse heights. A single tensor circuit
adds squared mismatches over all trees in that interval, with finite
torsion handled by exact module operations. The lower bound already
fixes the whole six-dimensional positive monomial system and varies only
a compressed singleton (or singleton followed by unary-star) selector.

If derivation Strahler rank is bounded, the same character tests are
in deterministic polynomial time at fixed rank, and full/cofinal
binomial closures can be computed using synchronized linear hulls.
The full-closure calculation is not asserted polynomial.

These statements concern the abstract arithmetic model, not whether
a specified equality is ever hit, general grammar equivalence, or
unconditional deterministic polynomial-time zero testing.

```sh
sha256sum -c SHA256SUMS
python3 check_height_windows.py
python3 check_compressed_transvections.py
python3 check_synchronized_hulls.py
```

The scripts independently compare parse-height matrix sets and exact
tensor sums on finite fixtures, and verify both compressed order and
positive exponent differences, bounded-rank leaf counts and same-path spans. They are consistency controls, not
general EqSLP algorithms.
