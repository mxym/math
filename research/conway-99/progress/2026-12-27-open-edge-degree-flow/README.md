# Open-pair flow across an internal edge is exactly the degree difference

Zhang, Yongxian

This holds for **every induced set S** of any simple graph satisfying λ=1 on edges and μ=2 on nonedges, including every candidate Conway 99 graph, without rank, mark, or automorphism assumptions. An *open pair* of S means two nonadjacent vertices in S with exactly one common neighbor inside S. Let R(S) be their number. Write d_i=d_S(i), and L_i(j) for the number of open pairs with unique common neighbor i and with j as one endpoint.

**Edge identity.** For every edge ij of S,

`L_i(j) − L_j(i) = d_i − d_j`.

To see it, let w be the unique common neighbor of i,j in the full graph. Pair N(i) minus {j} bijectively with N(j) minus {i}. Match w to itself. For any remaining y of N(i), y and j are nonneighbors, sharing i and just one additional neighbor y′. Match y to y′. The image is not w: w would have both y and j as common neighbors with i. The reverse construction at i,y′ recovers y since i,y′ are nonneighbors. After restricting both lists to S, any matched pair inside-inside, including a possible w, cancels. Exactly the unmatched inside-left positions give the pairs (j,y) counted by L_i(j), and symmetrically on the right. Subtract their cardinalities.

In particular, for any real-valued function f on S,

`Σ_open (2f(center) − f(end₁) − f(end₂)) = Σ_{ij∈E(S)} (f(i) − f(j))(d_i − d_j)`.

Taking f=d gives the squared-difference edge sum, and summing the edgewise absolute inequality gives **2 R(S) ≥ Σ_edges |d_i−d_j|**. These identities involve actual edges, not an assumption about a distribution of possible degrees. A color-block lower bound follows: if J,K are disjoint vertex classes and q an integer, define H_JK(q)=Σ_{i∈J:d_i>q}d_K(i)−Σ_{j∈K:d_j>q}d_J(j). The total variation on the actual J−K edges is at least Σ_{q≥0}|H_JK(q)|, since at each threshold the difference of the two oriented cross counts is H. Different unordered color pairs have disjoint edges.

**Sharper rooted hinge bound.** For p∈S put U=N_S(p), R=S minus (U union {p}). For i in U put K_i=N_S(i) minus {p}. Fix v∈K_i. In the paths i−v−z with z∈R, discard those for which (i,z) is not open with sole center v. These failed incidences inject into K_i minus {v}: if z is adjacent to i, map to z itself (adjacent to v); if z and i have a second common neighbor inside S, map to that other neighbor (not adjacent to v, since it and v share both i and z). The latter cannot be p, since z∈R. Its image determines z by the μ=2 rule. Consequently the actual number of open pairs (i,z) is at least the **sum of positive parts** Σ_{v∈K_i} max(0,d_R(v)−|K_i|+1), not just the positive part of the sum. Add over any distinct i. There are also exactly B_p=# {z outside S: |N(z)∩U|=2} open pairs with center p, and exactly A_p=# {z∈R:|N(z)∩U|=1} open pairs with endpoint p. All these endpoint/center classes are disjoint. On the edges joining p to U, Σ L_p(i)=2B_p and Σ L_i(p)=A_p. Hence the degree-variation allowance on E(S) with p-edges deleted is at most 2R(S)−2B_p−A_p.

If S contains the full star of p, B_p=|V−S| and A_p=0, while d_R(v)=d_v−2 for v≠p. The additional guaranteed open pairs are Σ_{i∈U,v∈K_i} max(0,d_v−d_i). This quantity and the edge variation bound must not be blindly added: they may count some of the same pairs. Both lower estimates can be used as independent constraints.

The exact finite verifier checks all 512 subsets of the 3×3 rook graph, every edge identity, all 2,304 rooted restrictions including every closed-star restriction, and every energy/variation identity. This is a general counting tool, not a proof of nonexistence.
