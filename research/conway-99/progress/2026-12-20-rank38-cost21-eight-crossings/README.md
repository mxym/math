# Two cost-21 reflections at an edge: eight crossing edges are impossible

Zhang, Yongxian · 2026-12-20

Assume selected graph-field types 016, 020, 026, 125 vanish and that a physical edge pq carries two distinct reflected cost-21 pairs. The [same-edge angle theorem](../2026-12-20-rank38-cost21-edge-angles.md) shows their centered directions z and w are orthogonal, differ in three of six wing bits, and have vertex-disjoint far six-cycles. **The number of edges between these two six-cycles is either zero or four.** In particular the eight-crossing alternative is impossible, by the integer enumeration below. There is no assumption of symmetry or of the whole graph's modular rank in this local argument. Neither remaining value is asserted to be attained. On the rank-38 face with selected support contained in {018,024,121}, at least 78 edges must satisfy one of the two remaining alternatives; this does not exclude the face.

## Geometry and finite input

There are two 12-point wings X,Y at pq, besides p,q and their common neighbor r. Each wing has six disjoint mate edges, and X and Y are joined by one perfect matching. A centered direction has value zero on p,q,r, and opposite values ±1/2 on mate edges and on cross-wing matching edges. On its far six-cycle it has three +1 and three −1; the internal adjacency C is K₃,₃ minus its diagonal matching. Each wing vertex has a unique neighbor in each six-cycle, of sign opposite to its wing sign. Each far vertex sees two vertices in each wing. The cap r sees no far vertex: it is negative in both markings of each reflected pair and already sees both positive endpoints. The remaining 60 vertices carry value zero in both directions.

Use E for the 6×6 binary matrix of actual crossing edges, and M for the matrix counting wing vertices labelled by their two far neighbors. Each row and column of M has sum four; every 3×3 sign quadrant has sum six, three from each wing because the six-bit distance equals three. Within a given wing no label can repeat: duplicates would share its endpoint and both far sites. The far common-neighbor quota gives the entrywise bound
```
 M + E + C E + E C ≤ 2J.
```
Summation gives 5|E|+24≤72. At a far vertex outside the other centered direction use Az=−4z: twice the signed sum of its crossing neighbors equals the signed sum of its four wing labels (far-sign convention). Thus, in each column β, the positive-row sum of M is 2+Σα sign(α) Eαβ and the negative-row sum is 2−Σα sign(α) Eαβ; likewise in each row. The quadrant totals imply that all four sign quadrants of E have the same number e of edges. Therefore e=0,1,2. Only e=2 needs ruling out here.

In the following coordinates, the two triples of each cycle are ordered so the absent matching joins equal indices. Each of four 3×3 quadrants chooses two of nine entries. Quotienting initially by the two independent simultaneous index permutations S₃×S₃ yields the following exact counts:
```
1,679,616 labelled E → 46,936 initial orbits
  → 3,917 satisfy the far-pair common-neighbor caps
  → 18 admit quadrant transports with the required signed margins.
```
The transportation test in the last step is only necessary. For each of those 18 the generator exhausts both actual wings: in each quadrant choose three distinct labels for X and three for Y, check the prescribed aggregate margins and every cap, then enforce row/column sums two in each wing. A wing edge or a cross-wing matching edge couples signs (s,t) to (−s,−t). For each of the two opposite-quadrant pairs enumerate all four bijections of corresponding triples: X-mates, Y-mates, and both directions of the X-to-Y matching. Every legal wing graph appears. Reject old vertex pairs already exceeding their adjacency/common-neighbor quota. The two opposite-quadrant systems can be glued independently subject to the row/column sums; after gluing, the program rechecks all old pairs. Canonically sort under relabelling the two cycles (including reversing their signs and exchanging the cycles) and exchanging the two wings. Precisely **746 marked 39-vertex diagrams** remain.

## Checking extensions

The 39 old sites are p,q,r, the twelve far sites, and the 24 actual wing sites. With old adjacency B, each remaining pair quota, including diagonal degree quotas, is given by F=12I+2J−B−B². Two positive-semidefinite whole-graph matrices are H=27I−9A+J and 63I−H. The integer principal-matrix test excludes 630 diagrams; the checker uses exact fraction-free semidefinite elimination, independently of the initial characteristic-polynomial calculation.

Each remaining vertex has one neighbor per wing if it sees r, and two per wing otherwise, since its common neighbors with p (or q) number two. It may touch any subset of the twelve far sites, subject to common-neighbor quotas with the old vertices and both centered eigenvector equations. The word generator exhausts these choices exactly. Every footprint is unique: it already contains at least three old sites, while distinct vertices have at most two common neighbors. In 35 diagrams some old pair (or degree) has fewer distinct possible footprints than required.

For the remaining 81 diagrams refine each ordinary word by the one-point Schur test for both H and 44I+11A−2J. Both full matrices are positive semidefinite by the SRG spectrum. Their old and one-vertex extension blocks multiplied by 10,000 and shifted by the identity must therefore be positive definite, a necessary integer test even for singular old projections; no limiting approximation is used. This leaves 75 further missing-quota diagrams. For each of the last six diagrams a sparse integer vector y has nonnegative dot product with *every* remaining 0/1 footprint column but strictly negative dot product with the exact targets (the number 60 and every positive entry of the upper triangle of F). This rules out even nonnegative real multiplicities.

The certificate totals are 630+35+75+6=746. Extract [replay.tar.gz](replay.tar.gz), SHA-256 `882b28392d588d9dd111f1d761e3372fb19be29636948698cf6dd95395b3c5c4`. Run `sh reproduce.sh` in the accompanying source/data directory (Python 3.10+, C++17, and a SHA256 checker). It regenerates the 746 labelled diagrams from the four quadrants, verifies their SHA256 and checks every terminal without LP, floating point, network, or third-party packages. `python3 verify8.py` suffices to check the supplied 746-diagram file directly (a C++17 compiler is still used for footprint generation).
