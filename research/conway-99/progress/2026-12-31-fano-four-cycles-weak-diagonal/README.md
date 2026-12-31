# An angle-one Fano pair has at most one common four-neighbour

Zhang, Yongxian

In the station-rank-38 Conway (99,14,1,2) setting, let the four-contact graph have the genuine unoriented Fano axes as vertices, with an edge for absolute scalar product four. No palette assumption is made. No four-cycle can have a diagonal of absolute product one. This does not prove that four-cycles with two product-two diagonals are impossible.

Indeed, if f,k form an absolute-product-one pair with two common neighbours u,v, the established triangle-free theorem forces the absolute product of u,v to be one or two. We take the complete signed paired-core construction of [the global K(2,3) verifier](../2026-12-31-fano-global-no-k23/), with its [global K(2,4) geometry](../2026-12-31-fano-global-no-k24/). Use two arms rather than three: traces(1,2) enumerates placements for u,v on both ordered cores, and graphs enumerates the true core-edge choices. We quotient only by actual shore-preserving, sign-compatible relabellings of the two Fano incidence planes, with a simultaneous exchange of the cores allowed by maps. The key also records the induced edge set. The four status lists are positive, negative, blind and bright, classified via the contact square of each arm; field is the same four lists used in graphs. For every permitted exterior pair-population table, raw generates all allowable sites and lines gives their nonnegative multiplicity equations (common-neighbour, degree, class marginals and pair-table marginals). Elimination uses support containment, or a signed integer linear combination whose coefficient on every individual candidate column is nonnegative and whose required value is strictly negative. No numerical solver is used in replay.

| Diagonal products | Placements | Labelled boards | Orbits | Conflicting equal supports | Containment | Integer prices | Columns checked | Price terms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1,1 | 120 | 1072 | 543 | 393 | 91 | 59 | 451529 | 848 |
| 1,2 | 266 | 2146 | 596 | 564 | 9 | 23 | 491671 | 650 |

Both minimum exact gaps are one. The two ranges exhaust the assumed case. The graph already has no K(2,3), so, for any selected Fano family, if a and b count absolute-product-one and -two pairs and d_i are the four-contact degrees in the selected family, then sum binom(d_i,2) <= a+2b. Each four-cycle consumes two distinct product-two diagonals, and neither diagonal can recur in another cycle; hence twice the number of four-cycles is at most b.

Replay with Python's standard library in this folder:
```
python3 -IB cases.py verify 11
python3 -IB cases.py verify 12
```
The two sibling base folders are required. The discovery modes (make/cache) are not called in these checks.
