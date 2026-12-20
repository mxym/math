# No four quadruples of weight 32 share one image

Zhang, Yongxian.

This is a hand proof, not a search. In conjunction with the previous weight-34 and weight-36 exclusions it gives a maximum fiber size of three for the map Y ↦ Q 1_Y (modulo 2) on *all* four-subsets of any SRG(99,14,1,2), Q=27I−9A+J. The Y need not be far sites of a chosen triangle. A larger fiber would in particular contain four groups. Applied to the earlier t=7 H+B count of at least 1,330 four-subsets mapping to the old span, it requires at least 444 distinct old-span images; there is no proved matching upper bound and this is not an exclusion of rank 38.

## 1. The two possible edge counts

Suppose the four groups Y_i have common image of weight 32. By the multiplicity lemma they are disjoint 4-sets with a=0. Each induces two disjoint edges and there are no cross edges. Their union Y has order 16. Outside it are 32 transversals T (one neighbor per group), four private classes P_i of ten (two neighbors in Y_i and none in the others), and eleven untouched sites U. Let e=e(U). We set d_U(x)=|N(x)∩U|, for x in any class.

For x∈U, applying A²=12I−A+2J to each group gives |N(x)∩T|+2|N(x)∩P_i|=8. Thus the four private counts agree, at p, and d_U(x)=6−2p, |N(x)∩T|=2+d_U(x). For x∈P_i the two-step sums to the four groups are 6 for its own, 8 for each other. Its two old Y_i neighbors contribute two paths back into Y_i (their matching edges). Hence its private degrees are p−2 into P_i and p into each other P_j, its transversal degree is 8−2p, and d_U(x)=6−2p with p∈{2,3}. In particular a private point has U-degree two or zero. Counting U–P_i gives 33−e edges; the internal degree of a private point is zero exactly when its U-degree is two and otherwise is one. Thus e(P_i)=(e−13)/4. Because Q is positive semidefinite over the reals, eliminate the Y block from Q on Y∪U. The Y block is invertible and its constant eigenvalue is 34; the cross block is J. The remaining block is 27I−9A_U+(1−16/34)J. Its constant test gives 2e≤33+121/17. Hence e=13 or 17.

For t∈T, its one Y_i neighbor contributes one two-step path back into Y_i. The other groups contribute none. Since the two-step sum to Y_i is 7, its private degrees are equal, say p, and d_T(t)=6−2p, d_U(t)=4−2p∈{0,2,4}. Let n_j count the U points of internal U-degree j and h count the T points with U-degree four. The total T–U incidence is 22+2e (from the U side), and the total P–U incidence is 132−4e. On T the sum of d_U² is twice its degree sum plus 8h. On P it is just twice its degree sum; on U it is twice its degree sum plus 8n_4+24n_6. Hence the sum over all vertices is 308+8(h+n_4+3n_6). Its value from A² applied to 1_U is 374−2e. This proves h+n_4+3n_6=(33−e)/4. For e=17 this is at most 4 while 34=22−2n_0+2n_4+4n_6 would require n_4+2n_6≥6. This eliminates 17. Hence **e=13, each P_i is independent, and every private vertex has U-degree two**.

## 2. Exactly three exceptional transversals

