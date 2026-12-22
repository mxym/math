# No B=99,381 on the terminal-six rank-38 face

Zhang, Yongxian

The graph-wide population of genuine 337 markings is now bounded by **99,382 ≤ B ≤ 100,202** on this specific face (width 820). This removes one exact endpoint, not the rank or the possibility of a Conway 99 graph. No assumptions are made that there are no negative triangles or that there is no global 014.

**Coverage.** The preceding [99,381 endpoint package](../2026-12-22-terminal-six-low-tree-99381/README.md) (see the original low-tree source passed to the replay) closes Q=2 through 99,384. On the positive-native-123 branch the previous lower bound is 99,385; Q=0 and Q≥3 with no native 123 extra are also already above this band. Thus only Q=1, no native extra 123, H=0 (native 222), E=0 remain at B=99,381. The unique Q0's shared-zero flag may be 0 or 1. It is not the global G014. The old rank-38 package and its inventory/branch variable definitions are used unaltered.

**Cut.** The previous [sparse per-original-ray G335 mod-5 identity](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c) says that when G335<26 this raw shell count is a multiple of 5. The existing whole-graph congruence says G335 ≡ 5B ≡ 3 (mod 7). Two original-chart nonnegative rational duals, with B=99,381, bound the actual G335 by
- G=0: 50184738638889373308370649 / 1422952268578479979287968;
- G=1: 50376895812134813378503149 / 1422952268578479979287968.

Both are below 36. Precisely 10 and 31 remain. The 31 case is **not** thrown out by the small-support theorem.

**Integer trees.** For each flag and each stock, the exact intervals at (G,S)=(0,10),(0,31),(1,10),(1,31) contain respectively 195, 3, 200 and 3 nodes. At a node with active physical integer equalities F_j=n_j, each bound is an explicitly represented identity

    ±F − z·1 = Σ positive_r (a_r I_r) + Σ arbitrary_j b_j(F_j − n_j·1)

in the original equality quotient. Thus F is between the lower rational z and the negative upper rational z' (round out by ceiling/floor for enumeration). Every integer child between these endpoints is present; an empty integer interval closes a leaf. The replay tests every coefficient and all multipliers, both node signs and child coverage. Only previously proved integer forms are permitted; there is no signed deficit, candidate-only stock, extra fifth-edge assumption, numerical infeasibility or assumed absence of global 014. Optional python-flint can speed up original-chart rational projections but is not a proof premise. The four packages exclude the whole B, not only selected illustrative ledgers.

Extract `terminal-99382.tar.gz` (SHA-256 `fd558fe90233e672b0bce61735a9c2737fe5aa7b3218b3a58ef098a03bdb58e1`) and use the same eight positional inputs as earlier endpoint checks, with the published original source/input SHAs checked on load:

    python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT

LOW99381 SHA-256 f1f45be4aeb0be75487246de0217ca0bb68d601866fea3d0ec2124f4bca08b05. OLD and all six others are pinned internally by LOW99381. Tables are the public original sources; no repository checkout, external LP solver, guessed dimensions or saved floating-point basis is needed.

The frozen portable verifier and a separate exact coefficient/child-coverage checker both replayed the four trees independently from the pinned original data. The totals were 195, 3, 200, 3 nodes (401 total), with respectively 97, 1, 97, 1 empty leaves. The two scoped caps were also independently regenerated from positive original-chart rows.
