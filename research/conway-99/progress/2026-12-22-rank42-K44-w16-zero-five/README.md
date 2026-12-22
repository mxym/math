# Zero or five degree-four sites cannot occur in an independent-positive sixteen-edge grid

Zhang, Yongxian

Assume a physical pure K4,4 relation among eight Hoffman cocliques,
with independent positives in the associated genuine123 field, and
assume e(W)=16 and the W degrees are at most four. After the prior
six-high exclusion the possible number k of degree-four sites is at
most five. This proof excludes k=0 and k=5; k=1 is impossible by the
degree quotas alone. Thus k is 2,3,or 4 on this branch. The other
sixteen-edge patterns are not asserted impossible.

## Uniform and five-high degrees

If k=0, all sixteen W sites have degree two. Mark cell (0,0). Its
two W neighbors are in the complementary 3-by-3 grid. Independent
row and column permutations give exactly three mask types: the two
neighbors share a row, share a column, or share neither. The old
signed core distinguishes row and column sides, so the first two
are not combined. These three physical masks are each excluded.

For k=1 there would be exactly one degree-zero site as well, by the
total degree 32. Relative to constant degree two, row and column
sums both require the unique zero to be in the same row and column
as the unique degree-four site. This contradiction needs no chart.

For k=5, let H be the five high sites and L the six degree-two
sites. Degree counting gives e(H)=4+e(L). In fact e(L)<=2:
if e(L)>=4, then H has at least eight edges; its internal binomial
degree moment is at least 18 but its pair witness budget is at
most 12. If e(L)=3 then H has seven edges. Convexity forces the
internal degree pattern (3,3,3,3,2), and its moment 13 attains the
entire permitted pair budget. The degree-two H vertex has only
four internal two-step walks to the other H vertices (two other
neighbors of each of its two degree-three neighbors); equality in
the pair budget would require six (one per adjacent H vertex and
two per nonadjacent H vertex). This is impossible. The common-
neighbor cap used here is the actual graph's even on the induced
H subgraph. In the chart use e(L)<=2 as the nonnegative slack row
EL, counting endpoints with RHS four.

Halve the degrees and choose the first three rows from entries
in {0,1,2} with sum four; the fourth is fixed by column sums.
Require exactly five entries two. Under independent row and column
permutations (no transposition), there are two degree grids. In
each mark a degree-four cell. To select the marks economically,
for each potential marked cell generate all four-neighbor subsets
of its complementary grid on active cells, and keep the one whose
mask orbit count is smallest. The two choices have nine and
fifteen masks under the corresponding marked degree-grid
stabilizers. The reconstruction regenerates these choices and all
24 cases without presuming actual graph automorphisms.

## True two-link cap and physical profile rows

If v is the marked cell and B is its actual W-neighbor mask, any
x different from v has |N(x) intersect B| <= 2-[x adjacent to v].
At v its W mask is exactly B; at any other W site the mask has the
given degree and contains v precisely when the site belongs to B.
Other W edges remain unknown. These constraints are local necessary
physical codegrees. Old-negative degree bounds, h123 signed core,
label pair masses, matching at each physical root, and the angle
constraints are as in a3cf813c and the remaining-degree-six rooted
proof. Distinct exterior-class pair moments are double counts with
both actual edge endpoints; in particular the right sides are 4,
20, and 100 on W-W,W-V,V-V, and 40 for repeated independent V
classes. The sum of twice the angular vertex cost and five times
the positive-shore endpoint degree is 58 for each true028 half.
Endpoint cap is ten and the positive and negative endpoint totals
agree when imposed. These terms are equivariant root by root, so
folding rows under the marked grid's label stabilizer is valid.

## Reproducible proofs

Run `python verify.py` with the standard library. It regenerates
the three uniform cases and all 24 five-high cases, insists on
exact signed coverage, builds all physical necessary columns,
and verifies the supplied rational rays by integer arithmetic.
Optional `python verify.py uniform` or `python verify.py five LO HI`
restricts checking to a cohort or slice. Numerical optimizers
are not part of replay.

[Download the replay archive](replay.tar.gz) (81,471 bytes, SHA-256 `2597ba511f4743a189f8bdee67ee61ab0c518513d88c72a01a3ab76892acff71`).

```sh
tar -xzf replay.tar.gz
cd rank42-K44-w16-zero-five
python3 verify.py
```

An independent exact replay covered the three uniform and all twenty-four five-high marked cases, including an explicit manifest check. No conclusion is made for the remaining two-, three-, or four-high cases.
