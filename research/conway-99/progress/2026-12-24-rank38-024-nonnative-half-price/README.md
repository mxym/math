# A half charge for nonnative boxes on the 024 split shelf

Zhang, Yongxian

Assume just G016=G026=0 at rank 38. With the definitions of [the physical mixed box price](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73), we sharpen it to
```
E6 <= 9 G024/2 + T0 + T1/2,
B + (2239139/2160231) T0 + (204659/4320462) T1
    - (11867800/213862869) E8 >= 843941271446/71287623.
```
In particular if B=T0=0 then **at least 262,743 actual nonnative boxes** are required, using the [tangent-residue price](https://github.com/mxym/math/commit/292587759263c1c576d2dec6deaf5550798bca54). This is a necessary condition, not a contradiction on the entire face. Without the last tangent bound the number is already 250,248; when native boxes are permitted the coarse unweighted minimum remains 11,437.

Fix the sign of one actual cost-24 axis q; write its global 018 splits as the half-differences t, up to sign, of norm 12. Noncoincident splits have real inner products 0, ±2 or ±3: the two complementary actual corner products sum to 12, absolute values 5 and 10 being forbidden. The ±2 case is a physical 4+8 box, and equal projective residues yield a native box. Collapse duplicate projective residues to single representatives: a class of size m loses m−1 vertices, at most its binom(m,2) native boxes. The remaining graph is simple, on distinct residue lines, and all its tangent edges (the ±2 pairs) are nonnative. Hence it suffices to show n−e/2≤9 on this graph and all its induced subgraphs; e is its number of edges.

As in [the signed five-space argument](https://github.com/mxym/math/commit/d4cc2a46700662e07d0129f18044b5fa4f3de997), divide the residue form by 5 to normalize the lines to norm 1 in the standard square five-space. The allowed finite products of *different* lines are 0, ±2 on nonedges and ±1 on edges. On pairs with product ±2 the sign is exactly the sign of the real half-field product ±3. There is no triangle all of whose products are ±2 with positive sign product: orienting gives three real 018s of pairwise product nine, which is already forbidden without missing-shelf hypotheses.

While degrees at least two exist, remove one such vertex. This cannot decrease n−e/2. The final graph consists of isolated vertices and a matching. Select one endpoint of each matched edge and all isolated vertices, giving an independent base I of size ℓ≤9. If the matching has m edges, the desired inequality is exactly 2ℓ+m≤18. It is automatic for ℓ≤6, as m≤ℓ. For ℓ≥7, the signed five-space enumeration can be reused without naming a graph or assuming that a permissible base is physically attained:

1. Choose a maximum mutually orthogonal subset in I, move it to the first α axes by Witt isometry, and generate the other members. α=1 cannot give seven: signing every vector to the same product −2 with the first forces all off-diagonal products −2; the Gram has rank at least ℓ−1. The replay regenerates every chart for α=2,3,4,5. It tests all nonedge signs and forbids an independent orthogonal replacement that would contradict maximality of α. This only prunes impossible bases.
2. For each completed base B, a matching partner v of b∈B is some one of all 1,225 projective norm-one lines. It must be tangent only to b, have allowed nonedge products to all other members of B, and satisfy the signed triangle condition. The distinct residues requirement is explicit.
3. At ℓ=7 it is enough to have at most four mutually attainable partner colors. If the number of individually possible partners' base positions exceeds four, enumerate transversals with pairwise compatible nonedge products and check all signed triples with the base and earlier selections. The same search at ℓ=8,9 finds no individually possible partner in any chart. The following are bounds, not counts of physical bases:

| ℓ | Representatives before identifying equivalent bases | Upper bounds on m and chart counts |
|---|---:|---|
| 7 | 22,978 | 0:130; 2:1,344; 3:9,408; 4:12,096 |
| 8 | 2,079 | 0:2,079 |
| 9 | 15 | 0:15 |

Every row gives 2ℓ+m≤18, proving the asserted single-axis and then global 024 counts after restoring duplicates. The complete checker reconstructs all 25,072 relevant bases rather than sampling.

Finally, in the cited physical price the positive combined coefficient of the two geometric rows is W=182255500/2160231. Both rows upper-bound the same positive E6 term with coefficient 16·99/(17200·140). Replacing the old full T1 charge by half its value therefore subtracts W·16·99/(2·17200·140) from the old T1 coefficient and changes nothing else. On B=T0=0 the independent tangent bound 2T1≤48E8 is valid, so divide the right side by 204659/4320462 − (11867800/213862869)/24 and take the ceiling. All generation, multiplication and rounding use the standard library: `python -I verify.py`.
The [independent nonnative 028 split spectrum](https://github.com/mxym/math/commit/2b989bcb62b507a1c90108153c503f7aaece8c42) caps each actual unoriented nonnative 028 sum axis at 20 boxes. Thus in the same B=T0=0 subface this demands at least 13,138 distinct splittable unoriented axes (26,276 when counting both signs), not merely a raw-shell population.
