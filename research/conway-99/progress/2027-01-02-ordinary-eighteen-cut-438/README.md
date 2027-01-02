# Eighteen coherent ordinary fields force a 438-edge cut

Zhang, Yongxian. In any SRG(99,14,1,2), if eighteen distinct ordinary 016 axes can be oriented with every product +2, their signs agree on common sites. Extend the resulting signs arbitrarily to the entire graph. **Every such cut has 438 edges and its two color classes differ in size by 1 or 3.** In particular exactly twelve graph triangles are monochromatic. There are at most three uncovered vertices; they form an independent set and each sees seven occupied neighbours of each sign. Existence of an eighteen-family is not asserted. No station rank or palette assumption is used.

A second conclusion is that eighteen is an upper bound also for a sign-compatible ordinary family without heavy pairs: common sites must have the same sign, but products 0 and 1 are permitted. This second conclusion does not assert the 438-edge count for such mixed families.

## Sign moments

Write B for adjacency, n=18, e for the sign column with values ±1, L=sum(e), m for occupancy, and s=em (entrywise) for the sum of the signed fields. Reverse all signs to make L positive. The [no-light and private-diagonal theorem](../2027-01-02-all-rank-ordinary-no-light-pair/README.md) and [coherent eighteen bound](../2027-01-02-ordinary-cut-cap18/README.md) establish sign compatibility, m≤12, and intersection exactly two. In fact the latter assertions also follow from the same-shore exception and the through-site argument of the first reference. We have sum(m)=288, sum(m²)=900, e·s=288, and s is orthogonal to the constants. By Bessel's inequality 99 ≥ L²/99+288²/900, so L is odd and at most 25.

Let d be the number of neighbours of opposite sign, q=9−d, K=sum(q), and u=(B+4I)e/2=eq. We have Bu=3u+L·1, sum(u)=9L, s·u=0, and 2 sum(q²)−7K=L² by (B+4I)²=7(B+4I)+2J. Since q is integral, 7K+L²=2 sum(q²)≥2|sum(u)|=18L. Every edge lies in precisely one triangle, and each triangle supplies zero or two cut edges: sum(d) is divisible by four, K≡3 mod4.

At an occupied site x, its m fields each choose four opposite neighbours, with no mate pair, and any two blocks intersect at most once. For k active tips, each tip has load at most min(4,floor((k−1)/3)): the other three members of each block on that tip are distinct, and are among its twelve nonmates. Also 6m≤binom(k,2)−max(0,k−7). Balancing 4m uses over these k tips gives a lower bound on sum binom(load,2), itself at most binom(m,2). The function kmins(m) checks these necessary conditions; d≥min(kmins(m)). For m=0 only k=0 is needed. Consequently the local cost 2m(d−9)+30−13m+m² is nonnegative (finite check) and its sum in the eighteen case is 126.

For n=19 sign-compatible axes without a heavy pair, set v=sum over unordered pairs of (2−dot). The true moments are 304 and 988−2v; cost totals 6−2v, so v≤3. The only cheap (m,d) with cost≤6 are (2,7),(2,8),(3,9),(3,10),(4,10),(5,10), of costs 0,4,0,6,2,0. Enumerating their two moments leaves v=0, where sum(d)=875 is odd, or v=1, where 2 sum(q²)−7K=13 cannot equal L². Thus nineteen is impossible. Here m≤12 still holds by the heavy-free theorem independently of signs.

## Two residual projectors for eighteen

Set a=n+7=25. With V the oriented field columns, VᵀV=14I+2J. The minus-four projector E=(27I−9B+J)/63 contains their span. Subtract that span from E and multiply by 126a. The resulting PSD matrix Z has diagonal (56−9m)a+9m². For distinct sites x,y, write b=B_xy, ℓ=number of common fields and σ=e_x e_y. Then Z_xy=(2−18b−9σℓ)a+9σm_xm_y.

