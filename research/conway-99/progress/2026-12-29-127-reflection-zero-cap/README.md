# A zero-cap tariff for the reflection graph of genuine 127 fields

**Zhang, Yongxian.** Let a Conway graph have no genuine 226. This is the only palette assumption; no binary/mod-seven rank is assumed. Let \(A_k\) count its positive-charge genuine 127 fields with \(k\) positive edges, \(A=\sum A_k\), \(E=\sum kA_k\). For each such field let \(Q(Y)\) count a nonadjacent unordered pair of positive vertices and a common zero neighbour, with the zero distinguished. Then
\[
 \sum_Y Q(Y)\ge A_3-A_1-2A_2\ge 3E-8A.
\]
In particular saturation \(E=3A\) requires at least one such flag on average per genuine field. This is an incidence tariff, not a proof that saturation is impossible.

## Actual reflection graph

Write \(D=3I-A_G\), \(d_x=D e_x\); the field equations are \(A_GY=-4Y-2\mathbf1\), \(\sum Y=-11\), \(Y^2=27\) (squared Euclidean norm). Hence its shores \(P,N\) have 8,19 vertices. For a positive edge \(e=ab\), put \(Y_e=d_a+d_b-Y\). This has charge one and squared norm 27 since \((d_a+d_b)^2=36\) and \((d_a+d_b)\cdot Y=18\). Its values at \(a,b\) are 1 and elsewhere it is at most 1. A value at most −3 would give, after adding a station vector, charge 2 and norm at most 12 (impossible by mass). A value −2 would give charge 2, norm 26. Every such field is genuine: translating a value at most −2 would give charge 3 norm at most 29, below its mass 33, and a value at least +2 would give charge 1 and norm at most 13, below the charge-one minimum 21. This uses the rank-free charge-one minimum (also obtained from the eigenfield bound); thus no −2 under our assumption.

It follows all positive edges have a negative triangle cap and form a matching: a cap outside the negative shore, or any third positive adjacent to an endpoint, would make a reflected entry at most −2. The reflection along a labelled edge is involutive, never fixes a field (the two station vectors sum to an odd entry at a single neighbour), and distinct edges produce different fields because the value +2 of \(d_a+d_b\) recovers the pair. This produces a simple undirected graph of fields of degree \(k\).

## A three-edge field has only two units of zero-cap deficit

The field equation gives \(|N(v)\cap N|=6+d_P(v)\) on \(P\), and \(|N(v)\cap P|=2+d_N(v)\) on \(N\). It follows by double counting that the negative graph has \(5+k\) edges. Put \(W=\sum_{v\in N}\binom{d_N(v)}2\). Count all positive-pair common-neighbour flags: there are \(56-k\); none have positive middle, and a negative middle pays \(\binom{2+d_N(v)}2\). Thus
\[
 Q(Y)=17-5k-W .
\]
In particular \(k\le3\), and if \(k=3\) then \(W\le2\). All negative degrees are at most 2, and there are exactly \(W\) negative vertices of degree 2. Write \(i,j\) for the two isolated positives. At \(i\) let \(a_i,c_i\) count negative neighbours of degree zero and two. Its six negative neighbours account for \(12-a_i+c_i\) other-positive neighbour occurrences; thus the zero-cap deficit at \(i\) is \(14-(12-a_i+c_i)=2+a_i-c_i\). The two isolated positives together account for at least \(4-2W\) deficit ends, already the total \(2Q\). Consequently all zero-common-neighbour flags lie on the one pair \(i,j\), each isolated positive sees all \(W\) centres and no isolated negative. In particular two negative centres already have two common neighbours and cannot be adjacent or share a negative neighbour. The negative graph is a disjoint union of points, edges and \(W\) three-vertex paths.

## A central field cannot spend both deficit units when all three directions preserve three edges

Let \(Y\) have three positive edges, including \(e=ab\) with negative cap \(h\). Its reflection has positive shore \(\{a,b\}\cup K\), where \(K\) consists of the six old negatives seeing neither \(a\) nor \(b\); the six other old positives and \(h\) are negative in the reflection. Each old negative seeing precisely one of \(a,b\) is zero in the reflection. If the reflected field also has three edges, such a zero cannot see any of \(K\): otherwise it is a common zero of a positive pair containing a matched endpoint (the endpoint it sees). Hence \(K\) has no negative-graph edges to those 12 odd sites.

Also \(h\) has no edge to an odd site: such a site already shares its adjacent endpoint with \(h\); if adjacent to \(h\) it would give a second common neighbour for the edge joining that endpoint to \(h\), besides the other endpoint of \(e\). Equivalently, the neighbourhood of each endpoint is a matching. Thus on every negative edge \(uv\), the two positive-neighbour masks \(B_u=N(u)\cap P\) and \(B_v\) have the same parity of intersection with \(e\).

Apply this observation to all three matching pairs if all three reflections have degree three. A degree-two negative centre sees the two isolated positives and two matched endpoints. Each negative leaf of its path sees precisely one isolated positive: its size-three mask has an even number of matched endpoints by the three parity equalities, and it cannot see both isolated points as it is not a centre. If the centre saw endpoints from two different matching pairs, each of its two leaves would have to choose one point in each of those two pairs. Because a leaf already shares its unique isolated positive with the centre, it cannot choose another common point (adjacent vertices have only one common neighbour). The two leaves are then forced to choose the same two complementary matched endpoints. They already share their centre, contradicting the common-neighbour bound two. Thus the centre sees a whole matching pair; both leaves have all three parities even, so each also sees a whole matching pair. A matching pair has just one common neighbour. The three distinct vertices of this one path therefore consume all three caps; a second disjoint path is impossible. Consequently \(W\le1\) and \(Q(Y)\ge1\) whenever this three-direction condition holds.

Every other degree-three field is adjacent to a field of degree one or two. It charges a distinct halfedge there (choose one such neighbour), costing at most \(A_1+2A_2\) in total. This proves the first bound. Subtracting \(3E-8A\) from its right gives \(8A_0+4A_1\ge0\).

## Original 221 units

In the original rank-38 W/C coordinates the physical raw (nonunit-inclusive) positive-edge and induced path (+,0,+) flags are \(693\cdot344 a_{774}\) and \(8316\cdot344 a_{2705}\), respectively. No native C subtraction occurs for these marked atoms, as the included checker verifies. The path ends are unordered (16,632 ordered paths). All raw nonunit 127s under the hypothesis are \(d_x+f\) with \(f\) an oriented 018 and \(f(x)=-1\): negative doubles were disposed of above, a +3 is impossible by subtracting the station (norm 4 below the nonzero neutral minimum 14), and subtracting a +2 gives a neutral norm-18 field, necessarily unit by the charge-one minimum. Its five remaining +1 entries are on a single independent positive shore of \(f\) (the all-rank true018 shore-independence theorem); its unique double is at \(x\). Conversely each of the 18 marked choices per unoriented 018 produces one raw nonunit 127. Thus \(A=G_{127}-18N_{018}\), all raw (++ edge) flags are genuine, and raw (+,0,+) flags *upper bound* true \(Q\), without any claimed equality after correction. Therefore
\[
 8316\cdot344 a_{2705}\ \ge\ 3(693\cdot344 a_{774})-8(G_{127}-18N_{018}).
\]
See the pinned six-type coordinate archive (SHA-256 in the checker); run `python -B verify.py /path/to/replay.tar.gz`. The proof is independent of the supplementary diagram-enumeration project.
