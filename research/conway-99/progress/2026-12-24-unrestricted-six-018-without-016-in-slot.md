# Unrestricted rank 38: every seven 018 fields in a slot contain an actual 016 difference

Zhang, Yongxian

This is an independence bound inside an arbitrary slot, not an absence assumption on the whole graph. At arbitrary host rank the corresponding bound is seven: among any eight different 018 occupants there is a true 016 difference. At Seidel rank 38 over F7 the bound is six.

Let m distinct oriented true 018 fields all have positive root p and identical four negative neighbors Q. Write t_7,t_8,t_10 for the number of their unordered pairs at products 7,8,10. These are all possibilities by the all-rank four-shell theorem (9f9132db) and the completed product-9 exclusion (aa277612). Product 10 has true unit norm-16 difference. If F is the sum of these m fields, its squared norm is exactly 8m²+10m+4t_10−2t_7; 5m² of this lies on the closed neighborhood of p.

## Six groups of far coordinates

The 14 neighbors of p form seven disjoint mate pairs. Write M for the four mates of Q and U for the six other neighbors. Each of the 84 vertices far from p corresponds bijectively to its two distinct, nonmate parents in the neighborhood of p. In the six types QQ, QM, QU, MM, MU, UU there are exactly 6,12,24,6,24,12 such vertices respectively. (The forbidden mate pairs remove four from QM and three from UU.) Write A,D,X,B,Z,C for the sums of F on these six sets.

For one true 018, each q has total neighbor sum 4, of which p supplies 1: its far row sum is 3. Each mate of Q has far row sum 0 since it sees p and q on the inside; the six others have far row sum −1 since their only nonzero inside neighbor is p. Summing over the three parent classes in all m fields gives exactly
 2A+D+X=12m,   D+2B+Z=0,   X+Z+2C=−6m.
Every field uses at least four QQ labels positively (twelve Q contacts on eight nonroot positives), and cannot be negative at a QQ label by independent negative shore. Hence A≥4m.

## Two explicit integer supporting lines (no optimizer)

For any integer x and integer k, x²≥(2k+1)x−k(k+1). On the six classes use the consecutive slopes (2k+1,3,1,1,−1,−3), i.e. parameters (k,1,0,0,−1,−2). The total additive subtraction is 6k(k+1)+48. Substituting the three equations and A≥4m, for k≥2 the far squared norm is at least
 (2k−4)A+39m−6k(k+1)−48 ≥ (8k+23)m−6k(k+1)−48.
In particular every actual subset of m occupants satisfies
 4t_10−2t_7 ≥ (8k+13)m−3m²−6k(k+1)−48.
For m=8 take k=5: the far cost is at least 276 versus at most 272 if t_10=0. For m=7 take k=4: the two numbers are both 217, so t_10=0 would force t_7=0. For m=6 take k=3: the numbers are 162 and 168, implying t_7≤3 in a subset with t_10=0. These supporting values are even the minima in the unrestricted six-total integer relaxation: example (A,D,X,B,Z,C) targets respectively (32,12,20,4,−20,−24), (28,12,16,0,−12,−23), (24,12,12,0,−12,−18), filled within each category as equally as possible. They are not actual graph constructions.

## Mod-seven final step and the collision price

The ordinary integral neutral eigenlattice E=ker_Z(A_graph+4I) has rank 44 from the SRG spectrum. Its reduction has dimension 44 (the kernel is a primitive sublattice). Its sum of coordinates vanishes. On the sum-zero space M=3I−A_graph is half the Seidel matrix modulo seven, and the all-ones vector is killed by the mod-seven Seidel matrix and is nonisotropic since 99=1 modulo seven. Under the rank-38 assumption M therefore has rank 38 on the sum-zero space modulo seven. The reduction of the integral sum-zero space is all of the finite-field sum-zero space; M applied to an integral sum-zero vector is in E by the adjacency quadratic identity. This 38-dimensional image is orthogonal to every reduction of E since M acts as 7I on E. The ordinary Gram form on the reductions of neutral fields thus has rank at most 44−38=6 (congruence, not an assertion about their ordinary real rank).

If seven such fields had no true 016 difference, the preceding equality would make every pair have product eight. Their actual Gram modulo seven would be 3I_7+J_7, of full rank seven: J²=7J=0 over F7 and 3 is invertible. This contradiction proves the claimed six bound. At any rank a subset of eight already contradicts the integer bound without reduction.

For a whole occupied slot of size m, join two fields if their difference is true 016. Its independence number is at most six at rank 38. Turán's theorem on the complement gives at least β(m,6)=6·binom(floor(m/6),2)+(m mod 6)floor(m/6) such edges. Sum over all slots, including empty ones, to obtain Σ β(m,6)≤43 L016 using the all-rank actual unrooted 016-line ticket price 8f38e22. No other marking family is excluded in this inequality. It prices crowded slots; it does not by itself prohibit all repetitions or all rank 38.