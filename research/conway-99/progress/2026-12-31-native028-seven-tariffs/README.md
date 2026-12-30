# Native 028 seven-split angular prices, without a palette restriction

Zhang, Yongxian

At rank 38 fix an actual original-native neutral field h of squared norm 28 up to sign, with m different unordered decompositions h=f_i+g_i into genuine 018 fields. No restriction on 016,020,024,026 or 226. With w_i=f_i−h/2, write O,B,D for the counts of pairs with |w_i·w_j|=0,1,3 respectively. They count precisely the physical (22,22,28),(20,24,28),(16,28,28) boxes at this particular root, so O+B+D=binom(m,2). All three products and the **at-most-seven** cap on every D-free subset, even when 016/026 exist elsewhere, are from the [thirteen-box physical shelf](../2026-12-24-rank38-thirteen-physical-boxes/README.md), not a new cardinality claim. A native h may be nonunit.

On seven **D-free** decompositions we show **B>=7 if h is unit**, and B>=2 in general. Thus with D=0, any unit native h has O<=14, and any nonunit native h has O<=19. Splittings of h are never identified up to an optional independent sign on both parents: fixing h fixes their sign, while exchanging the two parents replaces w by -w.

**Sparse signed seven-vertex test.** The physical finite vector space has dimension six and square determinant in the ordinary normalization; a midpoint has square 11=4 mod 7. When D=0 its Gram on distinct vertices has entries 0,±1, with support graph the B pairs. On a unit axis there cannot be four pairwise orthogonal w: the [three-column unit-axis proof](../2026-12-29-unit028-three-split-two-five-markers/README.md) through the four-column parity contradiction applies to these four selected splits alone; no absence premise from the separate forced-cross-edge paragraph is needed. Thus for the unit test keep only B-graphs of independence number at most three. In general orthogonal families have size at most six, since the residue Gram of such a family is nonsingular diagonal.

Enumerate every simple graph on seven vertices with at most six B edges, retaining all such graphs for B<=1, and only independence-number-at-most-three graphs for B=2..6. Generate all labelled edge subsets; relabel to nondecreasing degree order and remove duplicates only by actual permutations within equal-degree classes. Sign changes at vertices let all edges of any spanning forest be positive; try all signs on the other edges, not just all-positive adjacency. With four on the diagonal, the determinant must vanish, and every nonzero principal six-minor must be a square mod 7: those six vectors would be a basis of the ambient square-determinant space. No converse is assumed. At B=0,1,5,6 the respective signed candidate counts are 1,1,2,10; every candidate violates at least one necessity. B=2,3,4 has no support graph with independence at most three. This gives both seven-vertex assertions.

**All-palette lifting.** Put k=3 for a unit h, 6 otherwise. Write beta(m,k) for the number of same-part pairs in the balanced k-partition. On the whole splitting set, not merely after deletion,
~~~
D >= beta(m,7),            B+D >= beta(m,k).
~~~
The first inequality is the old seven-split theorem on every D-free subset; the second is the orthogonal cap. If D=0 additionally use the seven-vertex assertions above. These necessary integer inequalities give
~~~
unit:      O<=14+8D, O<=3+3B+3D, O<=m+2B+2D;
nonunit:   O<=19+9D, O<=15+2B+9D, 2O<=2m+18+3B+16D.
~~~
Indeed for each m<=28 test every possible D and the smallest permitted B, which maximizes each left-minus-right expression. At m>=28, D>=m(m−7)/14 implies binom(m,2)<=9D, so O<=8D. The two unit expressions using a smaller D coefficient follow for all m directly from Turán with k=3: set t=beta(m,3), so binom(m,2)−t is at most both m+2t and 3+3t. The first follows from 3t>=m(m−3)/2; for the second, binom(m+3,2)−4beta(m+3,3) differs from its value at m by 3−m. No distinct-axis count is inferred from any orthogonal-pair count.

Writing H=C028/2 for all native unoriented 028s, Hb for the true number of splittable **nonunit** such lines, c4 for total native splits, U0=sum O, T0=sum B and D0=Z1+2Z2=sum D, we get
~~~
U0 <= 14H + 5Hb + 9D0,
U0 <= 3H + 12Hb + 3T0 + 9D0,
U0 <= c4 + 9Hb + 2T0 + 8D0.
~~~
As in the [native refund proof](../2026-12-29-121-native-028-refund-prices/README.md), Hb<=6S0−E0: a signed double x of h gives a genuine native 123 Y=d_x−h with x in its six positive sites. Outside literal stations (which never take +1) the native raw 123s are genuine. The positive graph of Y has at most one edge; an adjacent positive neighbor gives the second, opposite double on h, in which case both root orientations have genuine native sources. Thus for S0 actual genuine native 123s and their E0 positive edges the single-source and double-axis counts are bounded by 6S0−2E0 and E0 respectively. It is the splittable nonunit axes that are charged; no unit cap is being imposed on a nonunit root. D0 counts both ends of a Z2 box, not two different boxes. This stock does not by itself exclude a palette.

Run `python3 -IB verify.py`; it uses only the standard library and regenerates every finite graph, signed Gram, determinant and integer tariff.
