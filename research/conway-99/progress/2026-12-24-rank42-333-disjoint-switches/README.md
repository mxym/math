# All repeated sums of actual equitable 33-sets: six kinds of disjoint switches

Zhang, Yongxian

Use the same [rank-42 three-type face and distance certificate](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd): selected unit support contained in `{026,228,230}`, with raw 016,018,020,024,121,125,127,226,337 absent and the universal 224 exclusion. A Fano is not assumed. By a mark T we mean a *real* 33-set whose negative indicator is a true 333, not a formal shell mass. Every T has induced degree two and exterior degree six. Distinct marks have intersection in
```
 J={3,4,5,6,9,10,11,12,13,16,17,18,19,20}.
```
Their signed residues lie on the eight points of norm 5 in the anisotropic plane over F₇. For two residues a,b of negative indicators, the intersection size is 3a·b+4 modulo 7.

## Parallelograms of real 0/1 vectors

Suppose two **different unordered** pairs give the same total indicator. There are four distinct marks. At coordinates with total two they all contain a common set K, of size k; at total zero none contain the point. On total-one coordinates record the two signs coming from independent choices of a member from each pair. These four disjoint coordinate classes can be named P,Q,P′,Q′ so that the marks are exactly K plus one of P,Q plus one of P′,Q′, with **all four** choices realized. Equal sizes of the marks give |P|=|Q|=h and |P′|=|Q′|=h′, with h+h′=33−k. Their indicator differences v=1_P−1_Q, u=1_P′−1_Q′ are genuine, support-disjoint integral −4 eigenfields. Call v or −v the same unoriented switch. The cross-intersections are k+h and k+h′; since each ≤20 and k∈J, this forces k∈{3,4,5,6}, 13≤h,h′≤17. In particular sums of pairs with intersection at least nine are unique. An actual pair fixing the two switches determines K **uniquely if it exists**: two completions contain marks with the same choice P,P′, sharing h+h′≥27 points, impossible for distinct marks. Conversely each completed unordered pair of support-disjoint unoriented switches gives one such unordered pair of splittings. Merely finding disjoint switches is not sufficient to complete them.

To remove the last spurious types note that a switch of halfweight h has residue of squared norm 3h modulo 7 (the general rule is 6c²=9·cost−11·charge²). Orthogonal switches have orthogonal residues. If h=13 and h′=15 or 16, these two nonzero residues have opposite square classes of norms. This is impossible: in the plane with the standard dot product a perpendicular vector to (x,y) is proportional to (−y,x), so their nonzero norms have the same square class. The complete necessary list of unordered triples (h,h′,k) is
```
 (13,14,6), (13,17,3), (14,14,5), (14,15,4), (14,16,3), (15,15,3).
```
The accompanying finite-field checker also obtains this list by all possible mark labels. No existence of an example is asserted.

Let e,e′ be the internal edge counts in P,P′ respectively; the negative shores have the same counts. The number b of edges between either sign of the first switch and either sign of the second switch is the **same** for all four choices: the second field is zero on the first support, so at each point there are equally many neighbors of the two second signs, and conversely. In the mark K∪P∪P′, summing the degree two on P shows the K–P edge count is 2h−2e−b. Use the analogous count on P′ and then sum internal degrees at K to get
```
 b=33−2k−e−e′+e(K).
```
For k=3 with K a triangle there are no edges from K to either support, and h−e=h′−e′ necessarily.

## A double count that never pays twice accidentally

For each total indicator w of pairs meeting in k points let m(w) be its number of unordered splittings. For each actual switch v of halfweight h fix either orientation, and list all its edges of exchange between true marks: their two forms are P∪D_i and Q∪D_i. Write r_k(v) for the number of unordered distinct exchange edges i,j with |D_i∩D_j|=k. For h≤h′ let R(h,h′;k) be the number of realized rectangles of the corresponding type. Then
```
 sum_w binom(m(w),2) = sum_{h≤h′ : h+h′=33−k} R(h,h′;k)
 sum_{v of halfweight h} r_k(v) =
     R(min(h,h′),max(h,h′);k) if h≠h′,
     2 R(h,h;k)                 if h=h′,  where h′=33−k−h.
```
Here the left side of the first line is restricted to intersection k. For the second line, two distinct exchange edges give the equal sum by taking one positive and the other's negative side in alternate ways; their second field is the unoriented difference 1_{D_i}−1_{D_j}. Reversing the chosen orientation does not change the count. For example at k=3 the total number of repeated-sum pairs of splittings is exactly the number of k=3 pairs in the halfweight-13 exchange stars plus the number in the halfweight-14 stars plus **half** the number in the halfweight-15 stars. And the number of same-color doubles of halfweight 13 (k=6) equals the number of k=6 pairs in halfweight-14 stars.

