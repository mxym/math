# A physical 444 and an eight-root set have at most one partner in the double-support inverse

Zhang, Yongxian

Let K be the number of unordered 444 pairs at intersection 26 that realize **two distinct double unsigned exchange-25 supports**. Such a pair supplies one eligible eight-set H (union of its two independent four-root groups), unique by the [42-point inverse](https://github.com/mxym/math/commit/14617c4a8cd1f318f7f4f37e18d1f6b9ad3adf4a). For a fixed eligible H and one actual 444 set Q, there is at most **one** possible partner Q', not three. This is rank-free and imposes no absent markers. It is not uniqueness of Q for an unmarked H, nor does it count different signings of either moving support.

H has four matching edges. Every point outside H meets zero or exactly two H sites; each matched pair has one private cap and each nonmatched pair has two private common neighbors. The two four-root sets S,S' are complementary transversals of the matching and the edges switch the sign of Q−Q'. Thus each edge i has one endpoint W_i in Q and one M_i not in Q. There are three possible unordered splits of the indices into two pairs: if i,j are together in the split, W_i,W_j are the positive roots attached to Q in one of the two records, and M_i,M_j are the positive roots attached to Q' in the other. Before the split is chosen there is no designated ordering of the four edges.

For i<j let a_ij (respectively b_ij) count the common neighbors of W_i,W_j (respectively M_i,M_j) belonging to Q; each lies between zero and two. Let A,B be their respective sums, C the number of edge caps in Q and D the number of Q sites neighboring W_i and M_j for i unequal j. All these bins consist of distinct physical sites. Counting Q neighbors of the four W roots and four M roots, and using AQ=8·1−4Q, gives

    16 = C + 2A + D,       32 = 4 + C + 2B + D,       B−A=6.

The extra four arise because the mate W_i of M_i belongs to Q. This last identity holds for **any** actual Q transversal of eligible H.

At the common hats of an exchange-25 positive pair P, its actual 444 field Q_P=D1_P−b−b' is zero: the common-neighbor values are −2 for D1_P and −1 for both 337 endpoints. This is the established [exchange-25 flag](https://github.com/mxym/math/commit/4b1f979ce36bea1038c8a752f8a3e2d20eead2fc). Consequently a_ij=0 for both pairs of the selected index matching. At the two hats of M_i,M_j of either selected pair Q' is likewise zero. Each of these points has either both its H-neighbors in S or both in its complement. It is therefore outside the difference G=Q xor Q'=(I+A)1_S mod 2, so its Q value equals its Q' value. This proves b_ij=0 on both selected pairs as well.

Two different perfect matchings of the four indices use four different pairs in total. If two splits worked, four b bins would vanish; the remaining two each hold at most two, so B≤4, contradicting B=A+6≥6. Once the split is fixed, Q'=Q xor G is forced. Hence the possible partner relation at this H is a matching on the actual 444 sets. An eligible endpoint must satisfy 0≤A≤2 and 6≤B≤8. At the opposite endpoint, W and M reverse, while each of the four unselected same-sign bins is flipped (its two roots sit on opposite sides of S). It follows that A'=8−B=2−A: endpoint costs 0 and 2 are paired, while 1 pairs only to 1.

In particular if n_j counts actual transversal flags (Q,H) with A=j and with one index matching on which **both** corresponding a and b bins vanish, then

    K ≤ min(n_0,n_2) + floor(n_1/2).

These definitions count necessary flags, not presumed realizations. Since an endpoint can appear at most once per H, the factor three is removed from the earlier prices. Let U be the actual native 028 line count, J the count of actual (Q,H) transversal flags, V the recognized (Q,236) flags (one Q endpoint on each recovered H-edge), and rho(Q,d) the isolated-edge crossing allowance of the [native 236/460 and orthogonal price](https://github.com/mxym/math/commit/da4f7c599ca58e45f3a2171392444becd3d64535). Each transversal flag gives four distinct recognized 236 flags (each recovers its H), and three distinct orthogonal 028 flags when annotated with H. Therefore

    2K ≤ J = V/4,           6K ≤ sum_(actual Q,d; Q·d=0) rho(Q,d),
    K ≤ floor(G_444/2) · floor(2U/3).

Any of these upper bounds on K can be used in the total number of double unsigned supports ≤H_22+H_26+K, where H_j are actual unordered 444 pairs at intersection j. None supplies a numerical bound on the 444 pair inventory by itself.

Run python3 -B verify.py for the integer bin screen, cost reversal, and all three matchings.
