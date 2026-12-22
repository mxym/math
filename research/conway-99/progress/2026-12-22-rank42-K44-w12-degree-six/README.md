# No degree-six site in the twelve-edge pure grid

Zhang, Yongxian

In the existing pure three-plus-three K4,4 reduction for actual
Hoffman cocliques, suppose W has twelve edges. W has maximum degree
at most four, for either sign case (zero or one positive edge in
the true123 marking). The other twelve-edge layouts and M52 are
not excluded here.

## The six-neighbor grid coverage

Every W-degree is even and each row and column has degree sum six.
A degree-six cell v uses up its row and column, so the six other
cells in those two lines are internally isolated. A second high
cell could lie only in the complementary 3-by-3 grid; its own row
and column would then leave at most six active sites in total,
not enough for its degree six. Among the nine complementary cells,
write k for their number of degree four, equal to their number of
degree zero by the sum eighteen. If k=1, the unique excess degree
and its unique deficit would have to be both in the same row and
in the same column of the complementary grid. If k>=2, at most
one active cell is outside the six neighbors of v. A degree-four
neighbor of v can have at most one edge within its six-site link
and at most one outside (in addition to v), hence degree at most
three. A degree-four nonneighbor has at most two neighbors among
the six and has no other active partner. Both are impossible.
Thus all nine complementary cells have degree two.

In particular the graph consists of three cycles through v of
combined length twelve, or three triangles through v and a separate
triangle on the other three sites. This description concerns the
actual W edges, not just occupied-grid incidence. For exact labeling,
fix the high root at (0,0). Independently select its six neighbors
within the 3-by-3 grid, then exhaust the remaining degree sequence
with edges only between unequal rows and unequal columns. The
lexicographic recursion always consumes one chosen vertex's remaining
stubs, and discards only already excessive common-neighbor counts or
link degrees. Quotienting by permutations of the free row and column
labels and their optional exchange gives 27 grid representatives.
The independent-positive signed orientation can distinguish the
parts, so restore the 18 additional transposed degree-six grid
orbits there. There are 45 independent-positive and 27
positive-edge cases, exactly 72 signed layouts. The standard-library
W-graph generator independently regenerates the base 27 layouts.

## Profile and exact-verification conventions

For each fixed actual W graph use the same physical mark profiles
as the eight-edge grid proof 6835d61b35b3049ac2cd7578d3d37317af59248,
with the following twelve-edge changes. Total W incidences at the
within-part two-label zero sites, old negative sites, and W sites
are respectively 168,32,24. The W-pair witness budget is 228.
Subtract (5/2)d_W-4 at the within-part two-label sites and d_W/2
on the other two categories from their binomial witness moments.
The difference is exactly twenty, or five nonnegative units of
size four. The W degree sequence spends three of those units, so
a single exterior site cannot spend more than the remaining two.
This only strengthens a necessary physical profile restriction.
The previously published ordinary and edge-negative W-degree caps
and positive-neighbor census use the same definitions, separately
in the two signs.

W-W pair rows count just the outside common neighbors, with the
known W common neighbors and the fixed adjacency already subtracted
from two. W-V and different V-V label pair rows are *doubled* with
both actual adjacency endpoint terms, RHS 20 and 100 respectively;
a repeated independent V class has RHS 40. The reconstruction
asserts those aggregate values against the known populations.
For each of the 36 true signed-unit neutral028 halves apply its
height/same-shore degree constraints and its exact angular cost
29-5e with cap e<=5. Positive-shore edges are counted once at VA
for a VA-VB edge and at the ordered first W endpoint for a W-W
edge. This computation does not quotient or fold individual vertex
columns by the graph's label symmetries: only full underlying
fixed graph layouts are represented up to label changes. Every
physical local link profile is retained, after necessary W-mask
common-neighbor and link-matching tests.

Run `python w12-high-W-graphs.py` then `python verify.py`. Both need
only the Python standard library. The latter asserts the exact
72 expected signed layout keys, reconstructs every necessary
profile individually, and tests each rational ray on all profiles
by integer arithmetic. Some rays were found on a larger underlying
necessary cone without the local two-unit surplus bound; their
checking on this physical subset is entirely independent. The raw
profile codes are small signed integers used only as an in-memory
storage format. An optional low/high index slice to verify.py
splits replay without changing the coverage assertion.

## Independent replay

[Download replay.tar.gz](replay.tar.gz) (169,117 bytes, SHA-256 `12b681c65d2556e4e12314c708437a80a32cd589a5bfd25c5fd70bb04ca37eb5`).

```sh
tar -xzf replay.tar.gz
cd rank42-K44-w12-degree-six
python3 w12-high-W-graphs.py
python3 verify.py
```

An independent check regenerated the base grid list byte-for-byte. Three disjoint replay slices `0 12`, `12 24` and `24 45` covered the exact 72 signed keys without omissions.
