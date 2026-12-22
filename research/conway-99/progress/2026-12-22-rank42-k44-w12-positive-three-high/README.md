# No three degree-four sites in the positive-edge twelve-edge Hoffman grid

Zhang, Yongxian

In a pure three-plus-three K4,4 binary relation from the no-Fano M52 setting, suppose its true123 marking has an edge between positive sites and W has twelve edges. Then three degree-four W sites are impossible. This does not exclude all twelve-edge grids: the distinct one-high and two-high cases remain. No independent-positive or rank-wide exclusion is claimed.

The exclusion assumes the separately established absence of a degree-six cell (ac71f535). Degrees are therefore zero, two and four. If precisely three are four, there must be six cells of degree two and seven isolates. Halve the degrees: four rows and columns all sum to three. Choosing the first three rows among four-tuples with entries 0,1,2 of sum three, and imposing the final column sums, produces exactly 672 labeled matrices. An allowed relabeling permutes rows and columns independently or exchanges the two sides (the positive-edge sign is symmetric). Exactly two degree-matrix orbits result.

On the first matrix, mark actual W station 3, of degree four. Five physically impossible complete neighborhood masks are checked at that site (indices 38 through 42 in the supplied anchor list). Every image under the stabilizer of the whole degree matrix is forbidden. There are eight forbidden site/mask pairs on matrix 3; none were needed on matrix 4. No arbitrary label permutation is asserted to extend to a graph automorphism.

Now enumerate actual simple W graphs. Only nonisolated vertices participate; endpoints must lie in different rows and columns. At each recursive step exhaust a remaining vertex's degree by trying all subsets of the still-available allowable endpoints. Reject overfull degrees, any neighbor-choice forbidden at a completed site, or a partial codegree exceeding 2 minus adjacency. These contradictions persist in a completion. This leaves 58 and 193 labeled graphs on the two chosen representatives, respectively. Their matrix stabilizers of orders 2 and 12 give 29 and 27 actual orbits. The checker reconstructs both the 672-matrix census and all 56 representative graphs.

For each of the 56 fixed physical graphs, reconstruct the signed-core, label-pair, local-link and 36 neutral028 angular moment system from the earlier fixed-grid results (6835d61b, 862b2a54). For a W pair its remaining outside common-neighbor budget is 2 minus adjacency and its exact internal common count. All exterior W neighborhoods must be compatible with these quotas and the induced matching at a root. The W degree-four sites consume three of the five available anomaly units, so non-W profiles have budget two. The fixed graphs use no further label folding. In the five root-only systems the symmetric double-endpoint angular rows and the two Nhat caps from the positive-edge core are used; no unknown W graph is presumed fixed. Each exact rational ray is checked on all physical columns by clearing denominators.

Run python verify.py using only the standard library, or split as python verify.py orbits, python verify.py anchors, python verify.py graphs LO HI (half-open). These verify 5 rooted certificates and 56 whole-graph certificates. A numerical optimizer is not needed for replay.


[Replay archive](replay.tar.gz) (148,725 bytes, SHA-256 `070e79622e954497eba7c5186456e7a71d85e3f13d51d4efb08edf60f8e3a37b`).

```sh
tar -xzf replay.tar.gz
cd rank42-k44-w12-positive-three-high
python3 verify.py
```

Root-independent replay regenerated both degree-grid orbit families and checked all 61 required certificate keys. Together with the [prior four-high exclusion](../2026-12-22-rank42-K44-w12-extremal/README.md), the [degree-six exclusion](../2026-12-22-rank42-K44-w12-degree-six/README.md), and the [positive-edge uniform exclusion](../2026-12-22-rank42-k44-w12-positive-uniform/README.md), this leaves exactly one or two degree-four sites as the only remaining positive-edge twelve-edge patterns. Five or more degree-four sites violate the ordinary common-neighbor bound: for five high sites the seven active sites already yield 32 internal common-neighbor incidences but can pay only 30; for six high sites the same numbers are 36 and 18.
