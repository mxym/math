# Conway’s 99-graph: at most 64 induced rook grids

Author: Zhang, Yongxian.

In any strongly regular graph with parameters `(99,14,1,2)`, there are at most **64** induced copies of the three-by-three rook graph. This improves the previous [bound of 66](https://github.com/mxym/math/tree/90c12b533fd07b10e99a6eed1fcd008b43d963d9/research/conway-99/grid-bound-66). It does not establish existence or nonexistence of Conway’s 99-graph.

The [proof](pairs.md) uses two families of paths between grids. Any five-grid collision in these families has at most three hinges. The final contradiction is checked by integer multipliers for the cases of 66 and 65 grids. It does not rely on a preliminary bound of 65 or on excluding four- or five-hinge cycles.

* [Replay and dependency guide](GRID64-DIRECT.md)
* [Complete incremental proof and source archive](conway99-grid64-direct.tar.gz), SHA-256 `ca117749469a484fa61164bf920fcdfedadb0f04f37aa33c6e0feff383ee4d18`
* [Independent check transcript](INDEPENDENT-CHECKS.txt): both integer certificates, all three preliminary tree tables and the first tree interval, the initial diamond interval, the four initial nonzero hinge intervals, and seven zero hinge masks were reproduced. The archive contains the original complete terminal records and commands for all the longer intervals; those intervals were not all independently rerun for this check.
