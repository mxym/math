# A complete cost filtration for modular tree observations

For a tree evaluated by explicit multilinear maps over any supplied composite or prime modulus, this note constructs the full cumulative reachability module under one additive cost. A single polynomial-size collection of real witness DAGs works at every binary budget and recovers the gcd of the scalar readouts. True minimum cost and minimum expanded tree size as a tie-break are supported. No factoring of the modulus, expansion of the tree, or fixed-rank assumption is required for explicitly given tensors.

The point is the difference between cumulative filtering by one total order and requiring an exact size or two separate ceilings. The latter two are NP-complete already for fixed alphabets with deterministic 0/1 one-hot transitions, even with fixed unit or small positive costs. This is not a generic integer-factorization or rational-tree integralization algorithm.

See [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md), and [RESULTS.md](RESULTS.md). The two independent Python 3 fixture checkers have no external dependencies:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_filtration.py
python3 -B verify_size_obstructions.py
```
