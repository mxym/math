# Separated six-grid roots: the four-corner matching preserves both coordinates up to flips

Research progress, 2026-12-20. Zhang, Yongxian.

Use the labels and notation in the [23-site chart and deep-36 theorem](../2026-12-20-two-separated-roots-deep36.md). The four fixed corners in each slice are indexed (1,1),(1,2),(2,1),(2,2), in that order. Label the two noncentral values on each axis as bits 0,1. Then the slice-corner matching must have the form
```
(i,j) ↦ (i XOR α, j XOR β),  (α,β)∈{0,1}².
```
This excludes 20 of the 24 labeled permutations. It does not rule out the four translations; they all have integer solutions to the relaxed contact counts below. Those positive witnesses are not graphs.

## Incidence system on 31 sites

Take the 23 chart vertices together with the eight independent I points, retaining exactly the chart adjacency, the four-corner matching, and the two known high contacts of each I. The eight I are labeled I_{uv,s}; on opposite labels (u,v)→(3−u,3−v) the R pairing preserves s and S pairing flips s. Every unknown vertex has a contact word on these 31 points. For every single chart vertex i the required total incidence is 14−deg_D(i). For every distinct i,j the total pair incidence is M_ij=2−D_ij−(D²)_ij. Here D denotes the 31-site adjacency. These scalar requirements also apply to the eight I. There are 68 outside points. A word's intersection with the 23 sites must hit each of the four designated grids exactly once. Enumerate all such exact covers; they already exhaust the possible core supports.

The structural theorem determines all allowed extra I contacts of an outside point: an R- or S-center has one I (the one in its face), and a singly incident noncentral wing site has exactly both I of a prism of its own root. Each deep C or J word has two I sharing exactly one binary label; each A or B word has one; each F word has none. Reject any word carrying a physical pair of zero demand. Its known neighbors must induce a matching, because the full local graph is a matching. Most importantly, for **every** anchor i the proposed word w must obey
```
sum_{j in w} D_ij ≤ 2−[i in w].
```
These are the common neighbors of i and the proposed outside point already inside the 31-site core. The bound uses only the SRG parameters and is also valid when i is not in w.

Additional integral margins express the proved rooted-prism counts: each I sees one center site from its own root prism; a prism has one noncentral single site at either noncentral root label, and each corner in the opposite slice and each of the two still-uncovered tips at the third slice is seen by exactly one site of that prism. The two I in that prism already cover the other two opposite high tips. Each I has exactly one deep A and one deep B neighbor; each slice corner has one deep F neighbor. All of these are necessary conditions, not independence assumptions.

Let A have the resulting integer incidence columns and b its positive integer right hand sides. Common flips of the two tip labels along each coordinate, transported across slices, conjugate the matching by a square translation. Interchanging the high roots takes inverse matching followed by interchanging the axes in both slices. These two actual relabelings give 9 chart representatives; no automorphism of a graph is assumed. How the final separator works:

* In each of six excluded charts, the script stores a binary row selector u and sometimes an integer row vector f. It verifies ub odd, fb=0, fA≥0 entrywise, and uA even in every column with fA=0. In an integer nonnegative solution Ax=b every column with fA>0 has multiplicity zero, a contradiction on taking parity of ub. In three charts no f is needed. In the other three the number of nonzero face entries is 20,20,28, all ±1. There is no numerical solver or branch-search assumption in the replay.
* In each of the remaining three orbits the verifier provides 68 distinct actual columns whose sum is the entire b. These cover respectively identity, a flip of one coordinate, and flips of both. Reintroducing the allowed relabelings gives all four literal translations and nothing else.

Run `python3 replay.py`. It rebuilds and sorts the actual profiles and constraint rows from the contact geometry, verifies every entry of the six contradictions and the three positive examples, and checks all 24 labeled maps against the asserted four. It needs no numerical library, downloaded data or network.