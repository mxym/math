# At most four signing triangles on one actual native 028 A2, across unsigned supports

Zhang, Yongxian.

On the rank-38 last-seven palette, fix one physical A2 of unordered native signed-unit 028 lines used by an exchange-25 signing triangle from a support U having at least four positive pairs. There are at most **four realizable signing triples on this A2 across all such U**, without multiplying by the number of 022 fields. Combined with the [true 022 pair inverse](https://github.com/mxym/math/commit/d468ea06158fdf5114887f443d4d76ca588ed62d), if s_U counts sign-lines then
```
   sum_{U with >=4 positive pairs} binom(s_U,3)
     <= min(4 A, (4/3) E)
```
with A the number of *actual* used native 028 A2 triples and E the number of eligible pairs of true 022 lines. It is not valid to replace A by the number of individual native 028s. This refinement alone does not decide the palette, nor price supports with only two signings.

## Fixed private arms and variable common core

The [four-midpoint theorem](https://github.com/mxym/math/commit/1f3ed6a8b1e21216b0a1e7858724f8488959e4f1) orients all w on U to the same norm-one residue. Their half-sums on the three pairs of signings are three true 022s; their pair differences are the half-differences of the original signings and so are true native 028s. At any of the 50 sites of U check the three signs: if all agree, all three 022s have that same signed value, and otherwise exactly ONE half-sum is nonzero. Since each pair of 022s has product eight, the common core c has precisely eight sites; the other 42 split into three signed arms u_1,u_2,u_3 of fourteen each, pairwise disjoint. The 022s are c+u_i. Their three pairwise differences are u_i-u_j, an actual A2 of native lines (norm 28, with inner product 14 on the two differences with the same initial index).

Conversely a used physical A2 specifies the three signed private arms up to common sign and permutation. Orient and label two lines as u_1-u_2 and u_1-u_3 of product 14, with the third line their difference. On their intersection they must have the same value u_1, and on their respective exclusive parts are -u_2 and -u_3. These three sets are disjoint. Other ways to label and sign the three root directions amount to permutations and common reversal. Keep one choice throughout. All remaining true signing triples therefore give distinct signed-unit 8-site vectors c_i on the other 57 sites, with all three c_i+u_j neutral. Each c_i reconstructs all three signs and their support. If U is fixed as well there cannot be two such completions: the support of c_i is forced to U minus the arms, and two different signings with the same eight-site support would have a nonzero neutral half-difference of norm at most eight.

Distinct c_i have product <=1, since c_i-c_j is a nonzero integral neutral field, with square 16-2(c_i·c_j)>=14. Equality of the product to one produces an actual Fano (norm fourteen). In the seven palette distinct genuine Fano lines are all orthogonal: [the Fano angle theorem](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md) leaves only absolute angles 1,2,4; the first two force an absent true 024 and the last an absent true 230. Its linked no-three-orthogonal result then gives at most two actual Fano lines in the entire graph.

## A uniform positive mean; no Fano can pay twice here

For any c_i orient the whole common core as above and set M=(3I-A+J/9)/7. Its component p=(I-M)c_i is the same for all i, since their differences are neutral. Write w=p². For a positive count a in its eight sites, with L equal-sign internal edges and X opposite-sign edges, direct expansion gives
```
  w=(32+2L-2X-(2a-8)²/9)/7 >=8/7.
```
As in the [preceding actual-022 pair proof](https://github.com/mxym/math/commit/d468ea06158fdf5114887f443d4d76ca588ed62d), the opposite-edge upper bounds at smaller shore sizes 0,1,2,3,4 are 0,7,8,10,12. Equality w=8/7 occurs only for the 4+4 bipartite cube K4,4 minus a matching with no like-sign edge; otherwise w>=10/7. These finite statements are rechecked here.

A fixed Fano can occur for at most one unordered pair of c_i. Indeed if the same oriented difference appeared for another pair, their two midpoints s,t each have square (8+1)/2=9/2. The corresponding equally oriented initial corners differ by s-t, a nonzero integral neutral field with square >=14. Hence the mean of the four endpoints has square ||(s+t)/2||²<=9/2-14/4=1. Its common p component already costs >=8/7. Contradiction. Thus among any family of cores at most two of their pair products are positive.

Further put u=(u_1+u_2+u_3)/3, of square 14/3 by disjointness. Its non-M component is -p, since c_i+u_j is neutral. Every mean y of the c_i is orthogonal to u and has non-M component p. Therefore (My)·(Mu)=w and
```
  ||y||² >= w+w²/(14/3-w).
```
If there were five completions, their equal-weight mean would have square at most (5·8+2·2)/25=44/25. At w>=10/7 the lower bound is at least 35/17>44/25. Consequently every one of the five c_i would have to be a signed cube.

## The shared 56-site +3 field excludes five cubes

Let z=(A+4I)c_i, the same vector for every core. For a cube c, z equals c on its eight corners: at each corner the three internal neighbors have opposite sign. An exterior site sees at most one of either sign, since every pair from the same sign shore already uses both common neighbors within the cube. There are exactly 20 double exterior witnesses (one for each of the twelve adjacent opposite pairs and two for each of the four missing pairs). The 88 corner-to-exterior incidences thus leave 48 singleton-neighbor sites. On these z is +/-1; on other exterior sites it vanishes. So z is signed-unit of norm 56. In fact Az=3z by A²=12I-A+2J and sum c=0; it is not a neutral -4 eigenfield.

Every candidate cube c_i has c_i·z=8 (all its coordinates align with z). Each private arm u_j satisfies u_j·z=-8 since c_i+u_j is neutral and c_i·z=8. The three disjoint arms together occupy at least 24 of the 56 sites of z, leaving at most 32 possible sites for all c_i. All cubes agree in sign at shared sites, so their pairwise overlap is exactly their dot product, either 0 or 1. The preceding actual Fano count permits at most two such intersections of size one. Five cubes would need at least 5·8-2=38 different sites, more than 32. This proves the result.

Run `python3 -B verify.py` for exact arithmetic and signed-arm reconstruction.
