# At most 66 induced rook grids in a Conway 99 graph

An SRG(99,14,1,2) has at most **66** induced 3×3 rook graphs. There is no hypothesis about automorphisms. This is an upper bound, not an existence result.

The proof uses exclusions for four selected grid lines and for two local ten-grid shapes. Its final integer corner score is at most 2,124 per vertex and at least 3,141 per grid. Counting the same corners gives
`3141 Γ ≤ 99 × 2124 = 210276 < 210447 = 67 × 3141`.

## Proofs and replay

Fetch the [pinned base 90-grid archive](https://github.com/mxym/math/blob/4be45914022af7ec9a9ad31e3bc66e0665ae4d09/research/conway-99/grid-bound-90/conway99-grid90-plus.tar.gz) and all three additions below. Extract them into the same empty writable directory in order: base, 69, 67, 66.

| Addition | SHA-256 |
|---|---|
| [69: local and four-line exclusions](conway99-grid69-extra.tar.gz) | `5b463aebd10266612fde02ae9038c4960c6ee948b2f724cceb5d5d6a660d4c69` |
| [67: single-agreement exclusion](conway99-grid67-extra.tar.gz) | `2f84f2196e311c52e395ca3774e8d5d6ba955195ed8f6402897e61f5d098f965` |
| [66: two shapes and final score](conway99-grid66-extra.tar.gz) | `8905b7cda796154766cf76b98e4b647359bcd2d8905c559b1d2110d67b3e554b` |

Start at `grid-66.md`. The exact prerequisites and commands are in `GRID66-REPLAY.md`, with `GRID69-REPLAY.md` and `GRID67-REPLAY.md` for the preceding finite checks. The older numerical scores and five- or six-line global exclusions are not needed. All complete reference runs are included. Independent review covered the geometric reductions and code, separately enumerated the score and core chart prefixes, and fully replayed the root score checks, the two local shape exclusions, and the full-column, double-column and elbow runs. The remaining long runs are documented by the original terminal receipts.
