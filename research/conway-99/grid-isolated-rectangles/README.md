# Parallel-block rectangles in a Conway 99 graph are isolated

Suppose an SRG(99,14,1,2) exists. Each rectangle of parallel-line blocks makes an isolated four-cycle in the graph whose vertices are induced 3×3 rook grids and whose edges mean sharing a triangle. The four original lines belong to exactly two grids each; the four completing lines and the twelve transverse lines in the configuration belong to just one each. This does not rule out rectangles, rule out point-only intersections with other grids, or change the upper bound of 66 grids.

- [Line-block isolation](isolated-rectangle.md) builds the exact 24-site catalogue and excludes another grid through any of its eight named lines.
- [Transverse isolation](isolated-grid-cycle.md) excludes another grid through the remaining twelve lines.

The finite checks were independently replayed in full: both original-line and completing-line modes, and the transverse extension search. See the two proofs for mathematical prerequisites, commands and matched terminal receipts.

## Portable replay packets

Extract both into the same empty writable directory. Follow the replay commands in the two proofs, in the order above. Python 3.10+ with NumPy, GNU C++17 and assertions enabled are needed.

| Archive | SHA-256 |
|---|---|
| [Line-block check](conway99-rect8plus.tar.gz) | `f576f48d4c85a9fc806ab0923176bd7304eadb75a255987dbf55a24c91c74858` |
| [Transverse check](conway99-tr8.tar.gz) | `7acb60d2e06a49bffd58b6edd64444cd20220737e144d423776082b694b7272a` |
