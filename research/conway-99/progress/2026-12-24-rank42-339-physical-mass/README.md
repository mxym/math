# Separating the actual three-positive 339 inventory on the rank-42 three-type face

Zhang, Yongxian

This is the selected rank-42 face with unit support contained in {026,228,230} and the corresponding raw absences 016,018,020,024,121,125,127,226,337 plus the universal 224 exclusion. Write N=G333, B=N014∈{0,2}, S=G123−99−7B, M=G222, D=G444, as in the [signed ledger](https://github.com/mxym/math/commit/6ad3a9280a5985dbae804b68117bade9b9cf786c). Every G in this note counts actual fields of the displayed positive charge, not averages of residues. Let A₋ denote the number of true 446 fields with an entry −2. Let E be the number of one-edge, three-positive 339s whose associated 123 is neither an original station field nor a Fano shift (the association is defined below).

The number of true 339s with three **independent** positive vertices is exactly
```
 N −450−23B+S−14M−D + A₋ − E,          0 ≤ E ≤ 2S.
```
Not every one of these fields has to split as the sum of a pair of 333s plus a constant. A₋ is even. Thus at N=412, the no-Fano minimal face (M,S)=(0,1) requires at least 38 negative-apex 446s, and (M,S)=(1,0) at least 52. At the minimal one-Fano N=524 with (M,S)=(3,0), at least 14 are needed. These restrictions do not exclude these endpoints.

## Two literal mass identities

The original exact 80 native harmonic rows give
```
 G339−G333=114+5G123+8M = 609+35B+5S+8M,
 G446 = 432+9B+4G123+D = 828+37B+4S+D .
```
To reproduce, use `python -I -B verify.py rank42-one-fano-rich.tar.gz`. The archive is in the [published pinned source, commit 2b6a274](https://github.com/mxym/math/tree/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich) and the checker authenticates SHA-256 before reading. It undoes the original four unit subtractions, sets the listed **raw** shells to zero, and divides each nonzero-residue shell coefficient by eight to express it in the full literal population. All 80 rows on the retained 45 columns have rational rank 38; both asserted vectors reduce to zero by standard-library integer elimination.

## Classifying all nonunit fields

For a true charge-three, norm-39 field g, ∑g=−33 and ∑g(g+1)=6. The possible nonunit entries are +2, −2 or −3. Recall a station field d_z has charge one, norm 23 and g·d_z=7g_z+6.

* If g_z=2, g−d_z is charge two, norm 22, hence −1_H for a true 22-set, and z∈H. Conversely every choice z∈H gives this unique g, for exactly 22M fields (there is only one +2).
* If g_z=−3, g+d_z would have charge four and norm 32, below its coordinate-sum lower bound 44.
* If g_z=−2, f=g+d_z has charge four, norm 46, and f_z=+1. At this charge and norm ∑f(f+1)=2, so this is the only +1 and all other nonzero entries equal −1. There cannot have been another −2 in g, since adding d_z could not increase its coordinate away from z. Conversely any such f with apex +1 gives g=f−d_z; its apex coordinate is −2. Hence exactly G446−A₋ of the 339s have a −2.

All other 339s are 1_K−1_W with |K|=3, |W|=36. Their number is G339−22M−G446+A₋. Finally, for each negative-apex 446 f with apex z, the field −f−d_z−1 is another charge-four norm-46 field with the same −2 apex. Its 42 negative unit positions complement those of f on the 84 nonneighbors of z outside z: these are all possible positions, since Af(z)=0 forces every neighbor of z to have value zero. This gives a fixed-point-free involution, so A₋ is even.

## The three positive vertices

For g=1_K−1_W, the charge equation Ag=−4g−6 shows each K point has 10+deg_K(x) neighbors in W. If K is a triangle, W is precisely its 36 exterior neighbors: every point of K has all its exterior neighbors there and there is no overlap between the three 12-point fibers. Conversely g=∑_{x∈K}d_x is such a field for every triangle, giving exactly 231. A two-edge K is impossible even without assuming a decomposition of g: the argument of the [three-common-vertices result](https://github.com/mxym/math/commit/fcdba2fcfc3d2665b60e9118a42160ceb0ea1475) applies directly to ∑d_x−g. It has charge zero, norm 42−14e(K), and would give two positive Fano points with a common zero neighbor.

If K has just one edge xy and isolated s, w=g−d_x−d_y is a genuine 123 with w(x)=w(y)=−1 and w(s)=1. Its only possible +2 is at the unique common neighbor z of x,y (and all its entries are ≥−1). Without a +2 it has six positives and 17 negatives. The [previous incidence count](https://github.com/mxym/math/commit/fcdba2fcfc3d2665b60e9118a42160ceb0ea1475) gives at most two internal negative edges per such field, hence at most 2S one-edge fields g of this kind. For any fixed w,xy the actual g is determined. This accounts for E.

The case w_z=+2 has an **exact** count. Then f=w−d_z is a Fano with f(z)=−1. Orient it positively on P and negatively on Q. In the 14-neighborhood of z the seven edges are disjoint mate pairs; four of the pairs have one endpoint in P and one outside the Fano, and the remaining three are entirely outside. Indeed the four P neighbors are independent, and Q contains no neighbor of z. Each of the six endpoints of the three exterior pairs sees exactly one point of P: it sees z∈Q, and a zero Fano point either sees neither shore or sees one in each (the 70 single-neighbor stations and 15 blind stations in the [single-Fano footprint](https://github.com/mxym/math/commit/d897513a9e1552fd0faa70df6fbd5d9febd16869)). This P point must be one of the three P nonneighbors of z, because every P neighbor of z already uses its unique common neighbor with z in its mate pair. Two endpoints x,y of a single exterior pair cannot touch the same P point (their unique common neighbor is z).

Consequently for each of the three exterior pairs xy the field g=f+d_z+d_x+d_y has charge three and norm 39: the three d form the field of their triangle and its product with f is −7. Its positive sites are x,y and the one untouched point s among the three P nonneighbors of z. To see this, w=f+d_z is +2 at z, +1 at those three P nonneighbors, and otherwise 0 or −1; x,y have w=−1. Adding d_x+d_y cancels two of the three +1s and cancels the +2 at z. It gives +1 at x and y; all remaining entries are forced to be 0 or −1 by the norm and sum. The third positive s is nonadjacent to x,y. Conversely every such one-edge g with a +2-type w is counted once: its positive triple recovers xy, the graph gives z, and subtraction recovers f. There are precisely seven z per signed Fano, so **21B** fields. They do not split into two actual 333s: g·f=7 but every actual 333 is orthogonal to the Fano on this specified face. No orthogonality assumption on general 339s was made.

Subtracting the 231 triangles, the 21B forced one-edge fields, and E from the full three-positive population gives the displayed formula.