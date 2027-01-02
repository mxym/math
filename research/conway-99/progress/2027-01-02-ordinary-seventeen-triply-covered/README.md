# A majority of the stations are triply covered in a coherent seventeen

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2), let seventeen ordinary 016 axes be orientable so that every mutual product is +2. At least **51 of the 99 vertices** belong to at least three of the selected axes. No modular rank, Fano condition or missing shell is assumed. In particular any two such families have at least three common triply covered vertices. For the two perpendicular seventeens forced at the rank-42, D=34 endpoint, these vertices have loads (3,3), (3,4) or (4,3), by the real residual diagonal. This does not exclude D=34.

Complete the coherent signs at unoccupied sites arbitrarily and reverse the whole orientation, if needed, to have positive sum L. At a site x let m be the load, e the sign, d the number of oppositely signed neighbors, and q=9−d. Write K=Σq. [The seventeen-axis sign-cut calculation](../2027-01-02-ordinary-orthogonal-eighteen-seventeen/README.md) gives sixteen candidate (L,K) before the present refinement. [The six-site cap and its marked flags](../2027-01-02-ordinary-seventeen-site-load/README.md) give the local one- and two-vertex necessary conditions used below. All are independent of a Fano axis and of rank. All site duals use the two conserved, separate-shore moments from Cᵀdiag(e)C=0 for the unsigned incidence C.

**Counting the majority.** The values m=0,…,6 have weights w=(5,2,0,0,0,1,3). The indicator of m≥3 is w(m)−(m²−7m+10)/2. Since Σm=272 and Σm²=816, the required number equals exactly 49+Σw. The next table gives rigorous lower bounds on Σw; × means the cut cannot occur.

| L | K: lower bound on Σw |
|---|---|
| 1 | 3: ×; 7: 19; 11: 11; 15: 7; 19: 4; 23: 2; 27: 4 |
| 3 | 7: ×; 11: 12; 15: 7; 19: 4; 23: 2 |
| 5 | 15: ×; 19: 6; 23: 4 |
| 7 | 23: 8 |

**Reciprocal counting.** First remove individually impossible site types (m,d,e) with exact prices on all remaining other-site flags. A simultaneous removal never assumes any other removal in the same round. Writing g(x) for the ten global station statistics, T for their total, r(x,y) for the twelve contributions of an actual distinct y at a marked x, and D(x) for their sum over y≠x, a rooted instance has target (T−g(x),D(x)). The entries are spelled out in geometry.py and in the cited marked-site derivation.

In the second stage each actual vertex of type x pays one column with global part g(x), and negative local part −(T−g(x),D(x)) in x's chosen group. Each actual *unordered* pair x,y pays one column with both positive incidence parts (g(y),r(x,y)) and (g(x),r(y,x)) in the corresponding groups. The two parts are both present even if the two types coincide. Thus the total column vector is (T,0,…,0). The groups consist either of identical (m,e) or of identical (m,d,e). A price P with P·column≤s w(m) on vertex columns and ≤0 on pair columns gives s Σw≥P·(T,0,…,0). The checker performs these comparisons as exact Python integer dot products and takes the integer ceiling once. The reciprocal system does not assume all formal columns can occur on the same graph.

For two perpendicular buckets, the diagonal after removing their real spans is nonnegative, giving 56−9(m+n)+(3/8)(m²+n²)≥0. This excludes the rest of the possibilities when 3≤m,n≤6. Independently of any orthogonality, the same table yields at least 49+b₁+49+b₂−99 common triply covered sites for cuts with lower bounds b₁,b₂.

Run `python3 -IB verify.py` (standard library). All 16 original cuts, 468 rooted removals, and 13 remaining reciprocal prices are regenerated and tested on 90,890 columns.
