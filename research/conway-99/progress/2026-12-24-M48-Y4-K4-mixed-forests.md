# Three of four all-large angle-one sectors are always finite ADE on the selected K4 face

Zhang, Yongxian

**Claim.** In the rank-42 no-Fano M48/Y4 phase with four four-high native Hoffman hosts, **at least one mixed-sign 444 color contains three or more old-empty X sites**. Consequently, in addition to both same-sign sectors, at least one mixed all-large host sector has angle-one graph a finite ADE forest, by the [station-capacity theorem](2026-12-24-M48-Y4-K4-station-capacities.md). This rules out the entire exceptional empty-color allocation, not all K4 faces. The other mixed sector need not meet the criterion on present evidence; no assertion of graph nonexistence follows.

**Complete disjunction.** That theorem shows that if both mixed colors had at most two empty seats, the four empty-seat counts (same +, same −, mixed +, mixed −) would be exactly (8,8,2,2); the same-color double counts would be equal to a=2 or 3. Balance on each old coclique gives equal double counts in the two mixed cells too: since their total is 6−2a, each is 3−a. For a=2,3 this fixes all cell sizes below, irrespective of which special old host contains a singleton or double point. We prove that even the underlying 99-site graph with those sizes is impossible. No assumption on the numbers or angular profiles of the other 44 hosts enters the certificate.

**The physical bins.** Use p (size 1), S=I minus p (12), O (24), then four X colors in the order ++,−−,+−,−+. Within each X color split by old-host multiplicity k=0,1,2. The two same colors have sizes (8,7−a,a) each; the two mixed colors have (2,11+a,3−a) each. Omit zero bins. On p,S,O the old multiplicity is respectively 4,3,0. Write n_i for the resulting 15 or 13 bin sizes. Use the actual undirected graph's **ordered** edge totals E_ij=E_ji (diagonal entries count edges twice).

On vertices 1,f=1_I−1_O,r,u,a_old are constant on bins. Their adjacency transforms are respectively 14, −4f−2, −4r, −4u, 16−4a_old. Here r,u vanish off X and are the two displayed signs on X. Thus for *every* bin i and each of these five fields w we have Σ_j E_ij w_j=n_i(Aw)_i; no equitable-partition hypothesis is made. The [I-neighborhood counts](2026-12-24-M48-Y4-K4-two-defects.md) also give E(I,X_empty)=56, E(p,X_empty)=8, E(I,X_single)=48, E(O,O)=30, E(p,O)=6, E(S,O)=72. Each entry is nonnegative and at most min(n_i(n_j−[i=j]), 14 min(n_i,n_j)). Entries within I, from p to an old-occupied X site, and from I to an X double are zero, by old-host independence. Dropping other restrictions on true edges only enlarges this test.

**Universal integral second-moment test.** Let w,v be any two integer-valued functions constant on these bins; v_i is allowed to be negative. At each real vertex x in bin i let h_x=Σ_{y∼x}w(y), an integer. The inequality (h_x−v_i)(h_x−v_i−1)≥0 summed over the 99 sites, and the SRG identity A²=12 Id−A+2J, give

    (2v+1)^T E w + w^T E w ≤
      12 Σ_i n_i w_i² + 2(Σ_i n_i w_i)² + Σ_i n_i v_i(v_i+1).

This holds on the full physical graph for *every* test pair. The [independent Python integer checker](2026-12-24-M48-Y4-K4-mixed-forests.py) gives signed integer multiples of the stated true equalities and nonnegative integer prices on test pairs. If their sum is G·E≤d, then G·E is at least the sum of G_ij times the elementary upper bound for all G_ij<0, and zero for nonnegative coefficients. All products refer to the independent upper-triangular entries with the second off-diagonal copy restored in the coefficient generator. The two full contradictions are:

| a | physical bins | moment tests used | priced upper d | unavoidable lower | gap |
|:--|--:|--:|--:|--:|--:|
| 2 | 15 | 2 | −492 | −288 | 204 |
| 3 | 13 | 9 | −3224 | −876 | 2348 |

Only exact integer arithmetic verifies these prices. No assumption about unobserved edge counts, no enumeration of feasible graphs and no floating-point infeasibility status are required. Together the two tests prove the claim.