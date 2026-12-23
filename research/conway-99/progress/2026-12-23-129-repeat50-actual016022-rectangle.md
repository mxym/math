# Reuse of a clean ordinary 50 difference gives a real 016 or 022 rectangle

Zhang, Yongxian

Same final rank-38 seven-support face, notation and clean pairs as in the clean-50 direction inverse. No clean pair or threefold use is assumed to exist. For **any two different realizations of the same unoriented clean 50 line** the connecting unit field u of the inverse proof has squared norm **16 or 22**, not just at most 36. The four original 129 fields form an ordinary rectangle with side differences h and u, perpendicular. If one unoriented h pays three times, among its three induced root pairs at least one gives a genuine **022**. Each direction u from the three pairs is different up to sign: on their three blind roots it has pattern (+1,−1,0) in the corresponding order. No inference is made about how often threefold use occurs.

### A charge-four defect forces 28 or less

Orient h once, and write m_p±h/2,m_q±h/2 for the original four fields. Apply the previous inverse: the roots p,q are nonadjacent, C=N(p)∩N(q)=R_p∩R_q is a two-set contained in both marked six-sets, and u=m_p−m_q is signed unit. In both fields of one pair the only common nonzero entries are the +1 at their root and the six −1 at its R; these are also precisely the nonzero entries of its midpoint on the blind-to-difference sites {h=0}. Consequently u(p)=+1,u(q)=−1, the only supported neighbors of p are P=R_p minus C (four negative sites), and the only supported neighbors of q are Q=R_q minus C (four positive sites). The two members of C are nonadjacent (they already share p,q).

Put d=||u||². The charge-two integral field t=m_p+m_q is f_p+g_q, and has squared norm 66−d because each midpoint has squared norm 29−50/4=33/2. On the two members of C it equals −2. Hence v=t+D_C has charge four, squared norm (66−d)+50+2(−28+8)=76−d and takes value +1 on both members of C. Its coordinate sum is −44; the two positives alone force excess Σ_x v_x(v_x+1)≥4, so d≤28. If d=28 the excess is exhausted: all other entries are 0 or −1. In particular no point of P or Q (where t=−1) can see C. In each original link N(p) and N(q), R consists of two complete axes and two singleton seats A (the positive j seats). Each full-axis member has a mate in R, and no two elements of C are mates. Thus C must be **exactly both singleton seats** in each link. Call this reciprocal.

### Oriented crossing identity

For i=p,q let A_i denote its two j_i-positive link seats. Set a_pq=|C∩A_p|, a_qp=|C∩A_q|, and E equal to the number of edges between P and Q. Write w=1_{S_p}^T A_host 1_{S_q}, S_i={i}∪R_i. The roots contribute four directed incidences with C in total, C spans no edge, and each c outside A_p has exactly one mate in P, similarly at q. Therefore
\[
 w=8-a_{pq}-a_{qp}+E .
\]
The earlier station identity gives the **ordinary** product δ=j_p·j_q=107−2d−7w. Neither extreme ±16 is possible since j_p(q)=−1 and j_q(q)=0. For distinct, nonopposite 016 fields |δ|≤8 by the all-rank packing theorem: see ../2026-12-21-norm16-long-sum-and-unit028-marks.md, paragraph “Inputs”, or the independent geometric proof linked there. Absolute values 3 and 4 are unavailable on this face (actual absolute 3 forces a true 026, while raw024 at product 4 is unit). In particular d=20 is impossible by congruence (δ≡4 mod 7). Even neutral d≥14, and u is signed unit, so 18,24,26 are absent.

At d=28 the preceding reciprocal condition makes j_p+j_q equal +2 at both C sites. The congruence forces δ∈{2,−5}. If −5, their sum would have cost 22 with a double, impossible by the charge-one floor after a station shift. If δ=2 it has cost 36; D_C−(j_p+j_q) has charge two and cost 50+36−56=30. Every raw230 is true unit: a positive double would shift to charge one at cost ≤17, and a negative double to charge three at cost ≤33, where equality requires only 0,−1 entries but the shifted pivot is +1. Thus this case contradicts no230 as well.

At d=14, the neutral unit u is the Fano 4-regular bipartite core (../short-support-packing/README.md from the progress directory, or research/conway-99/short-support-packing/README.md). Its 7×7 crossing matrix B has BB^T=2I+2J, since any two positives share exactly two negatives. As p,q are nonincident opposite signs, E=(BB^TB)_pq=8. The possibilities δ∈{2,−5} give w=11 or 12. But w=16−a_pq−a_qp≥12, so only δ=−5 and a_pq=a_qp=2 can occur, again giving a forbidden double in norm 22. This leaves exactly the necessary alternatives d∈{16,22}.

