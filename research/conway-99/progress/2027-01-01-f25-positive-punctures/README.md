# The positive-deficit stations at 25 Fano axes and 28 strong pairs

Zhang, Yongxian

Select any 25 genuine Fano axes in a putative station-rank-38 Conway graph. Assume they have 28 pairs of absolute product four. Among the 25 axes **at least 13 have strong degree three**, strengthening the earlier bound of 12. The five possible degree tables yield the following exact necessary endpoint tests. They are not realizations or exclusions of any of the five cases.

Let δ=4−k at each site for the support count k and let w count the selected axes blind there. Put L={δ>0}, X={δ odd}, and U=X union {δ=4,w=0}. The first two rows have the same population; distinguish them by w on each of the two δ=1 sites, respectively 0 and 2. For a set V of stations, n(V) means the number of selected Fano axes with every station in V bright (neither support nor blind). The counts for U are exact; n(L) is the number of strong-degree-three axes. The ordered pair in each column is the **dimension of the rational space of −4 fields vanishing on V and its ordinary determinant square class**. The Gram of any endpoint differences used there may have strictly smaller rank.

    populations (#δ1,#δ2,#δ3,#δ4)    n(U)  n(L) at least     V=U        V=L
    2,1,6,6  (w=0)                   19      13             31;2338    29;3535
    2,1,6,6  (w=2)                   17      13             31;22      29;14
    0,1,8,5                          21      16             32;109     30;6131
    0,3,8,4                          21      14             32;805     29;42
    2,2,8,4                          18      14             30;7539    28;3990

By the [five exact local degree tables](../2027-01-01-f25-strong-pairs-28/), every selected axis f of strong degree j has total deficit 6−2j on its support and blind set taken together. It therefore meets X evenly, and in at most two sites: four odd sites cost at least 1+1+3+3. Every δ=4 site of blind count zero is bright for all axes. It follows that 25−n(U) is exactly half the sum of k+w over X. The remaining nonzero deficits are even. Every axis not bright on L is either already counted outside n(U) or uses at least one of the remaining even flags. Total such flags, with multiplicity, in the five cases is 6,4,5,7,4 respectively. This proves the five lower bounds for n(L); j=3 is equivalent to being bright throughout L.

In the third row (0,1,8,5), exactly four exceptional axes meet X. Each uses two δ=3 support sites and spends its full deficit of six, so all four are strong-isolated. On the other 21 axes the only available marked incidences are three on the single δ=2 site (two supports and one blind) and two blind flags on the unique non-bright-to-all δ=4 site. Let j be the number of axes appearing in both lists, 0≤j≤2. The complete strong degree profile then is (n₀,n₁,n₂,n₃)=(4+j,2−j,3−j,16+j). No assumption about whether two further isolated axes can occur is needed.

**Induced graphs.** The upstream rows give each positive-deficit site's numbers of neighbours in each of the four positive groups, as well as its blind count. Assign a fixed index to each of these rows, enumerate every labelled simple bipartite graph with these degrees for each distinct pair of groups, and every simple graph with the stated degrees within a group. Combining independently cannot lose a valid possibility. In order the resulting exact counts are 90,90,2520,2520,2520. In each row all resulting uncoloured L-graphs have the same isomorphism type, and likewise all their restrictions to U. The degree-three trees below are described by the lengths of their three arms, counted in edges:

    row     U                           L
    1       3P3 + 4I                    3P3 + C4 + 2I
    2       4P3 + I                     3P3 + tree(1,1,3)
    3       3P3 + 3I                    3P3 + tree(1,1,2)
    4       4P3                         5P3
    5       4P3 + 2I                    4P3 + K2 + 2I

**Affine endpoint test.** Each of the two Hoffman endpoints C of an axis consists of one shore plus the blind set. Its centred indicator 1_C−2/9 is a rational −4 field. The orthogonal projector onto this 44-dimensional eigenspace is P=(27I−9A+J)/63, and the ambient form has square determinant, by the [primitive rank-7 linkage](../2026-12-20-fano-rank7-linkage.md). On V=U or L, form P_V from the induced graph. The verifier checks positivity of its leading minors, hence independence of all projected station vectors, and computes its determinant square class by exact Bareiss reduction. The ambient complement of these station vectors has dimension 44−|V| and the same square class as det(P_V), giving the table.

More directly, for **both endpoints of every one** of the n(V) axes, let B be their integral intersection matrix. Each centred endpoint equals −2/9 at every station of V. Removing their common projection onto the marked station directions gives the residual Gram

    B − τ_V J,   τ_V = 44/9 + (4/81) 1ᵀ(P_V)⁻¹1.

It is positive semidefinite, has rank at most 44−|V|, and any nonzero principal determinant of that top order has the corresponding square class in the table. The exact values of τ are:

    row      U              L
    1        1042/167       661/101
    2        557/88         27829/4232
    3        676/109        39836/6131
    4        724/115        207/32
    5        2284/359       613/95

All 50 endpoints can also be tested together **if their marked station roles are known**: subtract (44/9)J and TᵀP_L⁻¹T from their intersection Gram, where the column of T is the restriction of 1_C−2/9 to L. The same positivity, rank and maximal-minor restrictions apply without requiring every individual axis to be bright there. These are necessary conditions only.

    python3 -IBu verify.py ../2027-01-01-f25-strong-pairs-28/verify.py