The component v of e in this residual subspace equals e−2u/7+L·1/63−8s/a. Its square is H/(63a), with H=(6237−18K+L²)a−8064n; in particular H≥0. Its scaled coordinate E_x=63a v_x is e_x((63−18q_x)a−504m_x)+La. Hence HZ−2(E_x E_y) is PSD when H>0. The plus-three vector w=11u−L·1 has square 77j/2 where j=11K−L²≥0. From the plus-three projector we similarly obtain a PSD matrix with entries j·42−2w_x² on the diagonal and j(11b−2)−2w_xw_y off it. The single-site certificates do not divide by H or j and cover their zero cases. All three costs requiring pair-price checks have H,j>0; rows.py tests every relevant diagonal and two-by-two principal minor.

## Integer elimination

one-site.json contains integer separating functionals on the station moments 1,m,m²,e,em,2q²−7q,eq,−mq and optionally q. After the displayed elementary bounds only five (L,K) survive: (1,11),(1,15),(1,19),(3,15),(3,19). Now form a nonnegative population for each remaining station type, and for each unordered distinct pair of actual sites record its two station types, adjacency b and common-field count ℓ. The same endpoint type at both ends contributes twice to its local demand. No concrete graph or field is inferred from these counts.

An edge with common fields must join unlike signs. On such an edge each field uses three more distinct opposite tips at either end; the triangle mate of the edge cannot be used. This gives ℓ≤4, d_x,d_y≥3ℓ+1 and d_x+d_y≥6ℓ+3 (the mate is opposite exactly one end). For a nonedge, the ℓ blocks on each side are disjoint, hence d_x,d_y≥4ℓ. If signs differ, neither of the two shared neighbours can occur in a field counted at both ends (each would be adjacent to a site of its own sign); the two neighbours together consume two additional slots across the ends. Thus ℓ≤3 and d_x+d_y≥8ℓ+2. If signs agree, ℓ≤2 by the private-diagonal theorem. At a fixed site x there are at most m_x other same-color sites with ℓ=2: each source through x has precisely two private same-shore diagonal partners there (its C8 core), and each repetition consumes two such incidences. The per-site convex constraints also use sum over neighbours of binom(ℓ,2)≤binom(m_x,2).

For clarity, the feature and demand vectors in rows.py use local slot ordering as follows. Every sum below runs over y≠x; primed quantities are at y. The variables ℓ and b refer to the actual pair. In order, take:

    b, b[unlike], bσm′, bℓ, −b[ℓ>0], b binom(ℓ,2),
    1,m′,m′²,e′,e′m′,ℓ,ℓ²,m′ℓ,e′ℓ,[like and ℓ=2],
    −b[unlike],0,be′q′,q′ℓ,2q′²−7q′,e′q′,−m′q′,q′.

The first four totals are 14,d,−4m,4m (Bs=−4s). The sums of ℓ, ℓ², m′ℓ and e′ℓ are 15m, 2m(m+7)−m², 2(n+7)m−m², and −em: apply the Gram matrix to the sum of just those m fields through x, then remove x itself. The sum of q′ℓ is −mq by orthogonality of that same field sum to u. The sum of be′q′ is 3eq+L. Other equalities subtract the contribution of x from the global moments. Slots 4,5,15,16 (zero-based) are upper bounds with nonnegative slack. A reserved global slot 8 has multiplier zero in every receipt and carries no assumption. This defines all rows from the graph parameters.

For the three excluded pair populations the integer functional is nonnegative on every generated station, site-pair and slack column and strictly negative on the required global totals. Thus K=15. The cut size is (891−15)/2=438, and out of 231 triangles just 219 are bichromatic. If there are t unoccupied sites, independently flipping their signs moves the total sign sum over an interval of width 2t inside [−3,3]; hence t≤3. Flipping any one unoccupied site preserves the cut size, so its opposite degree is seven. Two such sites cannot be adjacent since flipping either would then change the other's opposite degree. This proves the announced empty-site properties.

Run python3 -IB verify.py; the checker uses only integer arithmetic and the Python standard library. Neither SciPy nor the programs that located the prices are required.
