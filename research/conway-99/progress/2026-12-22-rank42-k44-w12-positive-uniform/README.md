# No uniform twelve-edge W at positive-edge pure K4,4

Zhang, Yongxian

Assume the physical pure three-plus-three K4,4 relation in the no-Fano M52 branch, and exactly one positive edge in its genuine123 field. If e(W)=12, at least one W cell has degree four (the previously excluded degree-six case is used here). This note excludes the entire degree-zero/two case at this sign. It does not by itself exclude the other twelve-edge cases, the negative sign choice, all M52, or a rank.

## From neighborhoods to whole graphs

Each of the four rows and columns of the physical W grid has total degree six. For degrees zero/two the four isolated sites form a permutation matrix, which may be labeled diagonally. Edges join distinct rows and columns. On the twelve remaining sites W is 2-regular.

The first three integer duals exclude fixing site 1 (row zero, column one, indices starting at zero) with W-neighbor pair (4,6), (6,7), or (6,14). The next two exclude jointly fixing N_W(1)=(4,11) and N_W(4)=(1,2) or (1,3). Take all images under simultaneous permutations of the four row/column labels, plus exchange of the two parts; this exchanges the two symmetric signed-core shores and is allowed at this sign. These are relabelings of fixed profiles, not assertions about automorphisms of the graph.

At each of the twelve active sites select a pair of allowed neighbors. For a pair of sites reject choices prescribing inconsistent edge bits, or containing either forbidden joint mask. Branch on a surviving site's remaining choices; remove an individual choice only if it has no compatible choice at another site. The recursion visits 948 nodes. The resulting genuine edge-symmetric labeled 2-regular graphs count as follows:

|component sizes|labeled|label orbits after omitting four triangles|
|---|---:|---:|
|4+8|234|12|
|4+4+4|108|15|
|12|102|4|
|3+9|16|2|
|3+3+3+3|56|previously excluded|

The 56 four-triangle cases were excluded for both signs in 862b2a54. The remaining 460 graphs have 33 physical grid orbits; each now has an exact full-graph infeasibility certificate.

## What the certificates use

The per-site profiles use only actual SRG(99,14,1,2) requirements, old coclique label quotas, signed-core populations, local neighborhood matching and the 36 genuine balanced neutral028 angular identities. The exterior counts are five per within-part label, one per cross label. The physical pair moments have normalization four times the label-pair number when using both endpoint incidences and doubled common neighbors. At a fixed actual W graph, only its outside witnesses for a W pair are counted (two less adjacency and already known W common neighbors). The fixed graph has no label-orbit folding in its column generator: in particular counting an individual W edge by the smaller labeled endpoint is legitimate there. When using orbit folding in the earlier neighborhood masks, half-angle costs and edge incidences are doubled symmetrically with no endpoint truncation.

The two old positive-edge core Nhat caps are the ones in the sixteen-edge theorem a796976c; their elementary proof is independent of grid edge count. For the joint masks the extra WTwoDouble inequality has the following short proof. Let P be either distinguished positive triple. Any two physical witnesses each seeing at least two vertices of P share one vertex of P. Hence no two distinct W sites can both be adjacent to both witnesses, or the witnesses would have at least three common neighbors. This justifies a separate cap one for each W pair and side. No zero cost branch, numerical optimizer, unspecified epsilon choice or heuristic graph is used in replay.

## Reproduction

Run python verify.py from this folder with standard CPython. The default recomputes the graph cover and checks all 38 exact rays: three single masks, two double masks, and 33 whole graphs. It regenerates each necessary physical profile, clears the rational-ray denominator, and checks every integer coefficient dot product is nonnegative while the population RHS dot product is strictly negative. Optional slices: python verify.py orbits; python verify.py one; python verify.py two; python verify.py graph 0 11 (half-open). Arithmetic and iteration require no third-party packages.


[Download replay.tar.gz](replay.tar.gz) (107,802 bytes; SHA-256 `2370a8d4d1e950903a4d36822cc39a15d49b0b1c46b069942ca288013d134c62`).

```sh
tar -xzf replay.tar.gz
cd rank42-k44-w12-positive-uniform
python3 verify.py
```

An independent replay regenerated the same 948-node cover with all 33 remaining graph orbits, and checked all 38 exact certificates without omissions. Combined with the degree-six exclusion, the positive-edge twelve-edge grid must contain at least one degree-four site.
