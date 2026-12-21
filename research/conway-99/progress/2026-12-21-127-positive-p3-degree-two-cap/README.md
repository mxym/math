# A 127 with a positive three-path has at least three nontrivial negative components

Zhang, Yongxian

In an SRG(99,14,1,2), let \(f\) be a genuine 127 with a positive induced three-path. Then its negative graph has **at most four degree-two vertices**. In particular its negative linear forest has maximum component order **at most six** and at least **three nontrivial components**. This does not assert realizability of order six. No rank or missing shell is assumed.

Use the [preceding linear-forest theorem](../2026-12-21-127-positive-p3-negative-linear-forest.md) and its notation \(u,p,z,q,h,A_0,B_{z,0},L\). The negative forest has seven edges, the three old isolated negatives are h and the two z-caps, and on the other sixteen negatives \(d_{N^-(f)}=d_L-1\). There are at most five degree-two negatives by the eight-vertex path exclusion and the path-forest identity \(e-n_2=\#\{\text{nontrivial components}\}\).

Suppose there are exactly five degree-two negatives. The sixteen \(d_L\) values are five 3's, four 2's and seven 1's. Each A zero wing has five positive \(d_L\)'s summing to ten. If a wing has no 3 then it must use five 2's, impossible. If it has one 3 it must use three 2's, leaving at most one 2 for the other wing. That other wing must then have two 3's and one 2. This would leave the six B_z zero seats with two 3's and no 2's, impossible: its unique physical negative edge would join the two 3's, which already share the common corner z and must share an L by pigeonhole. Thus both A wings have spectrum \((3,3,2,1,1)\) and the B_z zero wing has \((3,2,2,1,1,1)\).

Each wing's dark incidences are a simple five-edge graph on its zero seats, with one pair per L label. A repeated pair would share the wing's old corner and two dark vertices, violating codegree. For A with spectrum \((3,3,2,1,1)\) this graph is uniquely a triangle with one leaf at each of two different triangle vertices: it is connected (a disconnected five-seat graph without isolates has components of order two and three, supplying at most four edges), unicyclic, and longer cycles cannot supply two degree-three seats. In particular the three nonisolated f-negative A seats (the two d_L=3 and the d_L=2) are the triangle vertices of this pair graph. Each pair of them has a common L neighbor and the old positive corner; thus there are **no** actual f-negative edges inside either A wing. This distinguishes the auxiliary pair graph from the physical graph.

The sum of actual negative degrees in each A wing is five. In the B_z wing it is four, with exactly one edge spent internally as proved in the earlier theorem. Consequently exactly two negative edges go from B_z to A, and summing the two A wings shows that there must be **four** physical negative edges across their two sides. Each is between the three nonisolated seats of its wing, with degree capacities \((2,2,1)\) on each side. Adjacent cross-wing sites may share at most one L neighbor.

Here is the complete small projection test, evaluated by the attached standard-library `verify.py`. Fix the first A pair graph by naming its five L edge labels, giving the five seat masks \((13,19,6,8,16)\). The other A wing is therefore obtained by every permutation of L and then an irrelevant sorting of the seat labels, giving 60 lists. The B_z wing is encoded by one triple, two distinct pairs, and three singleton incidence masks; the singletons are determined by demanding that each L label occur twice. Two seats in that wing are allowed at most one common L (they already share z), giving 180 lists. At the next stage keep any simultaneous three-wing description in which each L pair has at most two common seats among the three wings; 96 descriptions remain. This omits other physical codegrees and imposes no adjacency on any wing except the necessary constraints above. For each of the 96 descriptions, list all potential A-cross edges whose two masks intersect in at most one L. Try every four-edge subset and check the two degree-capacity triples. The exact checker finds **zero** subsets. It also reports 58 descriptions having a possible B_z link edge, purely for reference; this is deliberately not used to discard any of the 96.

The expected output is
```text
A labels, B labels, witness-compatible, with B edge, residual: 60 180 96 58 0
```
Run `python3 verify.py`. The retained cross constraints are necessary even if a description does not extend to an SRG. No eigenvalue computation, rank bound, or floating solver is used. The contradiction rules out all cases with five degree-two negatives, not only those containing a seven-vertex path.


A separate integer implementation independently reproduced all five totals `60 180 96 58 0`.
