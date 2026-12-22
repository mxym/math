# Five-square budget for missed-root 337 flags

Zhang, Yongxian.

Work in the whole graph or a common eligible extension in a hypothetical SRG(99,14,1,2). Assume no signed-unit 026 or 121. For any true337 b and either of its two positive roots p,q, say an induced negative square is *blind* if one of p,q misses every one of its four vertices. All squares meet at least one original root by [the exact negative-square transfer](2026-12-22-337-negative-square-and-blind-pentagon.md). We show at most five blind squares for each b, not five per root. No rank or triangle-count hypothesis is used.

By [the unit-026 transfer](2026-12-20-unit-26-37-transport.md), the roots are nonadjacent, both common neighbors are negative hats, and the four zero neighbors of each root are independent. A negative has exactly two more negative neighbors than positive neighbors. Thus the two hats have negative degree four, the sixteen private negatives touching one root have degree three, and the seventeen far negatives touching neither have degree two. In either 14-site root link, seven disjoint edges form its perfect matching, four of which pair one of its four zeros with a negative; thus exactly three edges in each link join two negatives. The six edges in the two links are all distinct: the two hats cannot be adjacent since they already have p and q as common neighbors.

Two distinct blind squares cannot share an edge: their union would be a tight six-negative set (the only possible shared-edge shape has six vertices, with negative excess one) forcing unit026 or 121 by [the square packing lemma](2026-12-21-234-337-negative-squares.md) and the charge-zero norm-26 pivot. Explicitly, their common edge and two distinct three-edge return paths give at least seven induced edges on six negatives, which produces raw026 or an impossible lower cost. If two cycles share opposite corners, their two intermediate vertices on each cycle exhaust the two common neighbors, so the cycles coincide. Otherwise if they meet in a singleton, four distinct negative edges there require a degree-four hat. But any square containing a hat meets both roots. Thus blind squares have disjoint vertex sets, also between different blind roots.

Write x for the number met at exactly one corner by the visible root and y for the number met at two. Two visible corners must be consecutive because the common neighbors of opposite corners are already used by the square. In particular there cannot be three contacts. A once-met square uses three far negatives, a whole far P3, and a twice-met square uses two, a whole far P2. None of these far sites sees a hat: its two negative neighbors lie on its own square, none of whose corners is a hat.

Let a count negative edges joining a hat to a private negative. The two hats have 8−a additional negative neighbors, all far and all distinct because their only common neighbors are p,q. Consequently 3x+2y≤17−(8−a)=9+a. In a twice-met square the two private contacts form one of the six negative edges in the two root links. None of these edges involves a hat, and all y edges are distinct. The a hat-private edges also belong to those links, so y≤6−a. Adding gives
```
3(x+y) ≤ 15.
```
Equality requires both slot inequalities to be tight. Thus no more than five blind squares occur per b.

In the same counting convention, let B be the true337 population, U234 the signed-unit 234 population, and C4 the total actual negative induced square flags on the true337s. The square involution gives the exact decomposition C4 = Qboth+Qmiss, with Qboth the total inverse negative-square flags of all unit234s and Qmiss the inverse flags from the one-negative-double nonunit 234 cell. Under the hypotheses these are the only cells. The previous disjoint-square incidence bound gave Qboth≤6U234 and Qmiss≤4·(2B)=8B. The new joint (across both blind roots) argument replaces only the latter coefficient:
```
Qmiss ≤ 5B,     C4 ≤ 6U234 + 5B.
```
This is an inventory upper bound, not a proof of any square's existence or a rank-38 contradiction.