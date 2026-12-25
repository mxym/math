# What two true 333 sets can share: component prices and an integral edge inventory

Zhang, Yongxian

**Scope.** The rank-42 determinant-49 selected face with support in {026,228,230}, the known raw short absences, no Fano, G335=G444=0, N=G333=412, and the (M,S)=(0,1) endpoint: no Hoffman 22-coclique and exactly one nonstation 123 field s. This is neither a full endpoint exclusion nor a construction. No classification of six-mark double covers is used.

An actual mark T is an equitable 33-set, with degree two into itself and six into it from outside. Write t_T=−1_T, a charge-3 native vector of square 33; d_x=3e_x−1_{N(x)}, a charge-1 station of square 23. Distinct 333s intersect in k∈{3,4,5,6,9,10,11,12,13,16,17,18,19,20} by the [sector spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd). For s use the [six positive P, seventeen negative Q and 76 zero O](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0). P is independent, Q induces just one edge. For z∈O, |N(z)∩Q|=2+|N(z)∩P|; every p∈P sees six Q. Middle marks have Q-count minus P-count 6, high 13, low −1.

## Two exceptional, globally capped families

**At k=10, at most 36 unordered mark pairs have a common four-vertex path. They are middle/middle. At k=17, at most nine pairs have a common four-cycle. They are high/high. At k=17 a common five-cycle is impossible.** The older [common cycle and path theorem](https://github.com/mxym/math/commit/84ae95df1f2434d7fe2a0ece84136174943a9ad2) already excludes all common cycles of length ≥6 and paths on ≥11 points, and permits a 10-point path only at k=20. Its arithmetic applies equally to a union of cycles of total length 6–10 (the proof uses only the number of vertices and edges); hence no two cycles occur in one common set. We use these results, not a new proof of them. For total lengths 6–9 the single folded square test in verify.py suffices; at 10 the only extra numerical option is k20, addressed by the cited full integer combination test, which uses only (l,e)=(10,10), not connectedness. Its only extra k10 triangle possibility is absent here: g−D_C is a forbidden 014 on our no-Fano endpoint.

Put K=U∩V, g=1_U+1_V−1. It has charge 3, square 33+2k, coordinates +1 on K, 0 on singletons and −1 off both. It satisfies d_x·g=13 on K. For C⊂K, put D_C=Σd_x over C. If |C|=l and C induces e edges then its charge is l, its square is 2l²+21l−14e, by d_x·d_y=2−7[xy adjacent]. If g is known and k≥8, the unordered split (U,V) is unique: another constituent would have two overlaps totaling 33+k>40.

*Four-path C=a–b–c–d.* It suffices to take an induced P4; a C4 cannot occur at k10 by the earlier cycle theorem, and K has maximum degree two. At k10 the field D_C−g has charge 1 and square 23. It cannot be an ordinary station (no coordinate +3); on C its coordinates are (1,0,0,1), and elsewhere they are at most one. Thus it is s. All six K sites beyond C are negative and avoid C; all four other positives avoid C, and lie outside U∪V. The two middle sites each have one positive neighbor and three negative ones. The eleven negative sites beyond K together see C eighteen times (6+3+3+6); each sees one or two, as follows by substituting g=0 or −1 and s=−1. Exactly seven see two, four see one. The six vertex pairs in the path have exactly seven common-neighbor tickets outside C: 12−3−2. Thus all exterior points adjacent to two path sites are negative. In particular each path edge has a distinct negative triangle tip. Both marks contain the two positive endpoints and six shared negatives; the four singly occupied negatives divide 2+2 since each Q-count minus 2 must be −1, 6 or 13. A possible middle b is uniquely paired with its sole positive neighbor a, and a's six negative neighbors each cap at most one possible a–b edge (the edges in N(a) are a matching). Hence at most 36 possible middles. One of b's three negative neighbors already caps b–a, so at most two others can cap eligible middle edges at b. At most 36 middle edges, each determining both positive endpoints, g and the unordered pair.

*Four-cycle C.* At k17, D_C−g again has charge 1 and square 23 and is s, with no +3 coordinate. It vanishes on C. The other thirteen common points are in Q, all disjoint from N(C). Every positive avoids C and both marks. Each vertex of C has two neighbors in Q. Each exterior site sees at most two vertices of C, as the diagonals already have two internal common neighbors. Therefore the remaining four negatives each see two; precisely the four distinct edge tips, and they lie in neither mark. Both marks are high with the same thirteen negative points. On the zero sites with no positive neighbor take just those edges whose triangle tip is negative. Maximum degree is two: a zero endpoint has just two possible negative tips, and each tip caps at most one incident edge. Every eligible square is therefore a full connected component. There are at most 37 such zero sites: their 76-site pool has 48 positive incidences, and its positive-pair count is 2 C(6,2)−[2 C(3,2)+15 C(2,2)]=9, so the number of empties is ≤76−48+9. At most nine squares, each determining g and its unique split. Only one more edge is possible off C in K, since all other common points are in Q. For a C5 at k17, g−D_C has charge −2, square 22, the absent Hoffman coclique. This leaves k20 only for a shared pentagon.

## Complete necessary graph-shape prices

Let e(K) be the shared edges and w(K)=Σ_{p∈K} binom(deg_K(p),2) the *centered* shared wedges. The separate maxima below concern all necessary shape lists, not necessarily attainable shapes. The counts in the last column are surviving abstract graph types, not numbers of actual mark pairs.

|k|e ≤|w ≤|formal shapes|
|--:|--:|--:|--:|
|3|3|3|3|
|4|0|0|1|
|5|0|0|1|
|6|2|0|3|
|9|3|1|6|
|10|3|2|7|
|11|4|2|9|
|12|5|2|12|
|13|5|3|18|
|16|7|4|39|
|17|8|5|60|
|18|8|6|80|
|19|9|7|111|
|20|10|8|156|

Enumeration is by every integer multiset of unoriented path and cycle lengths summing to k; a cycle is simple, of length at least three. For each subset S⊂K of t points and b edges we test all true fields D_S+i t_U+j t_V, |i|,|j|≤3. These have charge c=t+3(i+j), squared norm 2t²+21t−14b+33(i²+j²)+2kij−2t(i+j). Adding h·1 with h=floor((c+4)/9) folds costs to (c−9h,n−22ch+99h²). Use integrality and the [actual raw absences](https://github.com/mxym/math/commit/6ad3a9280a5985dbae804b68117bade9b9cf786c), including 222 on this endpoint, and no 335/444. A signed 333 result must have the allowed overlaps with both constituents, including identity only at overlap 33. A 022 result has both signed contact magnitudes ≤8 since translating a 333 by ±022 costs 55−2|contact|, excluding cost <33 or costs 35,37. In particular cost 33 at |contact|=11 would yield a pair of 333 differing by a 022, whose intersection would be 22>20. This proves the bound without any orientation or residue choice.

The union of all possible (t,b) is calculated exactly: for a nonempty proper t-subset in a path/cycle of length l, its edges are t−r for 1≤r≤min(t,l−t+1−[cycle]); the empty/whole cases are explicit; add these sets over distinct components. Single-neighbor cells U△V of total size 66−2k have 4k−4e incidences to K, and the 33+k off-union cells have 10k+2e. This gives e≥2k−33 by the single-shore internal degree at most two. More precisely, all vertex pairs in K use k(k−1)−e common neighbors counted with multiplicity, with w internal. For n sites of total incidence v, minimum centered wedges is n binom(q,2)+qr, (q,r)=divmod(v,n). The sum of the two outside minima cannot exceed k(k−1)−e−w. This, the cycle/path table above, and e≤4 for a k10 P4 and ≤5 for a k17 square (only the single negative edge possible off these components) are the only additional filters. All tests depend on full induced components and all subset sizes/edge counts, not a choice of representative root.

## A real 693-edge inventory with a rigid bottom case

Let m_xy be the number of the 412 marks containing a particular graph edge. Then
```
  Σ_{U<V} e(U∩V) = Σ_{xy} binom(m_xy,2) ≥126675.
```
If the [actual integral quarter-coverage field](https://github.com/mxym/math/commit/b29f4968fe8b5b0ba306cac46c7bf71d8d316ba2) f=34−ν/4 has squared norm at least 53, the bound improves to **126707**. At equality 126675, f must be exactly D_H for a physical triangle H. Write H/L/R for that triangle, its 36 adjacent exterior vertices and its 60 remote ones. The entire edge multiplicity pattern is forced:
- H–H 18; H–L 19; no H–R edges;
- L–R 20; R–R 19;
- L–L 20 except for a perfect matching of the 36 actual L sites, with multiplicity 21 on that matching.

Indeed ν is the actual number of marks through each vertex. The fixed edge totals are Σm=412·33=13596 and Bm=2ν=272−8f for the unsigned vertex–edge incidence matrix B. The constant average is μ=412/21, BBᵀ=14I+A, and f'=f+1/3 belongs to the −4 eigenspace. Projecting m−μ onto im(Bᵀ) gives
```
  Σ(m−μ)² ≥ (64/10)||f'||² = (32/5)(||f||²−11).
```
The unconstrained integer Jensen minimum of Σbinom(m,2) equals 126654, at multiplicities 19/20 of variance sum 1144/7. Subtraction gives an additional ceil((16/5)(||f||²−11)−572/7). The cited integral field theorem gives ||f||²=39,53,67,…; we do NOT assume f is in the selected lattice extension.

At norm 39, Σ f(f+1)=6. The possibility f_x=−3 has no positive entries to realize the required neighbor sum 6. An entry −2 needs neighbor sum 2 and forbids two or more −2 entries, since then the total positive mass is ≤1. The remaining cases are (a) one +2, 35 negatives −1; (b) one −2, two +1, 33 negatives −1; or (c) three +1, 36 negatives −1. All other coordinates are zero. From Af=−4f−6 and degree 14, class populations determine all edge cell totals in (a), or after choosing the number of edges among the positive sites in (b,c): e=0,1 or e=0,1,2,3 respectively. In (b) the −2 site must see both positives and twelve zeros. The formulas for every edge cell are given in edges.py, with the 14-valence rechecked at each class. For each price x_i attached to coordinate i, use at every physical edge ij and m≥0
```
 binom(m,2) ≥ (x_i+x_j)m + binom(h,2)−(x_i+x_j)h,   h=max(0,ceil(x_i+x_j)).
```
The first term sums to Σ pop_i x_i (272−8i). Exact integer/half-integer prices in edges.py give respectively 126676; 126676,126676; and 126678,126677,126676,126675. Thus equality requires a triangle of positives H: each vertex of H sees both other positives and twelve negatives, the negative neighbors being disjoint. Consequently f=D_H. For the last dual prices choose x_H=8.5, x_L=10, x_R=9. Tightness on each edge forces m_HL=19; then the totals 264 at H force m_HH=18. Every remote vertex has six L and eight R neighbors (two common neighbors with each point of H), so its total 272 requires both upper tight values, 20 and 19. Each L site has one H, three L and ten R neighbors by its f-equation; its required sum 280 gives exactly one L neighbor at 21 and two at 20. This is a necessary pattern, not a graph or an exclusion of equality.

Lastly Σ_{U<V} w(K)≥4587 by the 9009 possible centered wedges and 13596 wedge incidences. More precisely, each of the three centered wedges of a triangle H has common load 2p_H, even by the genuine triangle switch; thus the bound strengthens to 4587+3Σ_H (2p_H−1)(2p_H−2)/2, by binom(l,2)≥l−1 at every other wedge. The table gives direct linear necessary prices against the actual k-pair counts. There is no endpoint contradiction asserted.

**Cold reproduction:** `python3 -I -B verify.py && python3 -I -B shapes.py && python3 -I -B edges.py`. Standard library only, no floating point, LP solver, archived computation or internet needed. The graph deductions are proved above; the scripts replay the numeric tests and the full component domain.
