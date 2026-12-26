# Without 024, a true 020 or 022 pays at most six angle-ten two-walks

Zhang, Yongxian

Let d(x) count the different genuine 018 neighbors of the unoriented 018 line x at absolute product ten. At every rank, assuming only that the genuine 024 shelf is empty,
```
sum_x binom(d(x),2) <= min(a3,6L020)+min(a4,6L022).
```
Here a3,a4 count actual unordered 018 pairs of absolute product 3,4, and L counts actual unoriented neutral lines. No absence of 016/018/020/022/026/337 is assumed. This improves the all-rank [71/16 midpoint bounds](https://github.com/mxym/math/commit/ce43134bea20dd02adcf3c0bbceb62cfd31c4f7b) in this subdomain. It is an upper bound, not an exclusion.

## One physical midpoint

By the linked two-walk theorem every indicated step, oriented from its center x to its two endpoints y,z of positive product ten with x, has outgoing 016s of product t=1,2,3,4. Its axis W=y+z−x has cost s=18+2t; the endpoints have product 2+t. The last two cases require 024: for t=3 use W; for t=4 use y−z of cost 24. Every integral neutral cost 20,22,24 is signed-unit by the [small charged-shell bound](https://github.com/mxym/math/commit/ba69a283963d8aea7207c3e5cfe822d77ca3f33e). A fixed endpoint pair has at most one center, by the true 018 four-cycle exclusion.

Orient each actual midpoint W once; all its steps acquire the matching orientation. Enumerate the m signed 016 fields q for which W+q is a genuine 018. They satisfy W·q=−j, j=(s−2)/2. There is only one orientation of a given 016 line with this property. At all ranks without 024, different 016s have absolute product at most 3: a product four gives a genuine 024 difference, and the entire higher-angle range is [already excluded](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0). Put an edge qr when q·r=t=(s−18)/2. This graph counts **exactly** the steps at W. Indeed its center is W+q+r, which has cost 18, hence is a true 018, and its endpoints W+q,W+r have product ten with the center. The edge gives different unoriented endpoints: their mutual product is 2+t; their lines cannot be the center. Conversely the original step restores q,r. 

If qr and qu are edges, W+q is itself the center of a step with endpoints W+q+r, W+q+u, so r·u is 1 or 2, using the same no-024 reduction. Accordingly a pair at graph distance two has product exactly 3−t. For e edges and c distinct nonedges at distance two the bound on the sum of Gram entries is
```
||sum q||² <= 3m²+13m−2(3−t)e−2t c.
```
Projecting on W gives j²m²/s on the other side. Also, for any integer k with ks ≠ jm, kW+sum q is nonzero (test product with W), hence as a neutral integral field has squared norm at least 14. Therefore
```
14 <= sk²+16m−2kjm+6 binom(m,2)−2(3−t)e−2t c .
```
The same holds on any subset, though only the full-set bounds are needed here.

The projection bounds m<=floor(13s/(j²−3s)). The small exact integer table, initially discarding c, is:
```
s20 : m=1,...,11   e<= 0,1,3,5,6,7,6,6,4,4,0
s22 : m=1,...,7    e<= 0,1,3,6,7,5,1 .
```
All remaining m are numerically impossible. At (s,m,e)=(20,6,7) use k=3; at (22,5,7) use k=2. In both cases the right side is 14−2t c. Thus c=0, i.e. every connected component is complete. For s=20 no four-clique is possible: its 2W+sum_4 q would have positive cost 12. For s=22 a four-clique forces h=2W+sum_4 q to have cost 16 and W·h=4. An additional candidate z must satisfy h·z<=−20+4*3=−8, contrary to the 016 product bound (z≠±h by W·z=−10). Thus if m>4 every component in this endpoint case has at most three vertices. On respectively six and five vertices a union of such components has at most six and four edges, ruling out seven. This proves the theorem.

## At the 022 upper endpoint there is a whole ten-source packet

The table permits six edges only on m=4 or 5 for s=22. At five use k=2: the right side is at most 16−4c, again forcing c=0 and at most four edges. Consequently equality at a 022 axis occurs exactly on a four-clique of signed 016 fields q1..q4, exhausting its candidates. Add q5=h=2W+sum_4 q. They are five different 016 lines with all mutual products +2. Up to overall reversal their half-sums with one sign different are five genuine 022s, those with a 2+3 split are ten genuine 018s, and the all-same half-sum has cost 30. This follows from the Gram 14I+2J and integrality of the first half-sum W=(q5−sum_4 q)/2. The cost is (35+(sum signs)^2)/2. The ten 018s are distinct; between them ten-angle edges form a Petersen graph (the two-element exceptional subsets of five are adjacent exactly when disjoint). Every one of the five 022s likewise has four candidates and six steps, by independently flipping the sign of the one distinguished field in its half-sum formula: for the 022 with coefficients +1/2 at i and −1/2 elsewhere the other four oriented q_j have product −10 with it; adding any one gives a true 018. All five 022s recover the same five unoriented 016s, so the saturated 022 directions partition into packets of five; distinct packets need not have disjoint 016 inventories.

At any site the five q fields have even total multiplicity by the integral half-sums. Four nonzeros cannot occur: match their four signs and choose the fifth (zero-site) sign so the half-sum is not all-same. Its entry would be two on a true 018 or 022. Thus every occupied site occurs on exactly two fields, and precisely 40 sites support the entire packet. Unlike the 18/22 half-sums the cost-30 field is not assumed signed-unit.

Run `python3 -IB verify.py` (standard library) to reproduce each exact integer table and endpoint arithmetic.
