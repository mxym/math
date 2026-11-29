# Curve-dimensional closures of rational tree observations

For any fixed rational multilinear tree grammar and polynomial observation, this gives an exact ordinary affine Zariski-closure algorithm on the promise that the result has geometric dimension at most one. It applies to arbitrary context-free matrix-product languages in every matrix size, with no restriction on letter ranks. The realization and classification concern the joint output, not just scalar marginals.

Every geometric curve component, even in a closure that also has higher-dimensional components, is captured by a single genuinely pumpable sequence. Its normalization is an affine line or a multiplicative line geometrically. The full arithmetic classification allows a quadratic conjugate puncture pair, and every allowed curve or finite union is realized by a regular matrix language with a common rational linear readout. The paper also computes the cofinal closure in dimension at most one.

Start with [PROOF.md](PROOF.md), then [UPSTREAM.md](UPSTREAM.md) for exact source boundaries. From this directory run:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_masked_pumps.py
python3 -B verify_curve_realizations.py
```

Both checkers use only the Python standard library and verify finite algebraic controls described in [RESULTS.md](RESULTS.md). They do not implement the finite-image or matrix-group closure algorithms, decide the dimension promise, or use numerical points as a closure criterion. No running-time bound or unrestricted higher-dimensional closure algorithm is asserted.
