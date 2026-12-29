# The complete ten-tip Hoffman exterior atlas and its simultaneous field test

Zhang, Yongxian

Let C be any maximum independent set of size 22 in a hypothetical SRG(99,14,1,2), and q any vertex outside it. In the exterior Hoffman frame the ten exterior neighbors of q always span exactly **ten** real dimensions. Their residual complement has dimension twelve. Of 3,417 orbits of candidate C placements one is impossible already by an exact exterior nullvector test; the other 3,416 are not claimed realizable. We also give exact mixed Gram tests for several fields at once, and an application to the complementary 121 on an occupied edge. The real assertions do not require finite rank 38.

## The entire 33-vertex plate

The neighborhood of q consists of seven matched pairs. Every far vertex is labelled by its two nonmatched q-neighbors: conversely each such pair identifies one far vertex by mu=2, and all 84 labels occur. Each exterior vertex has four C-neighbors. Thus C contains one tip from each of four different matched pairs. Calling their mates S (four tips) and the remaining six tips T, every further point of C is a far label with both tips in S+T, since C is independent. The 18 labels are the edges of a simple graph R on those ten tips. A tip of S already sees its mate in C so has degree 3 in R; each T-tip has degree 4. Its mate is prohibited as a label. Conversely this describes a **superset** of physical C placements and determines C and all adjacencies among C, q, and the ten exterior tips. The 66 remaining exterior points have fixed tip-pair labels, not fixed C-incidences.

The exhaustive generator exposes the upper triangle of R, enforces the required row degrees, and removes only relabelings by the full stabilizer of the four marked tips, of order 4!·3!·2³=1152. Orbit partition and exact ranks are rebuilt from zero. The 3,386,147 labelled graphs give 3,417 orbits.

Use the [exterior tight frame](../2026-12-30-hoffman-exterior-tight-frame/README.md) L=9I−3D−BᵀB+J=21P (B the C-by-exterior incidence, D the exterior adjacency, P the orthogonal projector of rank 22). For the ten tips the diagonal is 6 and the offdiagonal is 1−R_ij−3M_ij, M marking the three free mate edges: the only possible common C neighbor is the far C label of the pair. Thus G=5I+J−R−3M. Exact positive-pivot elimination leaves 3,416 positive definite orbits and a single rank-nine orbit R=K4 on S plus K6 minus the matching on T. Its vector v=(1 on S, −1 on T) is in the kernel. Since L is PSD, its extension by zeros is in the kernel of L. Choose the exterior far label x of a marked C-tip and a T-tip. The sum of v is −2, its sum over the neighbors of x among the ten tips is −1, and its B-cross term at x is 1+2(a−b), where a+b=3: x sees one marked C-tip (contributing via its unique S mate), and the other three C neighbors are far C labels with both ends in S or both in T. Thus v·L[ten,x]=−2+3−(1+2(a−b)) cannot vanish. This excludes the exceptional orbit. The central q vector adds no real rank: (4e_q+sum of its ten exterior neighbors) is orthogonal to the exterior −4 eigenspace.

## One exterior projection for all fields at once

For a charge-a integral field Y write AY=−4Y−2a·1, sum Y=−11a; let c=Y restricted to C, s=sum c, alpha=(3a−s)/7. Define outside C

    U_Y = 3Y_ext + Bᵀc + alpha·1.

Then B U_Y=0, D U_Y=−4U_Y by the displayed charge equations, BBᵀ=12I+2J and BD=2J−B. It is an integral neutral field extended by zero on C whenever alpha is integral. For two such fields (including rational alpha for the real formula),

    U_Y · U_Z = 9(Y·Z−2ab) − 21(c_Y·c_Z−alpha_Y alpha_Z).

This follows by expanding, using B Y_ext=−4c−2a·1, sum Y_ext=−11a−s and B1=14·1. Equivalently U is three times the exterior projection of the centered field. A station column d_x=3e_x−A_x gives U=L_x for exterior x and zero for x in C. For a family U let H be its Gram given by the formula, U_I its values on **the same** exterior sites I. The single block matrix [L_I, U_I; U_Iᵀ,H/21] is PSD of rank at most 22, being a Gram of sqrt(21)P e_x and U/sqrt(21). All fields must use the same B column at a given x. It is not valid to choose C-neighbors separately for different fields.

A genuine 121 of C-sum −4 has k positive and k+4 negative in C. Its residual norm is 108−42k, so k≤2; k=2 gives integral neutral norm24 and hence a genuine 024 (a double translated by its station gives charge one norm ≤19, below 21). In the absence of genuine 024 this implies k≤1. For an occupied exterior-exterior edge apply to **both** reflected 121s when each has C-sum −4. A high 121 with precisely three positives and no negatives in C has norm108 for U. A genuine 018 balanced on C with three points of each sign has residual norm36; no unit assertion is required here.

## Joint residual test at seven

At K-rank38 and native C, in the [exterior tight frame](../2026-12-30-hoffman-exterior-tight-frame/README.md) the primitive lattice E_C has rank22 and 16 Smith invariants divisible by 7. Its pairing radical in E_C/7 is therefore dimension16, precisely im(L mod7) since Lw=21w for w in E_C and rank L=16. The primitive reduction is injective in the 77 coordinate residues. For integral U columns the rank of H modulo seven is at most six. In addition,

    rank over F7 of [ L_I   U_I ] ≤ 22 .
                    [  0     H  ]

Indeed consider the unrestricted block on all exterior coordinates. All site columns land in rad(E_C)⊕0. Modulo that 16-dimensional space, the U column maps depend only on its class modulo the radical: radical combinations have H column zero and exterior vector in im L. There are at most six further dimensions. Restrict the exterior rows and site columns to I. This is not the assertion that all U columns individually lie in im L. If G is nondegenerate over F7, the residual site form after eliminating the ten tips has ambient dimension 6, discriminant the nonsquare ambient class divided by det G. If G degenerates, use the full rank test, not an inverse of G. The exact surviving plate types (rank, discriminant of nondegenerate part; multiplicity) are 8: 23 nonsquare,2 square; 9: 240 nonsquare,279 square; 10: 1076 nonsquare,1796 square. The full log includes the excluded rank-nine real orbit in its finite statistics.

Run `python3 -IB verify.py` (C++17 compiler; temporary build only). The verifier checks all orbits, finite symmetric pivots, exact rational real pivots and the norm-polynomial identity. This is a necessary atlas and simultaneous constraint for further outer-site search, not an elimination of the full J=1 case.
