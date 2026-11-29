# Frobenius cycle coefficients and a matroid support trichotomy

A cycle-space identity computes every compatible coefficient of a forest-tight product of two-row binomial edge generators. We then classify when the associated truncated polynomial fills the lattice points of the scaled base polytope of a represented matroid. Depth one over the binary field always has full support. Depth one over an odd prime has full support precisely for direct sums of series-parallel components. At higher depth the exact obstruction is the three-point rank-one minor.

Series and parallel reductions give a deterministic polynomial-bit test for an individual tight coefficient's nonvanishing at every depth. The matroid obstruction does not assert that a lifted deficit vector satisfies the separate vertex degree caps of a given graph. There is no assertion about general threshold optimization, quotient F-purity or higher-row factors.

For each fixed prime and depth except the first binary level, testing an individual matrix coefficient is modular-counting complete even with an explicit base certificate. At odd prime depth one the exponent can be all ones. At binary depth two it uses only ones and twos and the proof isolates the carry into the second digit. This is not a hardness claim for graph cycle matrices.

## Replay

- `python3 verify_cycle_transfer.py`: raw graph product expansions compared with the cycle-matrix formula.
- `python3 verify_matroid_support.py`: finite full-matrix and reduced-coefficient checks, obstruction lifts and first-binary basis coefficients.
- `python3 verify_modular_hardness.py`: direct determinant, modular permanent, and certified squarefree-coefficient tests.
- `python3 verify_binary_depth.py`: direct expansions, two-bit grid checks, and true matching parity.
- Match the outputs to `RESULTS.txt` and run `sha256sum -c SHA256SUMS`.
