# At most 90 rook grids in a Conway 99 graph

Let Γ count induced 3×3 rook graphs and s count triangles that lie in six of them. An SRG(99,14,1,2) satisfies **4Γ + s ≤ 363**, hence **Γ ≤ 90**. No automorphism is assumed. This is a necessary condition, not a claim about whether the graph exists or whether 90 is attained.

A private line of a grid is a triangle of that grid contained in no other grid. The proof excludes a grid with all six lines shared, then combines the resulting private line with independent local restrictions at its points. The search uses exact integer and combinatorial checks, not numerical optimization. A separate review checked the reductions, coverage, and source; it independently replayed the zero-agreement prefix and the exhaustive local graph enumeration. The included terminal receipts are for the complete author runs.

## Replay

Download [the complete archive](conway99-grid90-plus.tar.gz). Its SHA-256 is `2ff2ec0c770bb91bf473716ed83832c69358fce6b3771b5f7cae6aa1cfd3677c`. Extract into a writable empty directory, start with `private-lines.md` and `GRID90-REPLAY.md`, then run:

```sh
sha256sum conway99-grid90-plus.tar.gz
mkdir grid90-replay
tar -xzf conway99-grid90-plus.tar.gz -C grid90-replay
cd grid90-replay
sh replay-grid90.sh check
sh replay-grid90.sh all
```

The archive contains the proofs, exact search sources, and terminal output comparisons. The prior [12 grids per vertex bound and clean four-clique exclusion](https://github.com/mxym/math/blob/f3c75aaec08c6c1f43c3d064af69a3bad85809c6/research/conway-99/unpublished-neighbor-sieve/grid-bound-12.md) are prerequisites. The shared Python module is bundled. The five-line search and any stronger global bound are not part of this package.
