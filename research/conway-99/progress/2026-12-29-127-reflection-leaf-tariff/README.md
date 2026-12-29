# The two leaf directions of a three-edge genuine 127 field

**Zhang, Yongxian.** Assume there is no genuine 226. Use the undirected genuine-127 reflection graph and notation of [the zero-cap tariff](https://github.com/mxym/math/commit/72cc179e6d31d60b0e9d488c10950e7f7a138149). No rank restriction or computer enumeration is required. If \(Q\) is the total number of positive-pair / common-zero flags, then
\[
 2Q\ \ge\ 3A_3-4A_1-8A_2\ \ge\ 11E-30A.
\]
In particular \(E=3A\) implies \(2Q\ge3A\). This raises the required zero-cap stock on that face by half; it does not exclude the face outright.

Call a three-edge field *regular here* when all three of its immediate reflections still have three edges. In a regular field \(W\) (the number of degree-two negative vertices) is 0 or 1, \(Q(Y)=2-W\). In either case its three positive edges form a matching with two additional isolated positive vertices. On each negative edge the positive-neighbour masks of its endpoints have the same vector of intersection parities with these three matching pairs. When \(W=1\), the three caps of the positive edges are exactly the three negative vertices of the unique negative path of length two. The centre sees both isolated positives and a whole matching pair; each leaf sees precisely one isolated positive and the two endpoints of a different pair.

**The two leaf reflections of a regular \(W=1\) field cannot lead to another regular \(W=1\) field.** Take a leaf cap \(h\) and its positive edge \(e=ab\); let \(i\) be the unique isolated positive it sees and \(u\) its unique negative neighbour, the path centre. Set \(K=N^-(Y)\setminus(N(a)\cup N(b))\). The reflected positive shore is \(e\cup K\). The centre \(u\) sees neither endpoint of \(e\), so \(h\) has exactly three positive neighbours after reflection: \(a,b,u\). It stays negative, so its reflected negative degree is one. The old isolated \(i\) also becomes negative and is adjacent to \(h\). In the old field each of the pairs \(i,a\) and \(i,b\) has both of its common neighbours negative (no zero caps on a pair with a matching endpoint). Their common-neighbour sets meet in exactly \(h\): \(a,b\) have the unique common neighbour \(h\), and \(h\sim i\). Of the six old negative neighbours of \(i\), precisely \(6-2-2+1=3\) lie in \(K\). As \(i\) sees neither endpoint of \(e\), its reflected negative degree is also one. Thus in the reflection the cap \(h\) lies on an **isolated negative edge**, rather than on a negative three-vertex path. This rules out the indicated target. The argument uses two different directions in the original field, one per leaf.

**A regular \(W=0\) field can receive at most two such directions.** Its negative graph is a matching and isolated points. The positive-neighbour mask of a degree-one negative vertex has size three and contains at most one of the two isolated positives: there are zero common negative neighbours of the isolated pair, since both of its common neighbours are zero when \(W=0\). For a size-three mask of this kind, it contains a whole positive matching edge if and only if the parity vector on the three matching pairs has Hamming weight at most one. The two ends of each negative edge have the same parity vector, so either both or neither cap a positive edge. The three positive edges have distinct caps (a size-two or size-three mask cannot contain two matching pairs). Therefore an even number, at most two, of the three caps have negative degree one. An incoming leaf uses one of precisely these directions; the inverse along its labelled positive edge is unique.

Write \(C_0,C_1\) for the two regular-field populations and \(R=A_3-C_0-C_1\). Each of the \(R\) fields must touch a field of degree one or two. Hence \(R\le A_1+2A_2\), and only two of its directions at most may come from a regular \(W=1\) leaf. Every emitted leaf direction ends at a degree-three field by regularity, and never at another regular \(W=1\). The preceding two bounds imply
\[
 2C_1\le2C_0+2R,\qquad C_1\le A_3/2.
\]
Since \(Q\ge2C_0+C_1\), we have \(2Q\ge4A_3-4R-2C_1\ge3A_3-4A_1-8A_2\). Subtracting \(11E-30A\) from this last lower bound gives \(30A_0+15A_1\ge0\).

The immediately usable original rank-38 row is
\[
 2(8316\cdot344 a_{2705})\ \ge\ 11(693\cdot344 a_{774})-30(G_{127}-18N_{018}).
\]
The physical/raw distinction and coordinate normalizations are exactly those of the linked zero-cap tariff; the raw zero-cap count bounds the genuine count from above. Keep both rows: this refinement is stronger when \(E>14A/5\).
