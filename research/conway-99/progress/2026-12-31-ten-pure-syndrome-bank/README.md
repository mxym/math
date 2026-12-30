# Four pure half stars cannot share one syndrome; a sharper genuine 363 invoice for two-cross words

Zhang, Yongxian

Both statements are rank-free. A *pure half star* is a hub and four neighbors with no edges between the four arms. Any binary adjacency syndrome A1_C (mod 2) is attained by at most three pure half stars. Consequently one pure half star can extend to at most two distinct four-cross twelve-edge ten-words. Three stars are **not** ruled out. Separately, in the two-positive, two-cross twelve-edge ten-word layer of the actual four-226 square construction, a fixed genuine 363 field with a matching positive shore pays at most two different W when there are two positive edges, and at most one W when there are three. These bounds concern signed fields W, not their possibly numerous marked-square sources.

### Four pure half stars: a five-class exact moment contradiction

Suppose four distinct pure stars share their binary syndrome (if there are more, choose four). They are pairwise disjoint: intersection of size at least two leaves a nonzero word of size at most six, whereas size at least eight is necessary. In an intersection of size one the difference must be an independent octad. If the common point is not the hub of both stars, an edge remains on at least one side. If it is the common hub, its link is 7K2 and cannot contain an independent eight-set. Each disjoint pair is therefore a binary ten-word with two degree-at-least-four vertices. The [ten-word census](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa) forces both to be exactly four-valent hubs and all eight arms to form a matching, necessarily four-cross. Every exterior station sees at most two vertices of that pair.

Let S be the **support** of the common binary syndrome, and D_i the ten sites outside star C_i with two C_i-neighbors. They correspond bijectively to the ten pairs of C_i-vertices: a hub and an arm have a unique exterior triangle partner, while two arms already share the hub and need one further common neighbor. No exterior site of the star can see three of its vertices (for a site on the other star this follows directly from the matching; elsewhere use their ten-word). Within a pure star the hub has four neighbors and every arm one. Thus, as ordinary integer vectors,
```
A1_Ci=1_S+2·1_Di+4·1_hi,             |S|=70−20−4=46 .
```
Every D_i site misses all three other stars by the exterior two-hit cap; all D_i are pairwise disjoint and miss the named stars as sets. The hubs lie outside S and the arms lie in S. Partition all 99 sites into H (4 hubs), A0 (16 arms), D (the 40 two-hits), E (the 30 other members of S), Z (the 9 remaining vertices). Every E site sees exactly one vertex from each of the four stars, while Z sees none. These classes and the following calculation require no assumption on the cycle structure of the three other matchings seen by a given star.

Write d_T for a station's number of neighbors in T. At every station x apply A again:
```
d_S+2d_Di+4[x~h_i]=12[x in C_i]−d_Ci+10.
```
A hub sees its four arms, exactly four D_i (its hub–arm tags), and no other star's D. Thus its five neighbor counts are (0,4,4,6,0), in the order H,A0,D,E,Z. Each arm sees its own hub, one arm on each other star, and exactly four same-star D_i, hence (1,3,4,6,0).

For x in D_i write u=[x~h_i] and f=d_Di. In every other D_j the above equation gives f+1+2u neighbors. Its total d_S is 8−2f−4u. Its five counts are therefore
```
(u, 2−u, 4f+3(1+2u), 6−3u−2f, 3−3u−2f).
```
For x in E write r=d_H and s=(9−d_S)/2, an integer because the equation at any star gives d_Di=s−2[x~h_i]. Thus 0≤s≤4, and r>0 implies s≥2. Its five counts are (r,4−r,4s−2r,5+r−2s,5+r−2s). For x in Z there is a single integer s=d_Di common to all four stars, giving (0,0,4s,10−2s,4−2s). Discarding negative entries leaves just 21 necessary station profiles, including the hub and arm profiles. Some profiles need not occur.

Set n=(4,16,40,30,9). For a station of class t and profile d form its column
1. the five class indicators;
2. [t=i]d_j−[t=j]d_i in increasing i and then j<i (10 entries);
3. d_i d_j+[t=i]d_j in lexicographic order i≤j (15 entries).

The sum of all columns is n, then ten zeros, then 2 n_i n_j+12[i=j]n_i. The middle identities express undirected edge symmetry, and the last are precisely A²+A=12I+2J evaluated on the two class indicators. The single displayed integer vector in verify.py has nonnegative inner product with all 21 columns and product **−34,200** with this obligatory sum. This contradiction proves the claim for four, and hence every common-syndrome class has size at most three.

### Two-cross layer: charge-three matching bank

Use the [actual two-positive four-field transfer](https://github.com/mxym/math/commit/805191e54f34e3cf8706e13cf239189c7d6ec44b) with no pole, twelve edges and two crossing arm matching edges. In the notation there, Y=(D_O−W)/2 is genuine 363 and its unmarked positive edges form (2+j)K2, where j counts positive hubs and is zero or one. A positive edge with zero triangle partner must be an internal matching edge at a negative hub; at a crossing positive edge the triangle partner is negative. A negative hub has Y=0, and all its positive Y-neighbors are *exactly* its negative W-arms: the remaining positives of Y are blind −2 sites, which by definition do not see the word. The word is recovered from Y and its unordered pair of hubs.

When j=1 the other positive W vertex is an arm of the positive hub. The negative hub has four W-negative arms; its internal arm edge thus has zero partner and recovers that hub h. The four positive Y-neighbors of h recover its entire one-triangle half star. By the [two-cross matching theorem](https://github.com/mxym/math/commit/ea4653a890624fc89c5537b444baf60d11a9215a) this star determines the other half uniquely. There is at most one W.

When j=0 the two positive W arms are nonadjacent and belong to different matching bonds. If both internal matching edges are positive Y-edges their distinct zero partners give both hubs. If only one is, its zero partner recovers one hub; the other positive Y-edge crosses, and its endpoint not adjacent to that hub sees the second hub among at most two zero neighbors. This gives at most two W.

In the remaining case both positive Y-edges cross. Each of the two internal arm bonds must contain one positive W-arm; both crossing bonds are wholly W-negative. At any candidate hub h the three Y-positive neighbors recover its entire half star: the endpoints from the two crossings are visible on the two positive Y-edges, and the third positive neighbor a, off the two edges, is an internal negative arm. Its unique mate in the matching N(h) is its positive W-arm partner. Hence a chosen h can belong to at most one possible W in this case, by the same two-cross matching theorem. Write X1,X2 for the two zero-neighbor sets at the endpoints of one crossing edge and Y1,Y2 for the other. Each set has size two, and the two sets on each edge are disjoint because its sole triangle partner is negative. The two possible hub pairings use diagonally opposite cells of the 2-by-2 intersection table m_ij=|Xi∩Yj|. The no-reuse of a chosen h gives at most min(m11,m22)+min(m12,m21), bounded by m11+m12≤2. This completes the unmarked payment count. It neither removes four-cross 363 receipts nor counts the number of signed sources sharing a word in a different positive layer.

**Cold replay:** `python3 -IB verify.py`, Python standard library only (Python 3.10+).