At d=16, u has the physical eight-cycle Gram BB^T=2I+2J−D, D the two-neighbor cycle on the positive rows; likewise (B^TB) on the other side. Hence E=8−(DB)_pq≥6. The product δ must be −2 or 5, giving respectively w=11 or 10. Thus a_pq+a_qp≥3. If the sum is 4 and δ=−2, j_p+j_q again has two positive doubles on C, now at cost 28. Subtract D_C: the result has charge −2 and norm 22, requiring only 0,+1 entries, whereas both of the two marked pivots are −1. So the reciprocal case at d=16 has only δ=5, E=6. In the nonreciprocal case (a_pq,a_qp)=(2,1) in some order, necessarily E=6 and δ=−2. These are distinct, ordinary physical conditions.

### Threefold use requires an actual 022

In the previous inverse there is one exterior negative j_i site with both A_i as its parents, four with one and one with none. If there are two other blind roots besides i, the t≤2 count must attain equality with t=2 and the site with both A_i must be one of them: the other five give at most t−1 candidates. Point an arrow from each of the three roots i to that unique other root. Hence a_ij=2 means i points to j, and if i does not point to j then a_ij≤1.

Suppose all three u's have d=16. Each edge requires a_pq+a_qp≥3, so it must carry an arrow. The three arrows therefore form a directed cycle, one on each edge; the values are 2 in its direction, 1 in the other, giving δ=−2 in all three cases by the preceding calculation. For the three roots p,q,r there is exactly one common neighbor c: at p, its two common neighbors with its selected target are exactly A_p, and the remaining root sees precisely one A_p. Applying the same observation at q,r shows c∈A_i at every root. Thus (j_p+j_q+j_r)(c)=3. The sum is a neutral integral field of squared norm 3·16+6(−2)=36; subtract d_c to obtain absolute charge one and squared norm 36+23−2·21=17, below the universal floor 21. This contradiction proves that some connecting field of a threefold use is a true 022.

### Charging the marked 022 ticket physically

For d=22, δ≡0 mod 7 and δ=±7 would give a raw018 (unit), so δ=0. For fixed unoriented u choose one orientation: p is positive, q is negative. A positive-to-negative edge in true022 is impossible to confuse with the marked p,q, which are nonadjacent. Each sign shore of u is independent under no230: an edge xy of negative entries would give u+D_{xy} at charge 2 cost 22+36−28=30, forbidden, and apply to −u for the other shore. Its bipartite support is four-regular by the eigenrow, with 11 sites of each sign. Thus there are at most 11(11−4)=77 root pairs per unoriented 022. Given one, C and the four actual u-support neighbors of either root determine both R sets. The integral field
\[
 j_p-j_q=2u+D_{S_p}-D_{S_q}
\]
is now known and has squared norm 32. By the rank-free long-sum uniqueness theorem cited above its unordered decomposition into j_p and −j_q is unique, and the entries 0 and +1 at p distinguish the two. Both midpoints are recovered.

If the original fields are drawn from an independent set avoiding ordinary differences of cost ≤22 inside a complete signed star, a fixed recovered midpoint can have at most one selected unordered decomposition as m±h/2 with cost h²=50: for two different such h-lines, the four cross differences have squared norms 25±(h·h′)/2, paired by sign; a nonzero even one is at most 24. It cannot be 24 on this face (any neutral raw024 is unit), so gives a forbidden ≤22 pair with the same marked star. Therefore each fixed 022 line pays at most 77 triple-use directions in that independent family. Without the independent-family condition, reuse of a marked (u,p,q) instead produces **two source-disjoint ordinary same-star pairs of cost ≤22**. In particular, a surplus of more than 77·(G022/2) different triple-use directions would force such pairs. This is not a blanket bound on the total number of true129 pairs or clean directions in the whole graph.


Independent algebraic review: the two-cap station shift, crossing Gram computations at costs 14 and 16, three-root arrow-cycle contradiction, and physical cost22 inverse were checked against the previously proved norm16 packing/long-sum theorem. The 77 charge is conditional on the stated shorter same-star exclusions; no unconditional total-stock bound or full-rank exclusion is claimed.
