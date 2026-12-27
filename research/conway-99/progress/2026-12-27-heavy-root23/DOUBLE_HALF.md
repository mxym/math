# Counting the squares with two real half-sources

Zhang, Yongxian. Assume rank 38, fourth support, true 125 and no true 018, 026, 228 or 230. Let D be the physical unoriented ordinary 016 population. This is a necessary global lower bound, not an exclusion of the support.

A pair of nonadjacent vertices has two common neighbours. They cannot be adjacent since then those two neighbours would have two common neighbours despite being adjacent. It follows that every nonedge belongs to precisely one square as its diagonal; there are 99·84/4=2079 physical unoriented squares. For a source of type 016 call a square *full* when all its four vertices lie in the source; call it a *half on one diagonal* when the two vertices of that diagonal have the same (nonzero) sign, exactly one common neighbour is of opposite sign, and the other is zero. The intrinsic 8-by-8 bipartite core has twenty pairs in either shore with two common neighbours, and eight with one; full squares are counted on both shores. Hence a source uses twenty full squares and sixteen different half-squares. The half-square keys from opposite shores of a single source are distinct: the unused fourth point is zero.

If two different sources contain the same diagonal on the same shore (orient both to make it positive), the [physical angular classification](https://github.com/mxym/math/commit/fea603f674ca1378c6797e22268a202fe6213541) gives only product four: two same-signed agreements at angle two require 230, the one-angle exceptional configurations require 228, and zero or negative products cannot contain two positive-positive sites. The [four-agreement theorem](https://github.com/mxym/math/commit/1e813dcd2bd4c5ca5d7f6944e7f0b9f66c20cade) says these four agreements are a physical square. Its two other vertices must be the two actual common neighbours of this fixed diagonal. Therefore a half-source is unique on its diagonal; it cannot coexist with any full source on its square, since the full source uses both diagonals.

Let Q be the number of different full squares, Q5 the number occupied by five sources, E0 the number occupied neither by a half nor a full source, and T the number occupied by two half-sources. Each unfilled square has at most one half on each diagonal; the two halves, if both present, come from distinct sources. Counting all physical squares gives the exact identity
```
T = 16D + Q − 2079 + E0.
```
The fivefold bound on one true square is used in the [published edge/wing argument](https://github.com/mxym/math/commit/dcf0485c61b19d4e7cf7546f050d2d1e6368f3f3). Thus Q≥4D and also Q≥ceil((20D−Q5)/4). In particular T≥max(0,20D−2079): for example D=108 forces at least 81 such physical squares; D=141 forces at least 741. These examples do not assert every D between them can actually occur.

## Recovering each double-half square at its unique anchor edge

For two opposite halves on the square there is exactly one vertex of the first diagonal in both sources, and exactly one of the second diagonal in both sources. These two common vertices form the unique anchor edge e=(p,u). Orient the sources at p positive and u negative. The twelve exclusive neighbours of p and the twelve exclusive neighbours of u are matched in the ambient graph: each p-wing vertex v is nonadjacent to u, so its two common neighbours with u are p and one u-wing vertex q (the unique common triangular mate of p,u cannot be adjacent to v by the matching structure of N(p)). There are no other cross-wing edges. Thus the twelve wing labels at e index the twelve squares containing e.

Each through-source picks three tips in each wing. Those selected on both wings are its full square labels. By the ordinary core, a through-source either has three full labels, or has two full and just one further p-wing tip and one further u-wing tip, of different labels. Write x_e for the number of the second kind. Shared tips across sources are exactly shared full labels by the [wing-tip lemma](https://github.com/mxym/math/commit/dcf0485c61b19d4e7cf7546f050d2d1e6368f3f3). Let A_e,B_e be the sets of *singleton* labels selected only on the p-wing or only on the u-wing, respectively. Both have size x_e. Each label in their intersection reconstructs two different sources, each taking the missing tip of the other's half; conversely each two-half square has one anchor and one such label. With m_e the number of different occupied full labels at e, this proves
```
T = sum_e |A_e ∩ B_e|,
max(0, m_e+2x_e−12) ≤ |A_e ∩ B_e| ≤ x_e,  and |A_e ∩ B_e|=0 for x_e≤1.
```
For x_e=1 the two sole singleton labels belong to the same source and are different. Each ordinary core has sixteen two-square edges so sum_e x_e=16D. It is important *not* to discard product four here: the two sources could share a different full square containing this same anchor edge.

## Physical angular upper price without discarding product four

Write Z for two different 016s of product zero sharing an edge, K1e for acute product-one pairs with a common edge, B2e for product-two pairs with a common edge, and B4 for all absolute-four pairs (unordered unoriented throughout). A fixed pair on a fixed anchor e pays at most two half-square labels, one for each choice of which source gives the p-wing singleton. Zero pairs with an edge have exactly two common edges. One- and two-product pairs on this no-228 palette have at most one common edge: the aligned cells supply one node of each sign, and there is at most one opposed node. Four-product pairs meet in a whole square S. In each native core, the number of two-square edges *along a given full square* is at most two: among the twenty squares, eight have just one and twelve have two opposite ones. Consequently at most two edges of S are eligible anchors for this fixed source pair. We obtain
```
T ≤ 4Z+2K1e+2B2e+4B4 .
```
There is a finer real-stock version of the last term. Let P=f−g be the true 024 difference of a four-product pair in an acute orientation. Each double-half anchored on their common square S spends an actual native edge qv wholly positive or wholly negative on P: the two private corners q and v are adjacent, and one is f-only and the other g-only, of opposite source signs. This physical edge is used at most once on P. In fact its f-only endpoint is adjacent to exactly one vertex of S of opposite source sign: it cannot see both, since those two already have both their common neighbours in S; its same-sign sites are independent. Likewise the g-only endpoint finds the other anchor vertex uniquely. The signed 016 Sidon property identifies the unordered source pair from the unoriented P. Hence in the last display 4B4 can be replaced by
```
sum_{physical four-product pairs} min(2a(f,g), 2e(P)),
```
where a(f,g)≤2 counts the edges of S that are two-square edges in *both* cores and e(P) denotes the number of native edges in either shore of P. The latter equal shore counts and e(P)≤3 are proved in the [024-edge-stock theorem](https://github.com/mxym/math/commit/aa94a39c). No claim is made that these native edges are disjoint from other published 024 expenditures. No floating-point or lower-end 221 price is needed.

Run `python3 -IB double_half.py` for the independent core incidence census and the complete four-case local singleton bookkeeping.