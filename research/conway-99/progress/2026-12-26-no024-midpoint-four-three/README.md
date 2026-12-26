# No 024: angle-ten two-walk prices are at most four per 020 and three per 022

Zhang, Yongxian

All ranks; assume only that true 024 is absent. If d(x) counts actual ordinary angle-ten 018 neighbors and a_j counts actual unordered 018 pairs at absolute product j, then
```
sum_x binom(d(x),2) <= min(a3,4 L020) + min(a4,3 L022).
```
L counts real unoriented neutral directions, not different sign choices. This strengthens the [six/six midpoint theorem](https://github.com/mxym/math/commit/3bc0b32428c2b5c2ce5e6cc3a75dac5c8c16cf71) and the subsequent [all-rank Petersen packet exclusion](https://github.com/mxym/math/commit/64dcae66a818731a6f683b9ad13e31d9aab98cfd).

Let W be one actual midpoint of squared norm s=20 or 22, oriented arbitrarily but once and for all. Let q range over the signed genuine 016s such that W+q is a genuine 018. Set j=(s−2)/2, t=(s−18)/2. Then W·q=−j, and a pair q,r pays a two-walk exactly when q·r=t; the center is W+q+r. Every pair at graph distance two that is not an edge has product 3−t, by the no-024 two-walk theorem. Distinct q,r have product at most three because norm 24 is absent and larger 016 products are excluded. If d=q·r, the vector V=W+q+r has V·W=2, V²=s+32−4j+2d, V·q=16−j+d. The first identity ensures V≠0. For s=20 integer d<=−2 would cost at most 12; d=−1 would be a 014 meeting a 016 at six, and d=0 a 016 meeting it at seven. For s=22, d<0 would cost at most 12, d=0 would be a 014 at six and d=1 a 016 at seven. All are impossible: distinct neutral fields have minimum squared norm 14, 014×016 absolute product at most five, and distinct 016s absolute product at most three here. V cannot equal either signed endpoint 016 since V·W=2. Thus pair-products are exactly among {1,2,3} for s=20, and among {2,3} for s=22. This lower restriction on d does not require the absence of 026.

## The 022 price is at most three, with no enumeration

A nonedge has product three; a distance-two nonedge would have product one. Every connected component of the payment graph is complete. Four pairwise adjacent candidates would give the forbidden Petersen packet (add the fifth genuine 016 h=2W+q1+q2+q3+q4, as in the cited paper). Moreover, two different edge-containing components cannot coexist. Pick an edge q1,q2 in one and q3,q4 in the other. The four cross-products are three, and the two internal products two, so 2W+sum(q_i) has square
```
4×22 +4×16 − 16×10 + 2(4×3+2×2) = 24 .
```
Every neutral cost-24 is signed-unit, contradicting the hypothesis. There is at most one nontrivial component and it has at most three vertices. No ban on genuine 026 or 337 is needed.

## The 020 price is at most four

The earlier exact table says that there are at most six payment edges. If at least five occur, the *entire* candidate list has at most eight vertices (the nine-, ten- and eleven-vertex bounds are respectively 4,4,0). Discard isolated vertices only. There remain 4 to 8 named vertices and exactly 5 or 6 edges. Enumerate all edge sets of each size. Every edge has product one; every distance-two nonedge has product two. Assign each remaining pair product two or three. The code prunes these assignments by exact full-set norm: with c distance-two nonedges and d additional far pairs given product two instead of three, the squared norm of kW+sum q_i is exactly
```
20k²−18km+16m+3m(m−1)−4e−2c−2d.
```
This must be at least 14 whenever 20k≠9m (test its dot with W). Trying k from 1 through 5 thus gives an upper bound on the number d to enumerate. Every such choice is explicitly retained and then tested.

For each actual short integer combination v=kW+sum_{i in I} q_i with k=1,2,3,4 and every subset I, reject only exact contradictions: negative squared norm; a zero length whose dot with W or a q_i is nonzero; positive norm below 14; or a norm 24. For cost 14,16,18 we also test actual dot products with every q_i, every W+q_i and every W+q_i+q_l on a payment edge. The latter two kinds are genuine 018s. Use the physical absolute products 014×016≤5 and 014×018≤6 ([all-rank angle-seven terminal](https://github.com/mxym/math/commit/57fc760e941b324f8fe14cc5aa97a1f606a75ed3); [other terminal angles](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7)), 016×016≤3 here unless the same line, 016×018≤8, and 018×018≤10 with 9 impossible unless the lines are equal up to sign (whose absolute product is 18). These are one-sided necessary conditions: the checker need not decide whether all surviving charts would be realizable. Across all charts the number of survivors is zero.

For example the only 5-edge chart on four vertices is a diamond. Its missing pair has product two. Then f=2W+sum q_i has cost 14 and f·W=4. Its products with the degree-three roots are one and those with the degree-two roots are two: a genuine 018 W+q_i+q_j at a mixed edge would meet f at seven. Higher vertex counts are covered by the same exact arithmetic below.

Reproduce with a C++17 compiler:
```sh
c++ -O2 -std=c++17 verify.cpp -o /tmp/conway-midpoint-four-three
/tmp/conway-midpoint-four-three
```
The output records all labeled simple graphs, graphs surviving the no-isolates and norm ceiling checks, completed Gram assignments, and survivors. For 5 edges on 4..8 vertices the completed-assignment counts are 6,60,16485,75705,111720; for 6 edges they are 0,0,1270,0,1680. All ten survivor counts are zero.