## Actual per-switch capacities

The following are unconditional upper bounds for the number m of exchange edges per individual switch, with columns indexed by the number e of edges in either shore, starting with e=0. Entries missing after the row are zero:
```
 h  e=0 1 2 3 4 5 6 7 8 9
13    10 6 2 2 0
14    12 8 5 2 1 1 0
15     7 4 4 3 1 1 1 0
16     4 4 3 3 3 1 1 1 0
17     0 2 2 2 2 2 2 1 1 1
```
In particular, a genuine neutral unit 026 has at most 10,6,2,2 exchanges at e=0,1,2,3, none at e≥4. Its k=3 rectangle counts at those four e are at most 4,2,1,0; the exact checker gives corresponding per-star rectangle limits also for the other four halfweights. These are bounds on physical stars, not merely bounds on color tuples.

Here are the full necessary calculations underlying the finite check. For any fixed oriented v, all D_i are (33−h)-sets on the remaining 99−2h stations. A mark t=−1_{P∪D_i} has t·v=−h, hence its allowed labels a satisfy 6a·c_v=−9h. Enumerate all eight labels and the class c_v of squared norm 3h; the orthogonal group is transitive on each nonzero norm circle (multiply by a norm-one element in F₄₉), and a zero-norm vector here is zero. For i≠j, b_ij=|D_i∩D_j| satisfies **both** b_ij and h+b_ij in J, and h+b_ij ≡ 3a_i·a_j+4 mod 7. This gives at most one value per label pair and rules out pairs with none. For h=13 two labels occur; b_ij is 6 within, 3 across. For h=14 at most four of the eight labels can occur: the eight forbidden pairs form an 8-cycle, whose independent sets have size at most four. For the other three halfweights there are at most two labels.

Each shore has maximum degree two if any exchange exists, so e≤h. At every exterior zero station r let q_r be its number of neighbors on **either** shore; they are equal and 0≤q_r≤7. Write a₂ for the total number of degree-two points on the two shores, 0≤a₂≤2e. The 99−2h integers q obey
```
 sum q = 10h−4e,       sum binom(q,2)=h²−7h−9e−a₂ .
```
Indeed cross-shore degrees are 4 plus the internal degrees, so the cross-shore edge count is 4h+2e. For the second identity apply A²=12I−A+2J to 1_P, subtract the squared degrees within P and Q, and use the two internal squared degree sums adding to 4e+2a₂. If r∈D_i, then q_r≤2 since the mark has internal degree two. Summing the internal degrees of P yields ∑_{r∈D_i}q_r=2h−2e.

Let n_r count the D_i containing r, and set
```
 E=∑n_r²=(33−h)m+2∑_{i<j} b_ij.
```
The residue table supplies the last expression for every candidate multiplicity tuple of colors. Enumerate all potential q-histograms with the two displayed integer moments. If the total occupancies in q=0,1,2 are i₀,i₁,i₂, then i₂−i₀=(3h−33−2e)m, i₀+i₁+i₂=(33−h)m. A pool of b physical points holding I visits costs at least ba²+t(2a+1) squared visits when I=ab+t, 0≤t<b. Reject E below the sum of these three integer costs. The computation permits all histograms satisfying the displayed necessary facts, whether or not actually realizable.

There is also an independent exact projection inequality. For each exchange set y_i=1_{P∪D_i}−1/3−v/2. It is a centered −4 eigenvector taking −1/6 on both shores, and taking 1_{D_i}−1/3 on the exterior. Write Z=P∪Q. The projector 7P₋=3I−A+J/9 gives
```
 ||P₋1_Z||²=(4h²−18h−72e)/63,
 <y_i,1_Z>=−h/3,       ||Σ_i y_i||²=E+(h/2−11)m².
```
A nonpositive first numerator is impossible for a nonempty star. Cauchy gives the necessary integer inequality
```
 [2E+(h−22)m²](4h²−18h−72e) ≥ 14h²m² .
```
The standard-library checker enumerates color multiplicities, station histograms, and the single remaining integer occupancy i₀. For each e it stops at the first impossible m, because any larger actual star would contain an m-edge subfamily. It tests its expected tables and its six-type list. No floating-point optimization or graph-candidate enumeration is used.

Run `python3 -I verify.py` for the accompanying integer checks.
