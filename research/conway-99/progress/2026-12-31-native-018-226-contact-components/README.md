# Each orientation of an 018 axis has at most one native 22-set contact

Zhang, Yongxian

**Theorem.** For the rank-38 Conway graph, with no marker or palette restriction, each oriented genuine 018 field b has at most one original-native Hoffman 22-set C satisfying b·χ_C=7. The bipartite contact graph between *unoriented* genuine 018 axes and positive-charge genuine 226 fields has only isolated vertices, isolated edges, and disjoint copies of K₂,₂. Its two active vertex classes have the same size. In particular if G is the total number of genuine 226 fields, all but at most **G** of the actual unoriented 018 axes are perpendicular to the **whole** centered native span. The former two- or three-times-G exceptional budget is not needed, even with true 127 or 026.

Use the [native 22 vs 018 contact theorem](https://github.com/mxym/math/commit/41fed9119d68a6cb2a8567e3aff821b2f4c925db). At rank 38 two distinct native 22-sets have intersection 1 or 8; every native pairing with b is 0 or ±7. For a +7 contact define Y=b−χ_C. This has charge two and cost 26. It is unit: a coordinate +2 or larger (respectively −2 or smaller) would give cost at most 13 in charge one (respectively 29 in charge three) on subtracting (respectively adding) the station field, below its minimum. Thus C contains precisely seven b-positive points, no b-negative point and fifteen zeros. Also C contains fifteen negatives of Y. With the sign fixed, b=Y+χ_C. These facts use actual fields, not only finite residue classes.

**Only nine blind zero sites.** Each shore of b consists of nine independent points, and each shore vertex has four neighbors on the opposite shore by the eigen-equation. For each of the 81 zero sites let h count its positive neighbors (equivalently negative neighbors). Counting external edges gives Σh=9(14−4)=90; counting common neighbors of two positives gives Σ binom(h,2)=2·binom(9,2)−9·binom(4,2)=18. Therefore Σ(h−1)(h−2)=18. Its summands are nonnegative integers and every blind site h=0 contributes two: there are at most nine blind sites in total.

The fifteen zero sites in C can see only the two positive points omitted from C, since C is independent. Each of these two external points has exactly four neighbors in C by Hoffman equality. Thus at most eight of the fifteen zero sites see any positive point, and C contains **at least seven blind sites**. Two distinct native sets contacting the same orientation would share at least 2·7−9=5 positives and, separately, at least 2·7−9=5 blind sites; intersection at least ten is impossible. For opposite orientations the blind sites are the same, so the native sets share at least five and hence exactly eight.

**The reciprocal rectangle.** Join the 018 axis [b] to Y for each contact with its unique native label C, signing b so b·χ_C=7. Even between fixed [b],Y there is no double edge: alternative signs give 2b=χ_C−χ_D, whose squared norm would be 72 instead of at most 44. At an 018 vertex there are at most two edges, one per orientation. A 226 vertex cannot have three edges: if distinct C_i contact the same Y, each meets its 24 negatives in 15 points, so each distinct pair of sets meets in at least six and hence eight. Then b_i=Y+χ_i has b_i·χ_j=−15+8=−7 for every j≠i. With three labels at Y this violates uniqueness on −b_i. This disposes also of the former exceptional c=2 possibility.

If [b] has two neighbors, write C,D for its positive and negative contact labels, so C∩D has size 8. Set X=χ_C−χ_D, and
```
b′=b−X,     Y=b−χ_C,     Z=−b−χ_D.
```
The two 226 vertices are distinct; b′²=18+28−2·14=18, b′·b=4, and b′ is unit: on C∖D the b value is 0 or +1, on D∖C it is 0 or −1. Hence [b′] is a new genuine 018. Its two native contacts have signs opposite to those of b; Y=b′−χ_D and Z=−b′−χ_C. Conversely if Y has two distinct contacts, writing b=Y+χ_C and b′=Y+χ_D gives the same four vertices and the same cross-labels since C∩D=8. Both directions are essential: no path of length two remains as a component. Both degrees in the rectangle are exhausted.

**Exact inventory.** Let m be the number of contacts, Q the number of actual unordered 018 splits on the reserved native 028 axes χ_C−χ_D with |C∩D|=8, as in the two-owner theorem, and p the number of isolated edges after deleting isolated vertices. Each rectangle gives exactly one such split [b],[b′] up to the sign/exchange convention. Conversely a reserved split has the four pairings ±7 and gives exactly the displayed rectangle by that theorem. The same 028 axis may own more than one split; the count is of splits, not axes. Thus
```
m = p+4Q,      #active 018 = #active 226 = p+2Q = m−2Q ≤ G,
2Q ≤ G,       m ≤ 2G.
```
In particular the sharper 028 refund Q≤G/2 holds for arbitrary 226 shapes. The split-cap inequalities using that refund still need their separate narrow-shell hypotheses.

For the normalized 018 frame T=Σ_b bbᵀ/18 and any subspace V of the centered native span, every one of the at most m−2Q exceptional lines contributes at most one to tr(P_V T), so **tr(P_V T)≤m−2Q≤G**. If R is instead a sum of the projectors for individually selected centered native sets, the exact mixed trace still counts their *incidences* (7m_selected/44), not their exceptional axes. Distinguishing the two permits the improvement in coupled frame inequalities without silently reducing an incidence coefficient.

Run `python3 -IB verify.py` for an independent exhaustive external-height check and the signed reciprocal Gram/ledger checks.
