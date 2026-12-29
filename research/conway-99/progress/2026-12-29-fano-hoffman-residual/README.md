# The physical 16-dimensional Fano residual for all Hoffman cocliques

Zhang, Yongxian. Fix any actual Fano axis in an SRG(99,14,1,2). This gives a joint, positive semidefinite rank-at-most-16 constraint on the **entire collection** of genuine 22-cocliques, using their actual memberships on the Fano's 29 core vertices and their pairwise intersections. No finite rank or marker exclusions enter the identity. If this Fano is the graph's unique unoriented Fano, there are **at most 196** nonendpoint cocliques meeting its two seven-shores in four and zero points (either orientation), without requiring the absence of 024 or 228. In the much narrower second four-family support that type is absent outright; the bound 196 is not a numerical improvement there.

Use the [70-bright reconstruction and integral projector](https://github.com/mxym/math/commit/91f3d9701564feac8472a1c70a78a108b9ebaac1). Write R for 7-by-7 Fano root adjacency, P,Q for the two bright-root incidence matrices, N for bright-blind incidence, B for the 9-regular bright adjacency. The marked Fano gives two endpoint 22-sets, each a seven-shore plus all fifteen blind points. For any actual 22-set E denote its core indicators on the two shores and the blinds by a,b,k; write p=|a|, m=|b|, u=p+m, t=|k|=3u−6. The remaining s=28−4u sites are bright; write S for their 70-coordinate indicator. The third-set intersection classes are from [the Fano endpoint table](https://github.com/mxym/math/commit/42815564c5f89c7be4921c0db1f1e6a99a1bbf7c).

Let r_E be the ordinary Euclidean orthogonal projection of S onto the bright graph's 16-dimensional minus-four eigenspace (projector M/147, not M). At bright vertex x with root pair (i,j) and three-blind label T_x,
~~~
r_E(x)=S(x)−[2u−3(a_i+b_j)−(R b)_i−(Rᵀa)_j]/7 + |T_x∩k|/3.
~~~
To see this let y be the displayed bracket term divided by 7, minus |T_x∩k|/3. It is in the span of the core incidence and constant rows, perpendicular to the minus-four eigenspace. The established incidence equations are BPᵀ=2J−Pᵀ−QᵀRᵀ, BQᵀ=2J−Qᵀ−PᵀR, BNᵀ=2J−Nᵀ, and RRᵀ=RᵀR=2I+2J. They give (B+4I)y=4·1−Pᵀa−Qᵀb−Nᵀk. Indeed this is (B+4I)S by Hoffman equality A1_E=4(1−1_E). Thus r_E=S−y.

For another 22-set E' use primes and let j=|E∩E'|, h=a·a'+b·b', v=k·k', d=a·Rb'+a'·Rb. The resulting full Gram matrix is
~~~
r_E·r_E' = j−8−3h−7v/3−d + [8uu'−2(pp'+mm')]/7.
~~~
Explicitly S·S'=j−h−v and S·r_E'=r_E·r_E'. Sum the vertex formula with the true margins PS=4(1−a)−Rb, QS=4(1−b)−Rᵀa, NS=4(1−k), then use the two R identities. Its diagonal is 28−10u+[8u²−2(p²+m²)]/7. The six respective squared radii for (0,2),(1,1),(0,3),(1,2),(0,4),(1,3) are 80/7,12,40/7,48/7,12/7,24/7. The endpoints project to zero. In particular these are not independent one-class bounds: the same rank-sixteen space must carry *all* these vectors.

**Same four roots.** Assume now only that this Fano is unique. Fix four same-shore roots U selected by E, with no opposite roots selected. Then E has six selected blinds and twelve brights. For E,E' with these same four roots the formula gives absolute value of j−44/7−7v/3 at most 12/7. Their intersection j is at most 11: general 22-set intersections 12,13,14 or 16 through 21 are impossible; 15 would give another Fano pair, not the two original endpoints. Thus v≤2. If there are l such sets the 15 blind replication counts have sum 6l and total square at most 6l+2l(l−1). Cauchy gives 36l²/15≤2l²+4l, so l≤10.

Seven four-subsets U on each shore are a full neighborhood of an opposite root; their counts use the bound ten. In each of the other twenty-eight four-subsets there is an opposite root b adjacent to just one member of U (the column intersections are 1,2,2,2,3,3,3; finite seven-point check below). For any actual E with this U, b has four neighbors in E. Only one is the selected root; outside U's rows, the column b contains exactly 10−(8−1)=3 brights. All three are therefore forced in E. Any two share b so cannot share two blinds; the union of their three blind triples has size at least six. The six selected blinds must avoid this union. Two such six-subsets in at most nine places would meet in at least three, impossible. Thus each nonspecial U carries at most one E, giving total 2(28+7·10)=196. The pair restriction v≤2 also holds for any family with these roots having no intersection-fifteen pair, even if other Fanos exist.

In any graph without genuine 228 or without genuine 024, the (0,4) type is actually impossible: orient f positively on the majority shore. Then −1_E+f is a signed-unit charge-two cost-28 field; and E meets the majority endpoint 22-set in 10, so the difference is a true neutral 024. The bound 196 above does not use either absence.

Run `python3 -IB verify.py` (standard library). It independently checks the formal mixed-eigenspace equations, all six radii, fixed-anchor products, and the complete 35 Fano four-subsets / forced-bright count. No numerical solver is used.