Write T_j={t∈T:d_U(t)=j}. Thus |T_4|=h, |T_0|=8+h (use 48 T–U incidences), and h=3−n_0−n_6 by the preceding equations. For each t with k=d_U(t), the two-step sum to U is 22−k. Subtract paths through U and through the 4p private neighbors (each contributes 2), while Y cannot contribute. The result is
$$
\sum_{t'\sim t,\ t'\in T}d_U(t')=6+3k-\sum_{u\sim t,\ u\in U}d_U(u),\qquad d_T(t)=2+k.
$$
Here and below the degree of a vertex of U is its internal U-degree.

Every T_0 site has exactly two transversal neighbors; their weights must sum to six. So it has one T_4 and one T_2 neighbor. There are 8+h such edges from T_0 to T_4, leaving exactly 5h−8 incidences from T_4 to *nonzero-weight* transversal neighbors. This already rules out h=0 or 1. If h=2 there are just two of these incidences in total, of aggregate weight at most eight. Also n_0+n_6=1. If n_6=1, then n_4=0 and even the four largest U degrees sum to at most 12. Each of the two T_4 sites therefore requires transversal neighbor weight at least six, impossible. If n_0=1, then n_4=3. The four largest U degrees sum to 14, so each T_4 requires at least four, hence exactly four. Both four-element U footprints must include all three degree-four vertices, giving two vertices three common neighbors. This eliminates h=2.

Thus h=3, with two U points of degree four, the others of degree two. For t∈T_4 let r_t be the number of these two high sites in its four-site U footprint. Its transversal neighbor weight must be 10−2r_t. Among the seven remaining nonzero-weight incidences across the three T_4 sites, twice the number α of internal T_4 edges carry weight four (the rest weight two). It follows that Σr_t=8−2α. The case α=0 is impossible. If α=1 then all three r's are two, so an adjacent pair has two common high sites. If α=3 the three sites form a triangle; each adjacent pair already has its unique common neighbor in that triangle, so their three four-element U footprints would be pairwise disjoint in U of size eleven. Thus α=2 and they form a path.

Write M for the physical middle vertex of this path and temporarily also use its letter for its U footprint; use L,R for the endpoint vertices and their footprints. For each T_4 point its number of T_2 neighbors equals 5−r_t−2d_{T_4}(t). In particular r_M≤1. If r_M=0 then the endpoints both see the two high points; they already share the middle point, giving three common neighbors. Thus r_M=1, and endpoint r's are two and one. Let L be the endpoint seeing both high sites A,B, naming the one seen by M as A. The single high site incident to R must be B, since otherwise the edge A–M has two common neighbors L,R. The middle vertex has no T_2 neighbors and its other four transversal neighbors lie in T_0.

## 3. The last footprints

The middle vertex has no private neighbors. Therefore, for every u∈U, the two-step count from M to u gives the following ordinary integer vector equality on the eleven points:
$$
\mathbf 1_L+\mathbf 1_R=2\mathbf1-(A_U+I)\mathbf 1_M.
$$
Only L,R among M's transversal neighbors see U. All four Y neighbors of M are independent, and cannot neighbor U. They must therefore use four distinct partners among its six transversal neighbors in the matching induced by N(M). At most two of those transversal neighbors remain available to pair the four U neighbors. Consequently M's U footprint must have an internal edge. The common site A of L and M has no neighbors within either footprint: the physical edge A–M already has L as its unique common neighbor, and the edge A–L already has M. The U footprint of M itself induces a matching, hence has exactly one edge xy. Write its two unmatched sites as A,m. The middle vector equality says that m belongs to exactly one of L,R and neither x nor y belongs to either. Since L and M already have A in common, m belongs to R. Also L and R already share both the physical middle and B. In particular the three footprints have the exact form
$$
M=\{A,m,x,y\},\quad L=\{A,B,l_1,l_2\},\quad R=\{m,B,r_1,r_2\}.
$$
There are precisely two unused U sites o_1,o_2. The high site A has four U neighbors, none in the seven-site union M∪L, hence they are exactly r_1,r_2,o_1,o_2. The high B has no neighbor in M's footprint: as a physical pair, B and M already share L and R. Each o_j has two neighbors in M's footprint by the middle vector equality, and these exhaust its U-degree of two. Therefore B cannot neighbor either o_j. Its four U neighbors must now be exactly l_1,l_2,r_1,r_2. But B and the physical L are adjacent and share both l_1 and l_2. This violates λ=1 and ends the proof.

The earlier 11-site enumerations were discovery aids and are not hypotheses or dependencies of this proof.
