# A pointwise bound on the actual 337 short forest

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), at any eligible slot s=(p,Q) write M for the four mates and T for the remaining six neighbors. Let n be the number of actual 337 fields at s, r(b,c)=||b−c||²/2, and c_t the number of components of the graph r≤t (zero if n=0). The graph-rank and shell inventory may be arbitrary.

The mandatory p-star projection of b (equivalently undo the constant shift in 1dc6b5c8) is

    v_s = d_p + (3D_Q+D_M)/8.

It agrees with b on p and all fourteen neighbors, has far values −3/4,−1/2,−1/4,−3/8,−1/8,0 on the parent types QQ,QM,MM,QT,MT,TT of respective sizes 6,12,6,24,24,12. (The 4 excluded mate pairs Q,M leave 12 QM.) Its squared norm is 43/2 and b−v_s has squared norm 31/2; this follows by expanding the displayed station vector, or from the cited p-star projection. For k fields put y_i=b_i−v_s. Then 2Σ_{i<j}r_ij=k²(31/2)−||Σy_i||².

Four fields require residual squared norm at least 12 from the 48 QT/MT half entries at 4v_s, so their six distances sum ≤118. In particular c_19≤3. Five fields require residual squared norm at least 15/2: multiply the six far values by 5 and sum the per-coordinate squared distances to the nearest integer. The six class contributions are 3/8,3,3/8,3/8,27/8,0. If all ten distances were ≥19, equality would be necessary. But choosing nearest integers has maximum total far sum −126: QQ forces −4, QM ≤−2, MM −1, QT −2, MT −1, TT 0. Five actual fields have far sum −120, because each has one far positive and 25 far negatives. Hence c_18≤4 (one representative in each of five components would contradict this result).

If c_19=3 select x,x′ from one component and y,z from the other two. The four-field bound implies r(x,x′)≤18 since the five other pairs all have r≥20. Thus c_18=c_19=3 and each group is actually a pairwise ≤18 clique. More precisely if the two triples (x,y,z),(x′,y,z) have totals 60+σ,60+σ′ then r(y,z)≤20+min(σ,σ′), so r(x,x′)≤18−max(σ,σ′). In a pure-62 three-component slot all within-group pairs have r≤16; in a pure-63 one all have r≤15. Statements about a singleton are vacuous.

Choose an actual spanning forest greedily in increasing r up to 19. Its edge counts f_19 (all forest edges) and f_18 (its edges of length ≤18) equal n−c_19 and n−c_18. If c_19≤2 then c_19+c_18≤6; if c_19=3 then equality is already proved. Consequently,

    f_19+f_18 ≥ 2 max(0,n−3).

Even a very short edge counts only twice, not 20−r times. Sum over occupied slots: for b true 337s, b_bad=b_1+2b_0 lost ends and O occupied 337 slots,

    Σ(f_19+f_18) ≥ 2 max(0,2b−b_bad−3O).

In particular if b=100,000 and all 200,000 ends qualify, then ≥67,360 actual slot-forest units are required, as opposed to only the unweighted bound ≥33,680 edges. More generally in a 337-only retained ledger with R′−b≥b−55,440 one has R′−b=b−b_bad−O, so b_bad+O≤55,440 and the same ≥67,360 holds without assuming b_bad=0. These are real slot-marked forest units; the same unordered pair might occur in its two eligible slots. No formal counts have been interpreted as a graph.

**Equality certificate in the 2+2 split.** When c_19=2 and c_18=4, the four ≤18 components may split between the two ≤19 components as 2+2 or 3+1. Only in the 2+2 case below: choose one field from each of the four groups. The four cross distances are ≥20 and the two within-pair distances ≥19, hence total ≥118. Equalities hold throughout, for every choice; all six cross-group pair distances are constant for their specified group pair. The actual integral neutral vector

    Z=2Σ_{i=1}⁴ b_i−8d_p−3D_Q−D_M

has squared norm 48. It is blind on N[p]. Its entries are odd at all 48 QT/MT far sites and even elsewhere, hence precisely ±1 on these 48 and zero off them. Its positive and negative shores each have size 24. Since AZ=−4Z, at each parent the six RT entries (for a parent in Q∪M) or eight RT entries (for a parent in T) have zero sum. Thus the signed far matrix is a genuine 8×6 array with three of each sign in each row and four in each column. At fixed s each Z uniquely recovers the four chosen fields: cross-group inner products are constant, so differences of two solutions in distinct groups are orthogonal; their sum would vanish, forcing every difference to be zero. At a fixed p, the zero/nonzero bipartite far graph of Z itself recovers the 8-side Q∪M and its complementary 6-side; at most 16 choices of Q orient the four mate edges. Hence the product of the four component sizes is paid injectively at s, and ≤16 times per fixed directed (Z,p) among all eligible orientations. This argument does not exclude the 3+1 split or convert a stock of raw neutral 048 into a bound on this genuinely marked subtype.