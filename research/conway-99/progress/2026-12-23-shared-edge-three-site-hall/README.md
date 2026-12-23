# Three-site exterior completion lemma

Zhang, Yongxian.

Let S be any fixed induced subgraph in a putative (99,14,1,2) graph. For each outside station z retain an arbitrary explicit superset of its possible Boolean incidence rows h on S. Set D=12I+2J−A_S−A_S², so D_ii counts outside neighbors of i and D_ij counts common outside neighbors. Pick any three distinct i,j,k in S and write a,b,c for D_ii,D_jj,D_kk, x,y,z for D_ij,D_ik,D_jk, and n=99−|S|. In bit order (i,j,k) the possible aggregate counts of patterns 000,001,010,011,100,101,110,111 are

(n−a−b−c+x+y+z−t, c−y−z+t, b−x−z+t, z−t, a−x−y+t, y−t, x−t, t), 0≤t≤min(x,y,z)≤2.

For every exterior station r, let P_r be the set of its allowed three-bit incidence patterns, and for any subset M of the eight patterns define L(M)=#{r:P_r⊆M}. Let b(M) be the sum of the proposed aggregate counts in M for a fixed t. Existence of an assignment of a pattern to each station with the required counts is equivalent to b(M)≥L(M) for all 256 M (this follows from the capacitated bipartite matching Hall condition; singleton nonnegativity and total sum n are included). In particular each t can be checked with integer arithmetic. With t feasible, a specific p∈P_r occurs in some assignment exactly if P_r is contained in the intersection of every tight set M with p∈M and b(M)=L(M). Indeed narrowing the one station's set to {p} raises L(M) by one precisely if p∈M and P_r is not contained in M; only tight inequalities can fail. Retain any row compatible with at least one feasible t on each chosen triple. Repeated applications are sound (only necessary filters for the whole graph).

The practical implementation tabulates L by subset zeta transform and tests all assignments of t=0,1,2; no LP or rounding. On the 38-site real wing extension it uses the 1,771 triples among the last 23 nonanchor sites and performs at most 3 passes; stopping early retains uncertainty and cannot reject a candidate. The 400 small independent exhaustive control instances in brute.py matched both existence and the full attainable pattern set for every individual station (189 unsatisfiable, 211 satisfiable). For matrix computation and small synthetic controls the bound t≤2 is limited to a graph-induced D; the scalar control loops to min(x,y,z) instead.

Preliminary use on previously closed K4 board 519/21 reduced real 44-candidate checks 3,566→573 and 36 final six-wing checks→0, without changing the conclusion. That comparison includes a two-point partition bound on the 7 anchor mate pairs and residual wing signs; triple pruning was 2,248→573 relative to that additional two-point bound. Computational statistic, not an additional graph-wide theorem. Tests continue on previously unresolved marked boards.


Independent JavaScript control: 250 further small instances were checked by exhaustive enumeration of every allowed assignment, 113 impossible and 137 possible; all exact per-station attainable patterns agreed with the Hall filtering rule.
