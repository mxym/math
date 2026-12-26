# Rank 38: at most six mutually square-intersecting Fanos, and a compulsory 024 inventory

Zhang, Yongxian

In a rank-38 Conway candidate any family of Fano lines of constant absolute product four has size at most **six**. No other marking is assumed absent. If n is the whole unoriented Fano count, the number of genuine unoriented 024 directions must therefore satisfy
```
L024 >= 6*binom(floor(n/6),2) + (n mod 6)*floor(n/6).
```
For instance n=70 would require at least 374 such directions. This follows by Turán on the angle-four graph: its missing edges (products 1 or 2) inject jointly into L024 by the [previous physical endpoint invoices](../2026-12-21-fano-endpoint-injections/README.md). Combined with the [disjoint three-color bounds](https://github.com/mxym/math/commit/2052ac02ed9dfb0cdaf939467b73c888d5bb965c), their number is also at most T−b3+L024−b4. None of these prices alone rules out rank 38.

## Joint geometry of the shared square

Fix Fanos a,b of product −4 and call c a petal if its oriented products with both are +4. An unordered angle-four pair canonically defines the number of such petals: a negative-sign triangle is exactly a petal under this orientation. The [physical contact table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) gives the common induced square Q0, with opposite signs on a,b; c avoids Q0. Its intersections with a and b are two disjoint squares agreeing with their signs, one on each Fano board. Each board is the bipartite graph on two copies of the seven nonzero vectors of F2³ with adjacency given by binary product one. For the fixed Q0, exactly eight squares are disjoint from it, leaving only 8² possible footprints for c.

For two different petals c,d put t=c·d. The actual neutral field w=a+b−c−d has squared norm 16+2t and w·c=−6−t. Products −4,−2 give impossible positive costs below 14. At −1, w would be a Fano with forbidden product −5 with c; at +1, it would be an 018 with product −7 with c, which is [also forbidden](../2026-12-24-fano-018-226-matching/README.md). Orthogonal Fano pairs do not exist. Hence t is **+2 or +4**. On their common sites the signs of c,d agree. Since w has cost 20 or 24 and must be signed-unit, no such site can be outside the two base supports. All common sites of c,d are exactly the intersections of their two known footprints. For t=2 they are one positive and one negative **joined by an edge**, using the [nonedge exclusion](https://github.com/mxym/math/commit/070deb2f082a755dd3ac874e8966baa045cccfd6); for t=4 they form a 2-by-2 actual square. In particular distinct petals cannot have the same footprint.

It remains to model the possible edges joining the two ten-point private parts of a and b. Of each private shore's five vertices exactly four see one Q0 neighbor, the fifth sees none, by the explicit Fano board. Every visible site outside the other Fano has exactly one neighbor on each of its shores. The Q0 neighbor of a private site has in the other Fano the *same* sign as that private site (Q0 has reversed signs). Each of the four standard private sites on each shore consequently needs precisely one **opposite** private cross-neighbor. The remaining two exceptional sites (one per shore) are both invisible if u=2 and both visible if u=0, by the Fano intersection table: none of the standard sites can be invisible. At u=2 this leaves two independent 4! matchings between opposite private shores. At u=0 the only same-sign private edges possible are the exceptional-exceptional pair on each sign; both are forced, after which two independent 5! opposite matchings remain. The unknown relative labels on Q0 cannot restrict the test: all these matching assignments are included.

For each proposed petal use only the true induced 8-vertex subgraph of its two disjoint squares. In the actual Fano model display a fixed first square (any square is equivalent: any two distinct vectors of F2³ can be mapped to any other such pair by GL(3,2), with the dual action on the other shore). Try each of its eight disjoint squares and all swaps within the two points of each sign on each square. This gives the full list of 16 possible 4×4 private cross-incidence masks. Test the mask on the proposed two base squares. For each pair of surviving petals verify their known intersection count, signs, and every required edge just proved. The exact clique census over all 576 or 14,400 private matchings yields:
```
                                  u=2   u=0
max petals pairwise product 4      2     3     (all ranks)
max petals of either product       2     8     (all ranks)
same, rank 38                      2     4
```
For the last line, the full Gram on a,b and the petals is determined (every petal pairing is its known support intersection). Its rank mod 7 is at most six; a nondegenerate six-dimensional principal basis must have square determinant, since the rank-38 residual form is represented by the sum of six squares. Only necessary conditions are used. In particular if tau is the number of sign-negative triangles of three actual product-four edges, then 3*tau<=4*n40+2*n42 in rank 38, where n40,n42 denote the numbers of unordered product-four pairs with u=0,2.

## Finite Gram and the six-line bound

Divide the mod-seven Gram of a product-four family by four. This gives diagonal zero, off-diagonal ±1 and rank at most six. Use the [complete normalized principal-basis construction](https://github.com/mxym/math/commit/2052ac02ed9dfb0cdaf939467b73c888d5bb965c). For a rank-six basis discard nonsquare determinants (scaling by four in even dimension does not change square class). Apply two extra physical conditions to each enlarged signed matrix:
1. Four with all four triangle sign products negative could be switched to all six pairings −4, giving their sum norm 8, impossible.
2. Every edge lies in at most **three** negative triangles within this family, by the monochromatic petal result above. If all angle-four pairs have u=2, at most two.

Testing every basis and every allowed extension gives maximum family at Gram ranks 2,3,4,5,6 respectively **2,3,5,5,6**. This finite classification is a necessary condition, not the construction of any families.

There is also a shorter argument on the *narrower* face missing 024: all Fano pairs then have product-four magnitude by the two older endpoint invoices. On any four Fanos their four triangle signatures multiply to +. Four negative triangles are impossible as above; two negative triangles can be switched to exactly one positive edge and five negatives (switch the shared edge of the two positive triangles to +, then the other five to −). Their sum would have norm 24, producing a genuine 024. Thus if there are four or more Fanos all triples are balanced and the family can be oriented entirely +4. Any seven would have full-rank normalized Gram J−I mod 7, impossible at rank 38. The analogous argument bounds rank 40 by four.

**Independent replay (standard Python, no solver):**
```
python3 -IB private.py mono
python3 -IB private.py full
python3 -IB private.py rank38
python3 -IB seidel.py
```
The exact histogram at every clique size is checked, rather than merely reporting the largest sampled family.
