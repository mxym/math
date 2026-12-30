# Ten-position binary words; implications for the four-direction 226 sum

Zhang, Yongxian

Let A be the adjacency matrix of a putative SRG(99,14,1,2). For any ten-set O with A1_O even, only the following eight induced graph types can occur. This assertion has no rank, palette or 226 hypothesis; it is not a claim any type is realized.

| e(O) | induced nonisolated part | outside points seeing four sites of O |
|:--|:--|--:|
|0|empty|5|
|4|four-cycle|4|
|8|C8, C3+C5 or C4+C4|3|
|12|two disjoint four-arm stars, plus a perfect matching of their eight leaves with 0, 2 or 4 cross-star edges|0|

All other exterior points see zero or two. For the last type the 31 points outside missing O induce a 4-regular graph.

## Proof of the table

Put d=A1_O. All d_x are even. At a site a∈O, use A²=12I−A+2J to get the nonnegative excess
```
sum_{x~a, x outside O}(d_x−2) = 4 − sum_{y~a, y in O}(d_y−1).
```
Each term on the right-hand sum is at least one: its vertex is adjacent to a and has even positive internal degree. Internal degrees are consequently 0,2,4. A four-hub has four degree-two arms, no two hubs share an arm (the latter site would have sum at least 6), and hubs are nonadjacent. There are at most two hubs. An exterior site of positive degree has d≤6 by the same formula. If d=6 all six of its O-neighbors have to be internally isolated.

The common-neighbor sum over pairs of O gives
```
sum_v d_v(d_v−2)/2 = 20−e(O).
```
Every summand is divisible by four. Since there are at most two hubs and at most ten internal sites, e is one of 0,4,8,12.
* e=0: a six-hit would leave precisely two exterior four-hits. Each of the four O sites not in that six must see both four-hits, contrary to the common-neighbor cap.
* e=4: no hub (a hub and four degree-two arms already require total degree 12). The four-cycle is forced. If there were one six-hit, the one remaining four-hit must see all four cycle vertices by the local excess; opposite vertices already have two common neighbors in the cycle.
* e=8: without a hub there are eight degree-two sites. Their cycle decompositions are those in the table. With a hub there are six degree-two sites and three isolated sites. There is no possible exterior six-hit, and the interior hub leaves exactly two exterior four-hits. All three isolated sites would have to see both, impossible.
* e=12: there must be two hubs; their eight distinct arms exhaust all other points and use their remaining degrees in a perfect matching. Up to permutations within the two groups, only the number of crossing matching edges matters. The internal hubs spend the entire moment budget, so no exterior degree exceeds two.

For e=12, write H for the two hubs and D={v:d_v=2}, including all eight arms. Then A1_D=6·1_O+10−d/2−2A1_H. Hence an exterior blind site has exactly ten neighbors in D, all exterior, and its four other neighbors are exterior blind sites. There are 58 exterior two-hits and 31 exterior blind sites, by the first moment.

## Actual charge-four words

Take four genuine one-cap 226 mothers, one per direction on one physical square C; W = sum of the four minus D_C, with D_S=(3I−A)1_S. Use their [physical coordinates and four blind triangle leaves](https://github.com/mxym/math/commit/3270ec264a2f896fa33d2efd56ef602a4d043086). In particular W≤1, AW=−4W−8, sum W=−44, and the four leaves are −2, all their neighbors zero. Assume O={W odd} has size ten. A −4 would need neighbor sum 8 but sees at most four positive sites. A −3 site z would need sum 4: its four internal neighbors must all be +1 and its ten other neighbors all zero. Thus only e=12 can contain a −3, at an internal hub. If both hubs are −3, all arms are positive. Each arm sees five −2 neighbors, by the field equation. The 23 sites with W=−2 each see either two arms or none; this would give twenty nonblind and only three blind −2 sites, contradicting the four leaves.

Suppose e=12 and there is one −3. Let S be its four positive arms, A the negative arms of the other hub y, k=4−|A|, and ε=1 if y is positive, otherwise 0. There are t=4+k+ε positive sites and i=16+t sites in I={W=−2}. An external −2 two-hit cannot neighbor z: all ten external z-neighbors are W-zero. For a point x, the I-neighbor count is 4+2W(x)+d_P(x)−d_O(x)/2−[x~z]. Summing over O gives 2(i−b), where b is the number of blind I, and yields b=8−2k−3ε. Thus ε=0,k=0,1,2 or ε=1,k=0. The actual field Z=(D_O−W)/2 has charge three and squared norm 83−6t. It is integral and unit: on z it is +1; on S it is 0; on y it is −1 or 0 and on the other four arms it is +1 on A and zero elsewhere. Exterior two-hits are −1 or 0, and blind sites are +1 just on blind I, zero otherwise. These statements give genuine 359/353/347 receipts for the three population sizes, not a bound on how many of these shells exist.

If e=12 and there is **no −3**, write j for the number of positive hubs and e_P for edges on P={W=+1}. Then i=17+t. Each I two-hit sees either one positive and one negative or two positives since d_I≥0. Directly summing d_I=4+2W+d_P−d_O/2 on O and on P gives
```
sum_O d_I=8+6t+2j,   sum_P d_I=5t+2e_P−j,
two-hit I=4+3t+j,    blind I=13−2t−j,
two-positive I=2t+2e_P−2j−4.
```
Hence 2t+j≤9. By the already established lower bounds on the nonpositive and one-positive cases, a full square of weight ten cannot have t=0 or 1; in particular t=2,3,4. The lower bound also follows directly here from nonnegativity of the last expression when t≤1. Now Z=(D_O−W)/2 has norm 75−6t and is genuine 363/357/351. Its positive shore comprises exactly the 8−t+j negative arms and the 13−2t−j blind I; positive edges form a submatching of the four arm-mate edges. The blind I are isolated on this positive shore: they have no neighbors in O and no neighbors in I. These are charges/costs of actual fields, not original-221 stock limits.

In this last case fixing an actual Z and unordered hub pair recovers at most one W. Indeed the hub signs are fixed by the Z values there, and all negative arms A are precisely the Z-positive neighbors of the hubs. If two words had different O, they share at least the two hubs and 8−t+j negative arms. Any nonzero binary word has size ≥8 (same pair count, 7n≤n(n−1)−e); equality is an independent octad with every exterior point having degree at most two into it. Therefore different O would force t=4,j=0, intersection exactly six and symmetric difference an octad consisting of the eight positive arms in the two words. A hub with a fixed number p of positive arms sees 2p members of this octad, so each hub has p≤1, contrary to t=4. For fixed O, 2Z=D_O−W fixes W. This inverse is marked by the hub pair; it is not an unmarked shell bound.

Run `python3 -B verify.py` for an independent standard-library audit of the degree-moment cases, all 105 arm matchings and the positive/negative sign budgets.
