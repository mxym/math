# Fano squares and mixed angle-three pairs do not reuse any 230

Zhang, Yongxian

Let h count unordered pairs of genuine Fano lines of absolute product four, and M_j pairs of one genuine Fano and one ordinary 016 of absolute product j. For arbitrary station rank and arbitrary actual chosen subfamilies,
~~~
  M_3 + 2h ≤ # true 230 with zero or one positive edge,
  M_3^(0)+2h ≤ # true 230 with zero positive edges,
  M_3^(1)    ≤ # true 230 with one positive edge.
~~~
Here M_3^(i) counts the mixed pairs whose two private negative sites blind to both common positive roots are adjacent exactly when i=1. Together with 2M_4≤G232 this yields, for the actual number U of graph nonedges not covered by any ordinary same-shore pair of the chosen ordinary family,
~~~
                  42F − U ≤ G230 + G232.
~~~
No rank-specific closed formula for U is needed. No conclusions of existence or exhaustion are intended.

The [mixed diagonal invoices](../2027-01-02-mixed-four-232/README.md) supply one 230 per M_3 and distinguish the two positive graph types. The [unmarked Fano square invoice](../2026-12-31-fano-230-unique/README.md) supplies two per h; its private sites are both blind to the opposite arm in the heavy case and all such Fano pairs are [heavy in every rank](../2026-12-31-fano-four-no-cheap-edge/README.md). Thus the Fano square invoices have independent positive sets. We only need to prove that neither stock can reuse the other.

Orient at the positive two-point root pair in either construction (reverse both Fanos in the old Fano notation). A common target would have the form
~~~
       Z=c_R−f−d = c_T−g−k ,
~~~
where f,g,k are Fano, d ordinary, f·d=3, g·k=4. In each presentation the four positive coordinates of Z are the two isolated positive roots and two private negatives, one in each source, both blind to the root pair. If R=T then g·(f+d)=18; this is at most eight unless f=±g, in which case it is ±17, still impossible.

The original Fano f cannot agree with g or k as an unoriented axis even for different marks. Indeed f·(g+k)=3+7Σ_T f; this ranges from −11 to 17, incompatible with ±18. Therefore all cross entries have absolute value at most four. If R and T share one site, the other T-site is private and vanishes on one of f,d. Their two row sums against g+k are 3+7Σ_T f and 5+7Σ_T d, so one exceeds eight. If they are disjoint, T is precisely the pair of private negatives on the mixed source. Choose the point of T where the Fano f is negative and the point of R where the Fano g is negative. They are nonadjacent since both root vertices are isolated in the four positive sites. On both selected points f,g have opposite signs, and the two points lie on different f-shores. This is impossible: a Fano pair intersects at only one point at angle one, in an edge at angle two, or in an alternating square at angle four. The all-rank support and angle references are in the mixed paper. This proves the common charge budget.

For the final inequality count 42 diagonals per Fano. An unordered pair counted by h shares exactly two such diagonals; no other Fano pair shares any. The union of the Fano diagonals has size at least 42F−2h by the two-term inclusion-exclusion bound. At most U of this union are not ordinary-covered. Each covered diagonal is counted at least once in M_3+2M_4 by the all-rank [mixed overlap identity](../2027-01-02-mixed-angle-one-wedge/README.md). The common charge budget and 2M_4≤G232 now give the claim, with no assumption on multiple diagonal occupancy. 
