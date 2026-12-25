# Orienting the three 020 trades: unique 121 lift at a fixed common negative pair

Zhang, Yongxian

**Scope.** This is about an actual terminal matching 028 carrying three common-positive 337 radius-14 records on the rank-38 seven-family face. We use the [two necessary physical populations](https://github.com/mxym/math/commit/a01112aeca1d5af16c10f3eacf550ad1567e7778); we do not assert that either can be realized. Label their three signed, positive-charge 121 fields c₁,c₂,c₃. Their differences form an oriented A₂ triangle of three real 020 trades: it suffices to prescribe the two ordered physical signed vectors c₁−c₂ and c₁−c₃. Fix also their common unordered negative pair D={U,V}. There is **at most one physical ordered 121 triple** with these data. In particular there is no extra factor of 4³ for choosing pair-only positive sites.

From the differences alone, at the 30 coordinates not common to the three fields the index i can be uniquely high (six sites A_i) or uniquely low (four sites B_i). On A_i the field c_i is positive, the others zero: there are no pair-only negatives. In each B_i exactly one site q_i is positive in the other two fields and zero in i, and the remaining three are private negatives of i. Write Q={q₁,q₂,q₃}. Outside the 30 there are eight common positives I, the two common negatives D, and 59 common zeros. Thus exactly

    c_i = y_i + t,     y_i=1_{A_i}−1_{B_i},     t=1_{I∪Q}−1_D.

The set I∪Q is independent (any two points share a positive field). D is independent and both of its common neighbors must lie in I, by the full-height theorem. Two putative lifts at the same D change at most six elements of I per side, since those two neighbors are fixed, and at most three positive Q sites per side. Their common difference c_i−c′_i=t−t′ is an integral neutral signed-unit −4 field, with at most nine points per shore. A nonzero such field needs at least seven per shore by common-neighbor double counting. Seven and eight are excluded for a pair of true 121s by the [all-rank distance-14](https://github.com/mxym/math/commit/b5820232372cadf24e81aeecb7bbff67684f1d2b) and [distance-16 exclusions](https://github.com/mxym/math/commit/ddaa9b36f55b84ddb71a144885e942e16d6a0d6d). Nine would give a real 018, absent on this face. Thus the lifts coincide. This is about fixed *physical* vectors on the same graph, not their abstract Gram matrix.

## Actual 30-site edge budget and its scalar exterior fingerprint

The six cells are individually independent; A_i is anticomplete to B_j for i distinct from j. Indeed the two shores A_i∪B_j and A_j∪B_i of the actual difference c_i−c_j are independent on this face. Since that field has eigenvalue −4, each point sees exactly four in the opposite shore. At x in A_i write b(x)=d_{B_i}(x): then d_{A_j}(x)=4−b(x) for j≠i. At x in B_i write a(x)=d_{A_i}(x), and d_{B_j}(x)=4−a(x) for j≠i. Edge symmetry shows that e=E(A_i,B_i) does not depend on i, and

    E(A_i,A_j)=24−e,       E(B_i,B_j)=16−e.

These are edges in the physical graph, not norms or unsigned incidence multiplicities. In particular 0≤e≤16.

The common vector h=(A+4Id)y_i, with A the graph adjacency, is intrinsic to the ordered 020 differences. On A_i its value is 4−b(x), on B_i it is a(x)−4. On every exterior x (outside the 30), its integer value δ(x) is d_{A_i}(x)−d_{B_i}(x), independent of i. The sum over the exterior is 12 because the external A_i, B_i incidences are respectively 36+e and 24+e. The SRG identity A²=12Id−A+2J gives ||Ay_i||²=128+2e and h·y_i=40−2e. Expanding ||Ay_i||²=||h−4y_i||² now yields

    Σ_exterior δ² = 288−14e − Σ_core h².

At positive sites of any c_i the number of negative neighbors is exactly two. Let s_i=d_D(q_i), which is zero or one because both common neighbors of D lie in I. For j≠i, q_i has 4−a(q_i) neighbors in B_j, none equal to q_j. Consequently s_i+4−a(q_i)=2, or a(q_i)=2+s_i. All A_i points see two negatives in D∪(B_i minus {q_i}), so E(D,A_i)=12−e+a(q_i)=14−e+s_i. The sole negative edge in field i connects one private negative to D, whence E(D,B_i)=1+s_i. Thus δ(U)+δ(V)=13−e. Write q=Σs_i.

On exterior sites, (A+4Id)t=2j−h. In I this gives δ=d_D−2, since I∪Q is independent. In D it gives d_{I∪Q}=6−δ, since D is independent. Hence K=E(D,I)=e−1−q. Exactly two of the eight sites I see both U and V; the other six have at most one such neighbor, giving 4≤K≤10. In I the three values d_D=0,1,2 occur respectively 10−K,K−4,2 times. Since δ(δ−1) is nonnegative at every integer site:

    Σ_exterior δ² ≥ 12 + Σ_I δ(δ−1) = 68−4e+4q.

For integers a and t define F(t,a)=min Σ_{i=1}^t x_i² at fixed Σx_i=a. This is achieved by floors and ceilings, with the usual exact integer formula. In each A_i and B_i, the sums of the absolute h values are 24−e and 16−e. It follows that q∈{0,1,2,3}, 4≤e−1−q≤10 and

    68−4e+4q ≤ 288−14e−3[F(6,24−e)+F(4,16−e)].

Exact enumeration of 17×4 possibilities leaves e=11 with q=0; e=12 with q=1,2,3; e=13 with q=2,3; and e=14 with q=3. These conditions, the nonadjacency of D, its two common neighbors outside all 30 sites, δ(U)+δ(V)=13−e and the exact edge counts to A_i,B_i are computable from a given physical 020 triangle and root pair. No complete X₁/X₂ population or entire palette exclusion follows from them alone.

Run `python3 -B verify.py` for the finite exact arithmetic of the 30-site filter.
