# Physical far-negative paths at 337 have at most four sites, at all ranks when true 026 is absent

Zhang, Yongxian

Take an actual 337 with nonadjacent positive roots p,q, both common hats negative, and no positive–zero–zero triangle. In particular [these conditions always hold when actual signed-unit 026 is absent](../2026-12-20-unit-26-37-transport.md), regardless of the Seidel rank and of 121 or 228. Write Z_p and Z_q for their respective four private zero neighbors, and F for the seventeen negatives anticomplete to p,q. The two zero tetrads are disjoint. The [seven-path result](https://github.com/mxym/math/commit/bd2582a145625b8efbc4a85e554259cd6529cbce) proved that F is a forest of paths. We now show that **every component of this forest has at most four vertices**. This is not a bound of four on the number of 337s per root pair.

Each far negative has exactly two negative neighbors in the whole graph. Thus an internal site x of one of these paths uses both of them on the path. The two common neighbors of x with p must therefore be in Z_p; likewise x sees exactly two sites in Z_q. Write its two labels as the two-element subsets L_p(x) and L_q(x). On either side the labels of distinct internal sites are distinct: the two sites of a label already share the positive root and cannot share two further neighbors.

On the set of all internal sites, join a pair if the two sites are adjacent in the graph or share some common neighbor outside Z_p∪Z_q. Such a pair cannot overlap its two labels on **both** sides: adjacency allows only one common neighbor, and in the other case two additional zero neighbors would give three altogether. Hence on at least one side the two labels must be disjoint. But a two-element subset of a four-set has just one disjoint two-element subset, its complement, and the labels are distinct. The pairs disjoint on each given side form a matching. Therefore the indicated graph of internal sites is covered by **two matchings**: it has degree at most two and no odd cycle.

A path on at least five sites would contain three successive internal sites x,y,z. The pairs xy and yz are adjacent, and xz already share y, which does not lie in either zero tetrad. This is a triangle in the graph just proved two-edge-colorable, a contradiction.

For an elementary check python3 -B verify.py exhausts the two tetrads on all 14,400 ordered three-label pairs. The proof is purely combinatorial and is not based on the enumeration.
