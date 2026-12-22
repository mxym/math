# Positive-edge core reduction in the pure K4,4 relation layout

Zhang, Yongxian

Work under the pure three-plus-three K4,4 relation conditions
in the no-Fano maximal extension. Suppose the associated genuine
charge-one norm-23 field has a positive edge. This is the possible
edge between one pure A positive and one pure B positive,
written 0 and 3. This branch has not been excluded. The negative
induced graph has two edges, and these **must be disjoint** by the
[rank-free matching lemma](../2026-12-22-rank-free-true-unit123-matchings.md).
There are at most 21 necessary induced signed core profiles on the six positive plus
seventeen negative sites, up to the indicated label symmetries.

Since the field is signed-unit the h-row gives d_N=6+d_P at
a positive and d_P=2+d_N at a negative, where these are
degrees to the respective shores. Thus positive degrees into
the negative shore are 7,6,6,7,6,6. Summing the negative
degrees into the positive shore gives 38, forcing two
negative edges.

Negative stations either have two positive neighbors, or are
among the special endpoints of the negative edges. A negative
matching has four special triples; a negative P3 has
special sizes 3,4,3. Enumerate those special footprints,
modulo the interchange of the negative edges and their ends
or the interchange of the two path ends. Every cross pair
of opposite pure positive labels has exactly two common
negative neighbors, except the positive edge itself whose
common-neighbor count is one. No common zero can contribute:
zero neighbors of pure A positives lie in VA's opposite
side VB and conversely, with no W contribution. Their
positive common neighbors are likewise absent. Thus the
multiplicity of every ordinary negative cross-pair
footprint is determined after deducting the special ones.

On either shore of three positive labels, the remaining
ordinary footprints are edges of a weighted triangle.
The individual degree deficits determine its three weights
uniquely by (d_i+d_j−d_k)/2. Reject a noninteger or negative
weight, or excess within-part positive pair budget. The resulting
23-site induced graph is checked for every old pair: its
known common neighbors may not exceed one on an edge or
two on a nonedge. No claim of extendibility is made.

The generator finds 22,155 matching special footprints
after negative endpoint/edge normalization, of which 114
survive; identifying swaps of the two nondistinguished
positive labels in each shore and exchanging the shores
leaves 21. For a P3 there are 3,150 normalized special
footprints and none survives. Run python verify.py, using
only the standard library. This is a distinct conditional
calculation from the unique positive-independent core.
