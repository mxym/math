# Three exceptions per oriented 018, without rank or palette assumptions

Zhang, Yongxian

Select any family of genuine ordinary 016 axes containing no pair of absolute product four. The four roots of a perpendicular pair with four common support sites give distinct raw 127s as in the [rooted bank](../2027-01-02-ordinary-orthogonal-127-bank/). From each nonunit image subtract the station column at its unique double position; this recovers an oriented true 018. **At most three such images can give the same oriented 018**. This is a statement at every station rank, on every palette, for the indicated family (in particular for the full ordinary inventory when there is no genuine 024). Thus, writing E2 and E4 for perpendicular pairs in this family with two and four common support sites, respectively,
~~~
2D + 2E2 + 4E4 <= N127 + 3 N018.
~~~
N018 counts both orientations, N127 counts the actual signed-unit charge-one fields. There is no hypothesis excluding 125, nor a finite-field rank check in this proof.

Take the [previous four-mark reduction](../2027-01-02-ordinary-127-three-exceptions/README.md) only through its first 156 unrestricted integer obstructions: it classifies every four-mark 018 into five charts, with 26,39,56,16,20 marked parent templates. The sole remaining chart/template is zero-based 2/51. We replace the later 125-absence and rank-40 argument, not the unrestricted prefix. All eight parent axes are distinct. On the remaining diagram the 18 signed 018 support sites induce a bipartite graph. A possible exterior station has a type (M,s) recording its subset of neighbors among these 18 points and its signed occupancy in each of the eight parents. Rebuilding the previous necessary local conditions gives 616 such types. These types need not be sufficient.

Each actual edge i j of this bipartite support has a unique triangle vertex y, which is exterior; its type (U,t) must have i,j in U. Suppose one such type is fixed. There are now 80 other exterior stations v. Write b for its adjacency to y. Keep only formerly allowed and not already disproved types, omitting all other types with i,j both in their mask. The only additional restrictions needed are:
* M and U supply at most 2-b common neighbors for v,y.
* If b=1, y,v cannot share a signed shore in any ordinary parent (each shore is independent). Also for each old point k the known common neighbors of k and v, including y when k sees y, are at most 2-[k in M].
* If v,y lie on opposite shores of at least three different parents, they must be adjacent by the [all-rank opposite-triple theorem](../2027-01-02-all-rank-no-opposite-triple/).

For a fixed type at y use the previous unconditional population rows on the 81 exterior sites, subtracting y's contribution from their right hand sides. Append exact marked-site rows on the other 80 sites:
~~~
sum b = 14-|U|
sum b [k in M] = 2-[k in U]-|U intersect N_old(k)|
sum b f(v) = -4 f(y) - sum_{k in U} f(k)    (each of the eight parents f).
~~~
These are degree, common neighbors, and the eigen-equation, independent of rank. The verifier demands that each sign-cell/height upper capacity have a nonpositive multiplier, that every remaining (M,s,b) column have nonpositive cost, and that the total right hand side have strictly positive cost. This certifies that the proposed (U,t) never occurs anywhere in a completion of this 18-site diagram; hence this exact type can be removed for all subsequent candidate caps, including different edges. No unpriced type is removed by this induction. At the end an actual edge has none of its allowable caps. This rules out four marks.

Run `python3 -IBu verify.py` from this directory with the earlier three-exception package as a sibling, or pass its directory as the sole argument. Only its hash-pinned published boards.py is imported. Standard Python, no solver. The checker verifies the whole final marked diagram, not a randomized list of caps.
