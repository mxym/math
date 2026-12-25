# No five actual equitable 333 marks share a 17-site core

Zhang, Yongxian

On precisely the [selected rank-42 determinant-49 three-type face of the high-core theorem](https://github.com/mxym/math/commit/4fcfc07918fcf9ce6200febc53252d5ca5043843), every fixed 17-set K is contained in **at most four** actual equitable 333 marks. No extra N=412 or no-Fano condition is added. This improves the previous five bound, but does not by itself settle the face.

Suppose five marks contain K. Let δ_ij=|T_i∩T_j|−17, B=Σδ_ij, e=|E(K)|. Every outside vertex is in at most two marks, since otherwise three would share eighteen points. The preceding theorem restricts (B,e) to (24,0), (25,0/1), (26,0/1). Its surviving triple types and signed residue formula determine all entries δ_ij up to relabeling. These are the only groupings:
* B=24: four marks in a group and one singleton; δ=2 within the four and 3 between the groups.
* B=25,26: take a group of three and two singleton groups; δ=2 within the three, 3 between that group and either singleton, and B−24 between the two singletons. For B=26 the two singleton marks have identical residue but are kept physically separate.

The checker independently tests these descriptions for **all** surviving multisets of five signed labels, allowing all repeated labels and trying every bijection to the displayed groups. This is a renaming of the marks, not a symmetry assumption on Γ.

Let group sizes be n_a and group counts at a vertex be w=(w_a). Partition the real graph into K, the empty outside cell, one singleton cell per group, and one cell per feasible pair of groups, allowing an equal pair of a group of size at least two. A pair cell ab has size n_a n_b δ_ab for a≠b or binom(n_a,2)δ_aa for a=b, since no outside site lies in three marks. Denote these sizes by P_ab. The single cell a has size 16 n_a minus the weighted sum of the P_bc, counting multiplicity of a among b,c. Each mark contributes 33−17=16 outside sites. The empty cell has size 2+B by inclusion-exclusion. K has weight (n_a), each other cell has its zero/one/two label weight. The full cell sizes sum to 99.

If a vertex in cell w has neighbour histogram h, the row totals are Σh=14 and
```
Σ_j h_j w_a(j)=6 n_a−4w_a      for each group a.
```
These are actual neighbourhood counts summed over the individual literal marks in group a. The count h_K is at most six, and at most e inside K. Enumerate h_K=0,…,6 and all pair-cell counts from zero to their physical capacities (and at most 14−h_K); then each singleton count and the empty count follow uniquely. Retain exactly the integer rows with all cell capacities, excluding the vertex itself. The number of vertices with each histogram is nonnegative. Their per-cell populations, edge reciprocity, the identity A²=12I−A+2J between every pair of cells and twice-e count of K-internal edges supply exact integer equations. No labelled five-mark configuration has been omitted.

For all five cases the supplied integer combination is nonnegative on every allowable histogram but has negative prescribed total:

| B | e | all eligible histograms | prescribed total |
|--:|--:|--:|--:|
|24|0|219|−23,704,632,072|
|25|0|1,069|−370,844,021,667,966,048|
|25|1|1,078|−1,118,370,569,113,545,192|
|26|0|1,320|−34,195,960,080|
|26|1|1,329|−552,778,324,560|

These are all integer contradictions, not numerical solver statuses. Any larger common-core family contains five distinct marks, completing the proof.

Replay from this directory: `python3 -I -B verify.py`. The checker uses Python standard library, reconstructs the full residue classes, integer histograms and all certificate coefficients, with no floating point or external solver.
