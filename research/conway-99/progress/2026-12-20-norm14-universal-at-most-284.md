# At most 284 antipodal norm-14 lines in any Conway 99-graph

Zhang, Yongxian · 2026-12-20

The necessary bound below is independent of all modular ranks and Baker assumptions. Use the [exact layer intersections](./2026-12-20-norm14-all-intersect-orthogonal-ten.md); write k=|f·g|. Write S_f,Z_f for the support and invisible sets of root f and t,u,v for its intersections with another root: t=|S_f∩S_g|, u=|S_f∩Z_g|=|Z_f∩S_g|, v=|Z_f∩Z_g|. Distinct roots have (k,t,u) of types (0,4,0/2),(1,1,3),(2,2,2),(4,4,0/2). The fourth type is equivalent to sharing a unique four-cycle. [A cycle supports at most three lines](./2026-12-20-norm14-at-most-three-per-square.md).

**Interactions on one square.** Orient all its roots consistently. For root i let X_i,Y_i be its four positive and four negative one-cycle-neighbor vertices, respectively, and p_i,n_i its positive/negative extras. The X_i are attached to negative cycle vertices and all adjacent to n_i; the Y_i attach to positive cycle vertices and all are adjacent to p_i. Distinct roots intersect only on the square. Call a pair active if there is an extra-to-extra edge between them.

Any x∈X_i already sees a negative cycle vertex of root j, and so sees no Y_j or n_j, and exactly one positive of root j, in X_j or p_j. The negative version gives Y_i disjoint in adjacency from X_j and p_j. Thus p_i as an outside site of root j cannot see C or Y_j, so signed balance gives
    |N(p_i)∩X_j| = [p_i∼n_j]−[p_i∼p_j].
This left side equals 4−|E(X_i,X_j)|, by looking at each X_j site and its unique positive neighbor in root i. Interchanging i,j shows that p_i∼n_j iff p_j∼n_i. Analogous statements hold after changing signs. If both cross edges exist but both same-sign edges do not, p_i∼n_j has a common neighbor in X_j (forced by p_i's balance) and another in Y_i (forced by n_j's balance), impossible. Thus the active patterns are exactly bounded by these options: both cross edges, and at least one of the two same-sign edges. In an inactive pair neither extra of either root has any neighbor in the other support; the displayed balance and its sign-reversed version exclude all contacts with the other root's singles. Conversely if active, each extra sees a cross edge into the other support. Every non-extra outside C in either support is singly adjacent to C. Hence among sharing pairs u=2 iff inactive, and u=0 iff active.

Suppose three roots share a square and every pair is active. For each fixed i the nonedge p_i,n_i has at most two common neighbors; each of the other two active roots supplies at least one of its own extras, and all these extras are distinct. Hence each pair has exactly one same-sign edge. Color pair ij red if p_i∼p_j, otherwise blue (n_i∼n_j). Take a red pair ij, changing all signs if necessary. Since n_i is not adjacent to n_j, edge p_i n_j already has one common neighbor in Y_i. If ik were red, p_k would be a second one; if jk were blue, n_k would be a second one. So ik is blue and jk red. Now the symmetric edge p_j n_i forces ik red and jk blue, contradiction. Thus every three-root square has at least one inactive pair.

**Global deficit.** Let n count the root lines, h=297−n≥0. Let r_x,z_x count roots supported at x and invisible at x. Put d_x=42−r_x. For each four-cycle C with m_C≤3 roots set δ_C=3−m_C. There are 2079 cycles and each root contains 21; thus Σ_Cδ_C=21h. A vertex x lies on 84 squares, and each root containing x covers six of them, so 6d_x=Σ_{C∋x}δ_C. In particular d_x≥0, Σd_x=14h. Summing the single-root layer identity gives z=n·1+r−Ar/2.

Write U for the number of ORDERED distinct pairs of roots with k=0 or 4 and u=2. The intersection table gives, over ordered pairs,
    Σ_x r_x(r_x+z_x) = 4n²+10n+2U.
Indeed for k=1,2 or k=0/4,u=0 the contribution t+u is four; for k=0/4,u=2 it is six; the diagonal contributes fourteen. Substituting r=42·1−d and n=297−h yields
    U=2970−25h+5h²+dᵀ(I−A/4)d.
A sharing pair has a unique square. Every full square contributes at least two ordered inactive pairs, so U≥2(2079−|supp δ|).

For B=I−A/4 and cycle indicators 1_C, the pairing is 2 on the diagonal. Distinct cycles meet in at most two vertices, and a shared nonadjacent pair would determine the same cycle. At a shared single vertex at least four directed edge contributions enter 1_CᵀA1_D, so the B pairing is nonpositive. A shared edge gives at least six directed contributions (four from its two ends into D, and respectively one from each of the other two C vertices), hence the B pairing is at most 1/2. Disjoint cycles also have nonpositive B pairing. Consequently
    dᵀB d ≤ (1/72) Σ_e (Σ_{C⊃e}δ_C)² ≤ (2/3) Σ_C δ_C².
In the first inequality the coefficient of a diagonal term is 4/72 (four edges), and a distinct common-edge term has coefficient 1/72. In the second use Cauchy on the 12 cycles through each edge, and sum over the four edges of each cycle.

Write N_j for the number of cycles with δ=j, j=1,2,3. Substituting the upper bound in U and the lower count, and using Σ jN_j=21h, gives exactly
    5h²+31h−1188 ≥ (2/3)N₂ ≥0.
At h=12 the left side is −96; hence h≥13 and n≤284 (568 signed vectors). This does not imply a lower bound on the norm-14 shell or the nonexistence of the graph.
