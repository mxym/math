# Every exchange at most twelve has a shared private zero

Zhang, Yongxian

Take two actual co-positive 337s with the two common neighbors of p,q negative in both. No rank, negative-triangle, or marking absence is imposed. If r≤12, the two fields have at least one shared zero in the two private 12-site decks.

Suppose A=0, i.e. there is no shared private zero. Both roots have twelve private neighbors, eight negative in either field. Thus the common private negative set W has size eight, the singly negative private set J has size sixteen, and the common far negative set T has size 25−r. The common root-neighbor set C has size two. Each member of C has one private mate in each deck, the unique triangle cap on its edge to each root, and no other private neighbor. A private site has one common neighbor with its own root and two with the other. Subtracting twice its number of neighbors in C shows that it has three neighbors in the private union except for those four special mates, which have one. The sum G=b+b′−D_p−D_q of charge four is nonpositive, with −2 on T and −1 on the roots, W, and the singly negative far sites. Its adjacency row at each double is zero, so T is independent and has no edge to a simple negative. In the old negative shore, each site of J has three negative neighbors. Write m for the equal numbers of internal edges in the two exclusive shores, c_W and c_T for the C-to-W and C-to-T edge counts, and e_W for the edge count within W. Let m_Y, m_M and m_F count the total 2m exclusive own-shore edges with two, one, or zero private endpoints. The J rows in the two fields give
```
48=(4|T|−2c_T)+(24−2c_W−2e_W)+(4−c_W)+2m_Y+m_M.
```
Indeed, the first term is from the two old rows at each shared far site (two negative neighbors per old row); T cannot meet any common negative except C. The second term is the number of edges from W to J inside the private union: its eight W sites give total private degree 24 minus two per special mate in W, and each internal W edge then removes two incidences. The third term counts contacts from C to J. The last two terms count marked own-shore incidences at private endpoints. By subtracting old degrees on either exclusive shore from the 45 old negative edges, the common negative graph C∪W∪T has e_W+c_W+c_T=37−2r+m edges: each private exclusive set has eight old negative-degree-three sites, the remaining exclusive sites have old negative-degree two. Substituting this and |T|=25−r gives c_W=6+m_Y−m_F≤4. Hence m≥1, with no triangle assumptions in this identity. At r=7,8,9 this is impossible by the unconditional independent-sign-shore theorems for neutral norms 14,16,18, respectively (see [short-support packing](../short-support-packing/README.md) and the [rank-free Fano support note](2026-12-20-rank-free-m9.md)).

For S,R of size r, let h be the exterior height toward either shore, and U the sum over S∪R of binom(d_x,2), with d_x the degree in its own shore. Each sign site has 4+d_x cross-sign neighbors. Put C(h,2)=h(h−1)/2. Counting edges and pair witnesses on one sign shore gives
```
Σ h=10r−4m,
Σ C(h,2)=r(r−7)−9m−U,
Σ (h−1)(h−2)/2=r²−19r+99−5m−U .
```
The exterior includes p,q, each height four when A=0 (each private deck has two disjoint four-site omission sets, leaving four exclusive negatives for either sign). They use six units of the last sum. At r10 and m≥1 it is at most four, a contradiction.

At r11 the last sum is at most six, hence m=1, U=0, and all exterior sites other than p,q have height one or two. Moreover m_F≥m_Y+2 forces both exclusive own-shore edges to be far. At p, summing d_S on its 14 neighbors gives 2r−4=18, because p has four neighbors in S and each nonadjacent S site gives two common-neighbor witnesses. Its four R neighbors already contribute sixteen (own near degree zero), and its four S neighbors contribute zero. The six other neighbors (the four common private negatives and two members of C) all have exterior height at least one, contradiction.

At r12 use the full triangle-independent exact certificate in the [rank-free r=12 exhaustion](2026-12-21-r12-A0-any-triangles/README.md). All r below seven are forbidden by the neutral minimum. This closes A=0 for the full range; it does not exclude any short distance with positive private-zero overlap.