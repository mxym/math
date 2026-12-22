# A uniform-degree twelve-edge grid has at most two triangles

Zhang, Yongxian

Assume an actual pure three-plus-three K4,4 Hoffman relation, and
assume that the degree of each W-cell is zero or two and e(W)=12.
Then W contains at most two triangles. This holds whether the
derived true123 field has zero or one positive edge. It does not
exclude the other uniform-degree topologies or the twelve-edge
branch as a whole.

There are exactly twelve active physical cells and, from the
six-degree-sum quota in every row and column, exactly three in
each row and column. The isolated cells are a permutation matrix,
which may be labeled diagonally. The actual graph on its active
cells is a disjoint union of cycles. Three triangles would leave
just three other active sites, themselves necessarily a triangle.
Thus it suffices to exclude the case of four whole triangles.

A possible W triangle has three cells in distinct rows and
columns, because W edges join distinct labels in both parts.
There are 44 such three-subsets of the off-diagonal grid. Enumerate
partitions into four disjoint triangles recursively by exhausting
the first uncovered cell, obtaining 56 labeled covers. Modulo
simultaneous permutations of the four rows and columns (preserving
the isolated diagonal), and swapping parts, the covers have five
grid orbits. Restore the one additional transposed orbit in the
independent-positive sign case, which does not exchange parts.
Thus exactly six independent-positive and five positive-edge
graph/sign cases suffice. No geometric automorphism is assumed.

For each actual W graph use the same fixed-label local profile
and exact moment method as the eight-edge proof 6835d61b and the
twelve-edge extremal proof b60d88d4. W-W witnesses here are counted
outside the exact W graph, from 2 minus adjacency and the known
W witnesses. W-V and distinct V-V witness rows are doubled with
both adjacency endpoint incidences (RHS 20 and 100); repeated
independent V classes have RHS 40. The full actual angular cost
and edge ceiling are imposed for all 36 genuine neutral028 halves.
Individual local profiles are not folded by a label action.
The total W-pair witness surplus is twenty. In this degree pattern
its entire five size-four units are available outside W. Use all
physical signed core populations, old-coclique quotas, and local
matching/neighbor constraints of the previous fixed-grid proofs.

Run `python verify.py` with the standard library. It reconstructs
all 56 covers, the five plus one orbits, and exact coverage of all
eleven required signed cases; it regenerates all necessary profile
columns and checks the rational rays by integer arithmetic.

[Download replay.tar.gz](replay.tar.gz) (34,633 bytes; SHA-256 `daa15428b0ed65fd82ea876ef85811a0fda73fbe8d96153c853b91a42ec9e621`).

```sh
tar -xzf replay.tar.gz
cd rank42-K44-w12-uniform-fourtri
python3 verify.py
```

The independent replay covered all eleven exact signed keys and checked every rational certificate.
