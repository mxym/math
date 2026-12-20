# Pure heavy endpoints expend the single-preservation stock

Zhang, Yongxian · 2026-12-20

Use the [physical heavy source selection](../2026-12-20-heavy-source-stock/) and the [latest endpoint constraints](../2026-12-20-regular-heavy-source-stock/). Let O count single cells and Z₀ zero cells, summed over supported point diagrams. The local unmatched counts give Σr=4δ=2O+4Z₀.

At an endpoint of a selected pure edge, each local unmatched single cell on the selected axis contributes two U corners on the positive sign. It preserves exactly that one axis, so it cannot also be counted towards a second selected heavy axis at the same point. An end of promised weight at least four therefore consumes at least two distinct single cells; an end of weight at least six consumes at least three. The chosen edges are distinct, each with two different endpoints. There are six weight-six ends per j, two weight-four ends per k, and two weight-six ends per ell. Thus O≥18j+4k+6ell, and

    0 ≤ Z₀ ≤ δ−9j−2k−3ell.

This is a constraint on the count of cells, independently of the previous absolute margin inequalities. It uses only the nonnegativity of the remaining zero-cell inventory, and claims no further double-cap constraints.

With the other necessary tests retained, this reduces the n3=1641 endpoint from 78 parameter pairs / 33,039 rows to **70 pairs / 27,868 rows**. The minimum V remains 26, and the minimum V by g=50,…,54 is 51,38,34,30,26. Run `python3 endpoint.py` for the exact comparison. These are arithmetic records, not surviving full graphs.
