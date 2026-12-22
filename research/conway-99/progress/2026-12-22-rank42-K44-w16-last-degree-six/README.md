# The remaining six-degree site at sixteen edges is impossible

Zhang, Yongxian

Use the pure three-plus-three K4,4 Hoffman relation reduction and
assume the positive stations of its true123 field are independent.
At e(W)=16, a3cf813c (full commit
`a3cf813c1561fdb16bcaeb728e83518c58d44e37`) proves that any W
degree greater than four must be a unique degree-six cell, and
there must then be exactly two degree-four cells. We exclude that
last degree pattern. This does not exclude sixteen edges with
maximum degree four, other sizes, or M52.

## Forty true marked links exhaust the outstanding degree matrix

Halve the internal W degrees, and put the six-degree root at (0,0).
Its unique degree-two row and column mates can be put at (0,1) and
(1,0). In the complementary nine cells no cell is isolated: with
two four-degree sites and one six-degree site there are twelve
active cells in total, and nine are already needed beyond these
three marked locations. The complementary baseline degrees are
therefore all two. The two increments of two must occur in the
lower two rows and the lower two columns (the row and column of
the mates already sum correctly). They form a matching in the
bottom-right 2-by-2 grid. Thus, up to label permutation, the
halved degree matrix is

    3 1 0 0
    1 1 1 1
    0 1 1 2
    0 1 2 1

Let L be the six actual W neighbors of the six-degree root v.
They lie in its complementary 3-by-3 grid. Every row and column
of that grid contains at least one L point, by the within-part
neighbor quota at v: for a pair of rows q avoiding its own row,
the number of VA(q) neighbors is 2-d_W(v)/2 plus the count of L
in the remaining row. This is nonnegative. The column argument
is identical. Of the 84 possible six-subsets there are exactly
78 with this property. Taking orbits under the two independent-
part label permutations that preserve the degree matrix gives
40 masks. Transposition is not a permitted quotient here.

## The extra physical local condition

In each case the root's adjacency to all W sites is fixed by L.
For any actual station x other than v the unknown W mask H of
x satisfies

    |H intersect L| <= 2 - [v belongs to H].

This is just the physical lambda/mu cap on the common neighbors
of x and v; the counted set is its already identified W part.
At a W-site center x different from v the model also requires its
mask to contain v exactly when x belongs to L. At the center v
the W mask is exactly L. No other W edges are assumed. The real
root type, every old coclique degree quota, the two-positive
histograms, and the signed-core old negative degree caps are as
in a3cf813c/b60d88d4. The W-degree budget spends five of eight
surplus units on the W sites; hence an individual exterior site
has at most three units.

W-W, W-V and V-V distinct-class moments are all doubled in this
partially prescribed graph, including both edge endpoints and all
witness roots. The corresponding RHS are 4, 20 and 100; a repeated
independent V class remains 40. Balance all physical adjacency
incidences, require the physical link matching, and impose the
same true neutral028 height and angular cost facts as
in a3cf813c: for all 36 genuine signed-unit028 half-fields, the
cost is twice the angular term plus five times the positive-shore
**endpoint** degree, with sum 58 and endpoint cap ten. Opposite
shore degree totals agree. Fold rows under the label stabilizer
of both the degree matrix and the specified L; signed adjacency
orbits use coherent signs. No one-endpoint choice is used in the
folding calculation, and no automorphism of the true graph is
assumed.

## Standard-library replay

Run `python verify.py`. It independently reconstructs the degree
matrix's 78 masks and their 40 oriented orbits, insists on the
complete and exact 40 signed certificate keys, and regenerates
all necessary profile columns. For each case the nonnegative
linear combination on every column has strictly negative value
on the prescribed right side. Arithmetic is integer after
clearing denominators. Optionally use `python verify.py LO HI`
to replay a slice of a complete archive.

[Download replay.tar.gz](replay.tar.gz) (116,861 bytes; SHA-256 `dd15c3d5a014bb705e5c99f83f723556c45875da5d33cd47d27e3633e293488a`). Run:

```sh
tar -xzf replay.tar.gz
cd rank42-K44-w16-last-degree-six
python3 verify.py
```

An independent replay verified all 40 masks in four disjoint ranges. With the earlier degree-matrix exclusions, the independent-positive sixteen-edge case now has maximum degree at most four and at most five degree-four sites; lower-degree layouts are not excluded by this package.
