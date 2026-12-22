# Global bound of 154 complete rook grids

This strengthens the [180-grid bound](2026-12-22-global-rook-grid-bound-180.md), using its already proved rank-independent six-grid-root inequality. No additional marking absences, computation or solver are needed.

Let $g_T$ count induced $3\times3$ rook grids through a triangle $T$, and $p_T$ count its prism partners. There are 231 triangles; $g_T\in\{0,1,2,3,4,6\}$, $p_T\ge2g_T$. The preceding proof shows that for each six-grid triangle, its twelve distinct parallel neighbors $U$ satisfy $\sum p_U\le84$, hence
$$
\sum_{U\text{ parallel to }T}(4-g_U)\ge48-42=6.
$$
Each grid supplies two triples of parallel triangles (rows and columns). Each triangle $U$ occurs in exactly (g_U) such triples. A pair of parallel triangles occurs in at most one triple: their three corresponding matching edges determine the three possible third-row vertices by the unique common-neighbor condition. Thus summing a high triangle's neighbor deficits is the same as summing over its triples.

Call triangles with $g=6$ high, let $h$ be their number, and write $d_U=4-g_U\ge0$ for low triangles and $d=\sum_{U\text{ low}}d_U$. A high triangle has signed deficit $-2$. For one parallel triple with $k$ high triangles, the contribution to the sum over high triangles of their neighbor deficits is:

| $k$ | Contribution |
|---|---|
| 0 | 0 |
| 1 | $d_a+d_b$ for the two low triangles |
| 2 | $2d_a-4\le d_a$, because $d_a\le4$ |
| 3 | $-12\le0$ |

Every triple contributes at most the sum of its low deficits. Consequently
$$
6h\le\sum_{U\text{ low}}g_Ud_U\le3d,
$$
where the final inequality holds because $g_U=4$ implies $d_U=0$, and otherwise $g_U\le3$. Hence $2h\le d$. Each grid contains exactly six triangles, so its global count $G$ satisfies
$$
6G=6h+4(231-h)-d=924+2h-d\le924,
\qquad \boxed{G\le154}.
$$

Combining this with the established global prism cap $P\le1151$ and the earlier completed-square trichotomy gives the rank-independent bound $D\le\lfloor(P+12G)/2\rfloor\le1499$ for doubly completed squares. On the low-angle alternative of the remaining rank38 seven-type palette, at least 5922 distinct unoriented true020 lines occur, and each nonminimal line uses at least 16 squares versus 15 for minimal lines. At most $D$ of the 2079 squares can support 45 lines and the rest at most 44. Therefore at least
$$
16(5922)-44(2079)-1499=\boxed{1777}
$$
minimal true020 lines are forced.

The first two bounds are rank-independent; the last is conditional on the low-angle remaining rank38 palette. This does not exclude six-grid roots or the entire low-angle branch.

Exact arithmetic check: `assert 924//6 == 154; assert (1151+12*154)//2 == 1499; assert 16*5922-44*2079-1499 == 1777`.
