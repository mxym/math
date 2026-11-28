# Rational tree observation tools

This is a reusable, standard-library-only demonstration of the abstract
contextual and variance-relative methods. It is a tool, not a research
claim or a solver for arbitrary inverse problems. Python 3.10+.

## Quick start

```sh
python3 -B tree_fibres.py exact example.json
python3 -B tree_fibres.py exact example.json --query-value '[2]' --index 1
python3 -B tree_fibres.py exact example.json --rank-run '[0,[1],[0]]'
python3 -B tree_fibres.py approx example.json --epsilon 1/8
python3 -B verify_tool.py
```

A path of `-` reads the model JSON from standard input. Exact mode returns
every distinct output, its positive-weight run count, unnormalized mass,
and normalized probability. `--query-value` retrieves the run with the
given zero-based rank inside one fibre. `--rank-run` reverses that mapping.
A run is a nested list starting with its zero-based local rule ordinal,
followed by the ordered child runs. Ranks follow the compiler's
deterministic rule/class enumeration order, not a lexicographic sort
of the JSON serialization.

Approximate mode outputs a finite law (not exact counts) and an exact
rational certificate `coupling_error_squared` for its conditional-mean
coupling. The default reference energy is the trace of the original
output covariance. With `--uncentered` it is the original mean squared
norm. The output law has the exact original mean; the certificate is an
upper bound on squared W2, not necessarily its optimal value. False
precision over ordinary binary floats is avoided: all returned rational
coordinates and probabilities are JSON strings such as `"7/9"`.
A model with no positive-weight complete run returns an empty result.

## Explicit model format

- `nodes`: a list ordered children-before-parent, with the root last.
  Each non-root node appears exactly once as a child. Shared DAGs and
  repeated occurrence references are rejected.
- `root_state`: string label.
- Each node has positive integer `dim`, list `children` (arity 0, 1 or 2,
  ordered), and list `rules`.
- A rule specifies its string `state`, ordered list `child_states`,
  optional nonnegative `weight` (default 1), and `table`. Rules of weight
  zero do not participate. Numeric inputs are JSON integers or exact
  rational strings, not JSON floating-point values.
- A leaf `table` is an output vector. A unary table is indexed
  `[output][input]`. A binary table is indexed `[output][left][right]`.
  The latter sends `(x,y)` to the vector with coordinates
  `sum(table[i][j][k]*x[j]*y[k])`.

This reference implementation uses exact dense rational arithmetic.
Exact mode may still have exponentially many distinguishable classes;
approximate mode is intended for small observable rank. The tool does
not implement the separate nonsplit number-field, projective, or
nonreduced Artin models.

Mathematical scope and proofs:
[contextual fibres](https://github.com/mxym/math/tree/02d0284e9a94f3575b524bf60836cb2517aeb5d7/research/euclidean-tensor-geometry/theoretical-cryptography/observable-context-fibres),
[variance-relative law](https://github.com/mxym/math/tree/fdb6415f1c139e0ee0ad67878c4694c7db436491/research/euclidean-tensor-geometry/theoretical-cryptography/variance-relative-tree-laws),
[scalar-range limitations](https://github.com/mxym/math/tree/44865533994c9fced832392da00f6cb79d95cc62/research/euclidean-tensor-geometry/theoretical-cryptography/scalar-observation-range-complexity).
