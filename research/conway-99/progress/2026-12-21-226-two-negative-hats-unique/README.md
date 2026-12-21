# Two negative hats in a 226 fiber force a 026 at any collision

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), fix a physical nonadjacent positive pair P and its opposite square diagonal H consisting of its two common neighbors. Among genuine charge-two norm-26 fields positive exactly on P and negative on **both** of H, there is at most one if unit026 is absent. Without any shell-absence assumption, any two distinct such fields must exchange exactly six negatives from the near P-wings and seven from the fifty-one sites far from both diagonals. In particular their difference is a true 026. The remaining parameter (6,7) is not asserted realizable. No rank, automorphism, or triangle assumption is used. The theorem does not cover one-negative-hat 226s.

Write M for the four distinct caps of the four square edges, A for the twenty sites meeting only P and B for the twenty meeting only H, and D for the 51 sites meeting neither. An exterior point meets at most one vertex of either diagonal, hence any meeting both is a cap. A negative vertex of a 226 has as many negative as positive neighbors. The two negative hats each have negative degree two. A negative neighbor of such a hat cannot be dark with respect to P (it would have degree zero in the negative shore), or be the other hat (the hats are nonadjacent). It is adjacent to one positive, so it must be one of the two cap neighbors. Therefore every cap is negative and its only negative neighbor is its corresponding hat. No two caps are adjacent. The field has no negatives on B because the hats have exhausted their two negative neighbors. On A there are eight negatives T (four on either P-wing) which induce a matching, and on D there are ten negatives L all isolated in the negative shore. T and L both miss M. Distinct fields on P in this profile differ only in T,L.

Each cap meets one point in A and one in B: with either square corner not adjacent to the cap, it has two common neighbors, one being the adjacent square corner. The other must lie on that opposite private wing and cannot be another cap. The remaining ten neighbors of each cap are all in D. Cap pairs sharing a corner have at most one common dark neighbor; opposite cap pairs have at most two, for a total at most eight. Thus their dark-neighbor union has size ≥40−8=32, and all possible L lie in the same set D₀ of at most nineteen dark points missing every cap. Write a,d for the one-sided exchanges of T,L between two fields. Then 0≤a≤8, 0≤d≤9.

**Small exchanges.** If r=a+d>0, the signed-unit neutral difference has shores X,Y of size r≥7 (opposite degree ≥4 and a positive-pair codegree bound gives 2 binom(r,2)≥6r). Orient X as the negatives of the first field u lost from the second, and m=e(X)=e(Y). The midpoint
```
 c=u−(A_graph 1_X−3·1_Y−1)
```
has charge r−7 and norm 2r²−25r+81−14m. Indeed the bracket has charge 9−r and cost 2r²−25r+99−14m by the [symmetric midpoint computation](../2026-12-20-conway-337-common-pair-midpoint/README.md). Its product with u is 22, since (A_graph u)(x)=0 on X, u=0 on Y, and sum u=−22. At r=7 the nonnegative candidate norm is four, impossible for a neutral field by the neutral minimum fourteen (zero cannot have cost four); r=8,9,10 give charge 1,2,3 and upper costs 9,18,31, each less than eleven times the charge. Thus r≥11. There are only 28 pairs (a,d) in the remaining box.

**Colored-star incidence test.** Keep the following twelve disjoint groups, numbered 0 through 11:
```
P, H, M, B, A00,A01,A10,A11, D00,D01,D10,D11.
```
The last two bits are membership in the two fields' T or L. Their populations, in the exact order displayed, are
```
(2,2,4,20, 12−a,a,a,8−a, 41−d,d,d,10−d).
```
For the star of any vertex x, its row p is the vector of its neighbor counts in these twelve groups. The rows allowed by the following constraints form an explicit finite superset of every physical star. A P corner sees two H, two M, ten in A; four of those ten belong to each field's T. An H corner sees two P, two M, ten B. A cap sees one P, one H, one B, one A00 and ten D00. Put k=p_M for any remaining vertex. According to its type, its coarse row is:
```
source      p_P p_H p_M   p_B   Σ_A p   Σ_D p
A            1   0   k    2−k   3−k    8+k
B            0   1   k    3−k   2−k    8+k
D            0   0   k    4−k   4−k    6+k.
```
For instance an A-site has a private mate in its P-wing; its two common-neighbor slots with the other P corner give two more A-or-M sites. With each H it already shares the nearer P corner, so its total B-or-M count is two. On D all four corners have two common neighbors, counting each cap once on either side. A member of T or L in *either* field has k=0. If d=9, L∪L′ has nineteen sites and exhausts D₀. Equality in the cap-union bound also precludes a dark vertex seeing three caps: in the inclusion–exclusion inequality |union|≥Σ|N_i|−Σ|N_i∩N_j|, every site of cap multiplicity ≥3 gives strict slack. Thus D00 has k≥1 and every D site has k≤2 in this case.

Within a row let α_i,λ_i be the numbers of neighbors in T_i,L_i. At any vertex on T_i the only permitted values are (1,0), and on L_i they are (0,0), since its negative neighbors have already been accounted for. At a zero site the 226 row equation fixes λ_i=5−k−α_i on A, 3−k−α_i on B, and 4−k−α_i on D. The checker generates every remaining split into the four A groups and the four D groups with these margins, allowing every possible λ-overlap and forbidding use of more vertices of a class than physically available (exclude x itself). No unproved graph-isomorphism reduction or floating feasibility assertion enters the replay.

For a physical graph, summing counts over these stars must recover each population S_i. Undirected-edge symmetry and A_graph²=12I−A_graph+2J also give, with g(x) the group of x,
```
Σ_x ([g(x)=i] p_j(x)−[g(x)=j] p_i(x))=0                     (i<j),
Σ_x (p_i(x)p_j(x)+[g(x)=i]p_j(x))=2S_i S_j+12 S_i[i=j]      (i≤j).
```
For each of the 27 cases except (6,7), supplied integer coefficients combine these equations and the population equations into a strict contradiction: the target is positive but the coefficient of every allowed star is nonpositive. Run `python3 verify.py` with standard Python. It regenerates 6,371 candidate stars over the 27 cases, verifies every coefficient and every target exactly, and asserts case coverage. A witness for (6,7) is neither needed nor claimed.

**Independent replay.** The standard-library verifier regenerated all 6,371 integer colored stars in the 27 excluded branches. Coverage leaves only exchange sizes (6,7), which imply a true 026, not a concrete example. See [the separate zero-hat uniqueness theorem](../2026-12-21-226-zero-hats-unique.md); neither theorem bounds the one-negative-hat case.
