# An actual width-22 midpoint at high density: six, one, then none

Zhang, Yongxian

Assume the rank-38 seven genuine families {016,020,121,125,127,226,337}. Fix disjoint true 022 axes f,g on 44 sites U. In the [physical disjoint-pair price](https://github.com/mxym/math/commit/3cce5bc07856ad306f1842e86f9e1b173198e005), each 11-shore of f spans m edges, each shore of g spans n, each of the four between-shore pairs has e edges, and j=m+n+e ranges from 7 to 21. This is a parameter of the pair of axes, not a count of 337s. Here the number of genuine rectangular midpoints on U, **over all actual positive pairs combined**, is
```
j=15: at most 6, or at most 5 when a pair of midpoints realizes a Fano difference;
j=16: at most 1;
j=17,...,21: zero.
```
This does not exclude pairs of disjoint axes whose union has no midpoint. A weighted-clique calculation consuming these actual prices gives the following global upper bounds for R_(11,11), counting each radius-eleven by radius-eleven 337 rectangle once.

|S, the number of nonliteral original 123s|Allow any Fano on the seven-family face|No actual Fano|
|--|--:|--:|
|0 (at most 334 actual 022s)|1,762,144|1,674,204|
|1 (at most 223 actual 022s)|785,521|746,320|

### One real midpoint has three different exterior populations

Outside U use k=|N(x)∩U|/2. Within U the degree is 4+2r. As previously proved,
```
Σ_U r=4j,    Σ_out k=220−4j,    Σ_out k²=880−18j−Σ_U r².
```
A real midpoint has exterior coefficients y=1_P−1_C: P is a nonadjacent pair, C is the set of 13 fixed negative sites, and the other 40 sites O are fixed zero. Including the moving sites, the midpoint is M=y−1_U/2, the mean of opposite genuine 337s, so (A+4I)M=−6·1. The root heights k_u,k_v are at most four and K=k_u+k_v≥5 by the [two-cap root theorem](https://github.com/mxym/math/commit/f7f5f73090df385021ce0e126c259897dbdd8094). At each site of U the equation gives |N(x)∩C|=2+|N(x)∩P|−r. Summing and dividing by two gives the actual k-sums
```
P: K,         C: 44+K−2j,          O: 176−2j−2K.
```
If H(v,s) is the minimum sum of squares of v integers of total s (use the two consecutive integer values about the mean), the slack is at most
```
B=880−18j−H(44,4j)−k_u²−k_v²−H(13,44+K−2j)−H(40,176−2j−2K).
```
For j≥17 even the largest B is negative, respectively −4,−14,−24,−38,−54. At j=16 the only live root-height profiles are (3,4),(4,4) with B=2,6. At j=15 the respective nonnegative entries are (2,3):2, (2,4):6, (3,3):8, (3,4):12, (4,4):16.

### Two midpoints see the same low set

At j=15 or 16 the balancing heights of C are 1,2 and those of O are 3,4. Relative to the balanced squared sum, each C site contributes (k−1)(k−2), each O site contributes (k−3)(k−4). Write L={k≤2}, common to every midpoint. Let p=|P∩L|. Each high C and low O costs at least two, and a C site of height four costs six instead of two. Therefore, for any comparison midpoint with root pair P′, if t4 counts its height-four roots in C,
```
|C △ L| ≤ B/2 + p − 2t4.
```
Indeed the other low sites missing from C are precisely the low roots. At j=16 every root is high and |C △ L|≤3. For two different midpoints the neutral integral difference y−y′ has squared norm
```
|P △ P′| + |C △ C′| + 2(|P∩C′|+|P′∩C|).
```
This is at most 4+6+8=18. A neutral integral field of square ≤20 cannot have a double: subtract a signed station at that coordinate to get absolute charge one and square ≤20+23−28=15, below the known charge-one minimum 21. There are therefore no crossed root/negative sites, giving squared norm ≤4+6=10, below the neutral minimum 14. This proves uniqueness for j=16.

At j=15 apply the displayed symmetric-difference bound in both directions. The 2t4 contributions cancel in the square-norm upper bound. Each root profile has at most u roots of height ≤3. For every one of the five live profiles, B/2+p+2u≤8. Thus any two midpoints are at squared distance at most 4+8+8=20. The same station argument forbids all doubles. The only nonzero squares are now **14,16,20**: true 018 is absent and the floor is 14. All distances are genuine signed-unit differences.

At most one unordered pair of midpoints in this set has difference of square 14. There is at most one genuine Fano line on the [seven-family face](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415). Two edges in a common direction h cannot share just one endpoint because all the M have fixed squared norm 26. Orient two disjoint parallel edges as M,M+h and M′,M′+h. Then M−M′ is perpendicular to h. The crossed difference has square at least 14+14=28, contrary to the diameter 20.

### Enumerating the entire finite four-space, not a fixed root sample

For the original rank-38 quadratic residue space use the [six-dimensional square-determinant description](https://github.com/mxym/math/commit/5065c5800267bbfb8f4c91047ba75bc6056f60ea) and the [native neutral minimum 28](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387d). A station d_x=(3I−A)e_x is native of charge one, norm 23 and product 7v_x+2a with a charge-a field. Choose one common site x in U. The integral field T=2M−6d_x has charge zero, norm 104+36·23−12·5=872≡4 mod7. Indeed 2M has charge six and value −1 at x. It is orthogonal modulo seven to f and g: 2M has constant value on their supports, and station pairing with neutral fields is a multiple of seven. The axes f,g have product zero and norm 22≡1; their orthogonal complement is nonsingular of dimension four and square determinant, so may be coordinatized as the sum of four squares over F7. Equivalently diagonalize; two equal nonsquare entries can be replaced by square entries since every nonzero field element here is a sum of two squares.

Two T's have squared difference four times the ordinary midpoint distance squared. Thus ordinary 16 and 20 give inner products 0 and −1, respectively; exceptional 14 gives product four. Distinct T's are still distinct modulo seven: the exceptional difference is twice a real Fano field, which cannot be native by the neutral native minimum; the other two norms are nonzero modulo seven.

There are 336 four-vectors of norm 4. Normalize any first point to (2,0,0,0): either its difference from or its sum with the target has nonzero norm, and reflection in that vector, followed by negation if required, gives an isometry. Among its 84 ordinary neighbors (products 0 or −1), a direct exhaustive Boolean clique search gives maximum five. If the exceptional pair occurs, normalize its first endpoint. There are 48 possible distinct second endpoints of inner product four; for *every* one the clique number on the ordinary common neighbors is only three. All other points in that case must be ordinary neighbors of both, with ordinary pairwise products. This proves the respective absolute bounds 6 and 5. The verifier examines all four-tuples over the field and branches on including or removing each eligible vertex, with only the elementary remaining-cardinality bound.

### Actual global price by exact triangle optimization

Use nonnegative weights equal to the actual number of midpoints for each physical pair of axes. As in the preceding global theorem, maximizing Σ w_ij p_i p_j over probability masses reduces to a clique of positive-weight pairs by moving the mass of any nonedge to a single endpoint. There are at most four axes in that clique. The four-clique condition is **six paid edges**, not just four disjoint directions. We already know its six j's total at least 92+2Σm_i. Since they now all satisfy j≤16, Σm_i≤2, and at most two of its six edges can have j≤14. Their graph is bipartite, with weighted pair-mass at most 1/4; on all other edges the price is at most six. Even allowing 52 on each of the two, the objective is at most 6·3/8+(52−6)/4=55/4. A two-point clique costs at most 52/4.

On a three-clique retain all actual j∈[7,16], with sum ≥33, increased to ≥36 if the three supports avoid a single actual Fano. For a usable pair with j≤14 the earlier paper gives
```
w ≤ floor min((330−4j+z)/6,(440−3S+Q+4z)/12),
S=220−4j,  Q=880−18j−H(44,4j).
```
Here z counts the eligible Fano-site height-three exceptions. If not all three supports avoid the Fano, at most one edge can use them. If they all avoid it, each of the fourteen Fano sites may pay only two of the triangle edges (the sum of the two individual heights must be odd). Thus the three z's are bounded coordinatewise by (14−a,14−b,a+b) for some nonnegative integers a,b with a+b≤14. For j=15,16 use the new bounds six and one instead.

For three edge prices a,b,c the maximum of Σ w_ij p_i p_j is max(a,b,c)/4 if twice the largest price is at least their sum. Otherwise it equals abc/[2(ab+bc+ca)−a²−b²−c²], by the elementary stationary equations and checking the three boundaries (the interior weights are proportional to a(b+c−a), b(a+c−b), c(a+b−c) up to assigning each weight to the opposite vertex). Enumerating all three densities and exceptions, the exact maximum of the relaxation is **1936/129 without Fano and 2401/152 generally**. The corresponding integer cap triples are (47,44,44) at densities (9,12,12), or (49,49,44) at (11,11,14). They need not coexist in a graph. Multiply the respective constants by the square of the real physical inventory L022 and round down to obtain the table. This no longer uses the 144-draw bound. Neither R nor a root pair is a replacement for the single short-source lower bound.

Run `python3 -I -B verify.py` for the exact integer populations, finite orthogonality graph and rational optimization.
