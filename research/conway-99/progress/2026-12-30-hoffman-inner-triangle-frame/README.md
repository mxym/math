# The thirteen-dimensional Hoffman inner link and occupied triangles

Zhang, Yongxian

Let C be a physical 22-coclique of an SRG(99,14,1,2), and p any point of C. Its fourteen external neighbors **always span thirteen dimensions** in the real exterior Hoffman frame. This is independent of the rank, nativity and short-marker assumptions. In the [native nonempty shelf](../2026-12-30-first-native-hoffman-dichotomy/) there are at least **three** such inner centers where at least fourteen of the 21 triangle edges incident to, or opposite, that center are occupied by 121. At each, the projected residual Gram of that many actual fields has rank at most nine. This is a necessary simultaneous test, not an exclusion of any of those centers.

## The physical inner link

Use the [exterior frame](../2026-12-30-hoffman-exterior-tight-frame/) L=9I−3D−BᵀB+J, L²=21L, where B records the four C-neighbors of each exterior site, D its exterior adjacency. On the fourteen tips of p the induced graph is a perfect matching M. Each vertex outside p and its tips has as label the pair of its two tip neighbors. These labels are exactly the 84 nonmate pairs, once each: a matched pair already has its one common neighbor p, while a nonmate pair has a unique other common neighbor. All other 21 points of C are among those labels. Their pairs form the edges of a simple cubic graph R on the tips, disjoint from M, because every tip sees p and three other C-points. The B-blocks of two different tips share p and in addition the corresponding edge label if and only if it is in R. Hence the tip submatrix of L is the weighted graph Laplacian
~~~
G=6I−A(R)−3A(M).
~~~
If R and M together were disconnected, take a proper component X. It comprises whole mate pairs, so |X| is even. Its indicator lies in the kernel of G, and extending it by zeros gives a kernel vector of L by positive semidefiniteness. Choose one tip on each side. They are nonmates and their far label x lies outside C (the pair is not an R edge). The site x has just one tip neighbor in X. It does not neighbor p, and every other C-site contributes either twice or zero to its block's intersections with the B-blocks of X: those C-sites are the inner R-edge labels of the components. Consequently
~~~
Σ_{t∈X} L_{xt} = |X|−3−2 | B_x ∩ E(R[X]) |,
~~~
an odd nonzero integer, a contradiction. Therefore G has rank thirteen, its unique real kernel is constant, and any thirteen of the tips are independent.

## Simultaneous exact nine-dimensional test

Retain thirteen tips I; let τ=det G[I]>0 (also the weighted spanning-tree count). For any list of genuine fields for which the [integral exterior projections](../2026-12-30-hoffman-exterior-star-atlas/) U are defined, put H_ij=U_i·U_j, V_ti=U_i(t). For charge-a fields these entries are obtained from U=3Y_ext+Bᵀc+α1, with c=Y|C, α=(3a−Σc)/7. Then
~~~
K = τH −21 V_Iᵀ adj(G[I]) V_I
~~~
is integral, positive semidefinite, and has real rank at most nine. Indeed it is τ times the Gram after orthogonal projection off the thirteen column vectors L_t, whose Gram is 21G[I] and whose mixed products are 21V_I. In particular all 10-by-10 minors vanish.

If rank-seven is 38 and C is native, denote the ternary block defect by h. Every principal nine-field minor, **including when it vanishes**, satisfies
~~~
det K[S] = 3^(8−2h) · 7³ · τ⁸ · n²,      n an integer.
~~~
Here rank-seven means rank over F7 of the standard station matrix 27I+J−9A. Indeed the Gram of the thirteen tips and the nine U in the primitive exterior integer eigenspace has determinant 21^13 det(K[S])/τ^8. It is the determinant of the ambient rank-22 lattice times a square of an integral coordinate determinant, allowing dependent columns. The ambient determinant is 3^(21−2h)7^16 by the [ternary theorem](../2026-12-30-hoffman-ternary-design/). In the nonempty native shelf [h≤1](../2026-12-30-hoffman-high-121-triple/); hence dividing by 3⁶ 7³ τ⁸ gives a nonnegative integral square without first choosing h. No hypothesis that the fields are independent is made.

## Triangle receipt

Now impose rank 38, at least one genuine 018, no ordinary 016 and no genuine 020/024/026/226, and a native C. The native dichotomy gives g≥1076 positive-charge 121 fields, two per occupied edge. There are 231 edge-disjoint actual triangles, of which 154 have a C vertex (seven per p) and 77 are entirely exterior. Write h_p for the occupied crossing edges at p, t_p for the occupied opposite edges in its seven triangles. Each edge in a triangle meeting C is counted just once in Σ(h_p+t_p). Thus Σ(h_p+t_p)≥538−3·77=307. Each p carries at most 21. If at most two centers carried fourteen or more, the sum would be at most 2·21+20·13=302. Each of these at least three centers furnishes fourteen actual field columns as above, one on each occupied edge (the reflection is not a second independent direction). For a crossing take the high field; for an opposite edge either low field. The residual rank bound applies even if some columns coincide or vanish after projection.

At least 76 actual triangles have all three edges occupied: triangles which are not full carry at most two edges. More sharply, let b be the number of full triangles containing a C point, and a_T the occupancy of T. Then
~~~
Σ_{T entirely exterior}(3−a_T) + Σ_{T meeting C} max(0,2−a_T)
  = 539+b−g/2 ≤ b+1.
~~~
For example, *if* b=0, at least 76 of 77 exterior triangles are full, at least 153 of the 154 C triangles have exactly two occupied sides, and g≤1078. This condition has not been proved. Different upper bounds at different triangles are not assumed jointly sharp.

Run python3 -IB verify.py. Its examples check the Laplacian normalization, parity, exact scaled Schur determinant and the integer ledgers, not existence of any candidate graph.
