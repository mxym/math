# Trivalent zero-prism faces are separated, and every zero hexagon is its entire component

Zhang, Yongxian

On the no-raw-016/026 rank-38 face retain the [physical zero-prism graph J_b and its path/six-cycle identities](../2026-12-25-rank38-337-zero-prism-paths-cycles/README.md). A degree-three face T with neighbors U_i produces K_T=2a_T+sum a_Ui of squared norm 70, a true 337 partner x_T'=K_T−x and exactly four physical sites missing all four faces. The raw sum relation is b+b_T'=1+2N_T+sum N_Ui. In particular every site of the four faces is zero for both fields. We apply the proven two- and three-step anticompleteness and absence of four- and five-cycles. All faces considered are graph triangles; contact parameter e is zero for disjoint anticomplete, one for an intersection or one crossing edge, two or three for a crossing matching of that size.

## No adjacent trivalent faces: nine missed sites instead of four

Suppose T,S are neighboring trivalent faces with other neighbors A,B and C,D, respectively. The six faces are disjoint. Their only cross contacts are the five indicated prism matchings, because all other face pairs are at distance two or three. The two centered sums a_T+a_A+a_B and a_S+a_C+a_D have square and mutual inner product 42, hence are equal. For each of their 81 exterior sites this gives the exact contact identity

    t+a+b=s+c+d,

where lower-case letters here denote zero/one face contacts (not the 337 field). Hence outside sites missing T,S,A,B automatically miss C,D as well.

Exactly 27 exterior sites meet either one specified center (36 private neighbors minus nine on the three named neighbors). Three meet both centers, namely their rung caps, and none of these touches any leaf since the local neighborhood is a matching. Thus 30 exterior sites miss both T and S. Of the 24 sites touching S but not T, six are the caps of S–C or S–D, and each sees both A and B by the identity; the other 18 see exactly one of A,B. The same holds with the sides exchanged. A has 33 exterior contacts. Exactly 15 of them also see S (18 common exterior contacts between A and S minus the three on T); exactly three also see T (the caps of A–T); none sees both centers. Thus precisely 15 of the 30 sites missing both centers touch A, and likewise for B. Faces A,B have 18 common contacts, three in T, six more at the S–C/D caps and no further among sites seeing either center. Nine of the 30 therefore see both A,B. It follows that 30−15−15+9=9 of the 30 see neither. This contradicts the four-root count for the T star.

## No trivalent centers at distance two

Now suppose T–U–S is a path with both ends trivalent, the two other neighbors of T being A,B and those of S being C,D. All these faces are distinct by the small-cycle exclusion. All known cross contacts form the six prism edges of this tree. The only unknown physical pairs are the four between A,B and C,D, at distance four. Each has parameter ≤2, since a prism here makes a five-cycle. Let E be their sum. Then

    K_T·K_S=112−7E,      (K_T−K_S)²=14(E−6).

The undifferenced axes are native folded charged fields, so a nonzero difference is native neutral of squared norm ≥28. Thus E=6 or 8. At E=8 all four pairs are disjoint with parameter two. At E=6 the two star axes are equal, their partners are identical and each of the four outer leaves is zero in both. Taking products of the common axis with each leaf gives row and column sums three in the 2×2 contact matrix; thus each row and column contains one 1 and one 2. Every parameter-one pair here is **disjoint**. Indeed if A shares a site with C, the other two sites of A already touch C and are outside S,U,C,D (the distance rules exclude S,U, and D has parameter two to A). On each such site b=b'_S=0 gives exactly one contact to C,D by the S-star formula; thus neither can see D. Their shared site in C also misses D since C,D are anticomplete. This contradicts the two A–D cross edges. The other rows are identical. Consequently in both cases the seven triangles form a disjoint 21-site core.

For each exterior site write t,s,u,a,b,c,d for its contact bits and z for its value in the original 337. Its values in the two star partners are

    z_T=1−2t−u−a−b−z,       z_S=1−2s−u−c−d−z.

All three values belong to {−1,0,1}. Every root of z misses all seven faces by zero-prism cleanliness. A root of z_T misses T,U,A,B, and one of z_S misses S,U,C,D. If a site contacts both faces of a named prism then it is the cap of their matching rung, hence z=−1. No site contacts three consecutive faces of the tree since its link is a matching. These necessary conditions suffice for the following exact site inequality:

    2[z=−1]+[z_T=−1]+[z_S=−1] ≥ 2ts + t(c+d) + s(a+b) + u(a+b+c+d).

The accompanying checker exhausts all 128 masks × three values, retaining 66 after the displayed conditions, and verifies the integer inequality on each. This is not an assumption of realizability or a floating-point cut.

Sum the row over exterior sites. Its left side is at most 2·35+35+35=140 since these are actual 337s. Of the 18 common contacts to T,S, three are in U; ts therefore sums to 15. For T opposite C or D the total is 18 minus the leaf cross edges ending in that face, since exactly these occur at a site on A or B (each such site can see a given opposite face at most once). Summing t(c+d)+s(a+b) gives 72−2E. Finally each of the four pairs U versus A,B,C,D has exactly three of its 18 contacts inside the core, on its intervening center. The right side is therefore

    2·15+(72−2E)+4·15=162−2E ∈ {150,146}.

Both exceed 140. There are no two degree-three centers at distance one or two, irrespective of the original field's negative-triangle count.

## Each six-cycle is an isolated component

For a six-cycle use the opposite-face notation T_i,U_i and the common physical difference h=a_Ti−a_Ui. If an exterior J_b-face P attaches to T_1, it has paths of length at most three to T_2,T_3 and U_2,U_3 and is disjoint anticomplete to all four by the path theorem (any shorter prism adjacency would also produce a cycle of length ≤5). Then a_P·h=0 by using i=2. Since a_P·a_T1=−14, it follows a_P·a_U1=−14 as well. P makes a prism with both opposite faces, closing a five-cycle, impossible. Thus the six faces have degree exactly two and no further incidence. This immediately excludes the theta graph of three length-three zero-prism paths between the same two faces, not only in a triangle-free 337.

Let D_b count trivalent faces, H_b count unoriented six-cycles, and f_b count all far all-zero faces. Distinct closed radius-one neighborhoods around trivalent centers are disjoint, and each such neighborhood is disjoint from every six-cycle. Thus

    4D_b+6H_b ≤ f_b,       4 sum D_b+6(S3+2S4) ≤ sum f_b ≤ 31B−sum t_b.

In particular, for a fixed splitting of a native 381 there are at most floor(31/4)=7 possible centers at either endpoint. These are the *same* centers at the two endpoints: all four faces of a star are zero in both, and degree ≤3 prevents another prism neighbor. Since each actual native 381 allows at most three genuine splits (one without Fanos), the entire oriented actual degree-three population is ≤42 times the actual native charged 381 stock (≤14 times without Fanos). This is an inverse bound with no assumption that splitting fixes the star center.

There is a distinct low-t pricing consequence: if the distinguished sixth field w has t_w=0 then none of its three folded sums with c_i can be a literal triangle mark, since that would make the triangle negative in w. Its axis is therefore a single-star component with **three** nonliteral payments, not a double-star or a two-payment single-star. Counting actual splits with prism pairs as in the [four-shape inverse](../2026-12-25-rank38-native337-active-axis-components/README.md) gives

    2S3+S4+sum_(t_b=0) H_b ≤ sum_(nonliteral g) binom(p_g,2) q_g.

The low-t term is not a compulsory positive count: an individual field can still have no zero cycles or even no zero prisms. This package neither discards nor excludes the entire triangle-free population. Replay: `python -I verify.py`.

