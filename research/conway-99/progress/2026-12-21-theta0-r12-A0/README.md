# No clean triangle-free 337 exchange 12 with disjoint private zero sets

Zhang, Yongxian

**Theorem.** Suppose two distinct signed-unit 337 fields b1,b2 in a hypothetical SRG(99,14,1,2) share their positive pair p,q. Assume both have no all-negative triangle, both common neighbors of p,q are negative in both fields, and neither positive of either field occurs on a triangle with two zeros. If their negative exchange is 12, then in at least one of the two private 12-site decks a site is zero in both. In particular this holds under global absence of unit026. The excluded actual profile is A=0 (both private omission pairs disjoint); this uses no rank or coeligibility hypothesis, although at rank 38 exchange 12 is indeed coeligible. Other A profiles are not excluded by this proof.

## Colors and the necessary geometry

Write B1,B2 for the indicator of the negative set of either field, and P,Q for the neighbor indicators of p,q. Colors are the two roots, the two common neighbors C, the four negative-membership words 00,01,10,11 on each private deck, then the same four words on the far 71 sites. In this exact order their sizes are
```
p,q,C, P00,P01,P10,P11, Q00,Q01,Q10,Q11, F00,F01,F10,F11
1,1,2,   0,  4,  4,  4,   0,  4,  4,  4,  50,  4,  4, 13.
```
Indeed each clean field chooses eight private negatives on each deck and seventeen far. Disjoint omissions force four joint private negatives per deck; the shared negative shore has size 35−12=23, leaving thirteen common far negatives. The two common neighbors are nonadjacent and share precisely p,q, so no other vertex contacts both. No pair of neighbors of one root can make a triangle with any third vertex other than that root, since an edge has a unique cap. And no triangle may consist of an old positive and two of its zeros, or of three negatives of either old field.

One short fact justifies the same-sign-neighbor filter in the checker. The difference f=b1−b2 is signed-unit neutral of norm24; each of its sign shores induces a matching. For a triangle on one sign, orient it as positive. Subtracting f from the station sum of the three vertices would give charge3 norm 39+24−42=21, below the absolute-sum floor33. An induced three-vertex path on one sign would instead give charge3 norm 53+24−42=35, positive at both endpoints. Every charge3 norm35 field has at most one positive coordinate: the excess over the absolute sum33 is two, so the only other option is a single −2 and otherwise nonpositive units; adding its station gives charge4 norm42 below the signed-sum floor44. Thus both triangles and paths are impossible on a sign shore.

For a nonroot center of a given color let x,y be its indicators of adjacency to p,q. The two rooted-neighborhood counts are 2−x and 2−y by the SRG common-neighbor condition. Counts of negative neighbors in the two fields are 6+x+y−4 B1 and 6+x+y−4 B2 by the actual row equations. Choosing zero or one neighbor in C now fixes the total numbers in each private deck, and the four far word counts are determined after choosing their common-negative count. These exact integer margins give `degree_vectors`. The root's vector is fixed directly. The generator pairs all fourteen neighbors for each admissible center, in nondecreasing partner order on repeated colors. For every actual vertex at least its own physical pairing occurs among these enumerated types. The listed tests only remove impossible triangles, profile sizes, edges, and sign-shore degrees; fictitious local stars may remain.

## Exact linear certificate

For each vertex type form the following integer column. A count row records its central color. An edge row for colors i<j records d_j at center i and −d_i at center j. For an unordered triangle word t with smallest color u and another color j, put `t.count(j)` times its observations at center u minus `t.count(u)` times its observations at center j. All such edge and triangle rows sum to zero in a real graph. The row `m` records the difference of within-shore degrees in the two exclusive sign shores of f, also zero in total because Af=−4f gives equal internal edge counts.

Wedge rows enforce the SRG codegree counts. For i<j sum d_i d_j over all centers and add the edge count (recorded by d_j at center i); the exact required value is 2N_iN_j. On a diagonal color i, use d_i(d_i−1), adding d_i at an i-center, to obtain 2N_i(N_i−1). Finally `far` counts observations of triangles entirely far. Exactly 85 such triangles exist: there are 231 total, fourteen containing a root, and 154 nonroot incidences at the 26 near vertices; among nonroot triangles exactly 22 contain two near vertices and none contains more. The 22 come from all cross-private edges (twenty nonspecial private vertices and four C-mates have opposite deck degrees respectively two and one, giving 22 across). Thus the nonroot triangles meeting the near set total 154−22=132, and 231−14−132=85. The far row sums to 255 observations.

The printed integer weights give every one of the 50,306 local star columns score ≤0, whereas the graph's exact weighted row total is **+578**. Run `python3 verify.py`; the standard-library verifier checks every column with exact integers, with no optimization library and no claim that any individual retained local star extends to a graph.

