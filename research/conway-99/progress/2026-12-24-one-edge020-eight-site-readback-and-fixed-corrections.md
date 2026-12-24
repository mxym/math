# Eight signed sites decode every one-edge 020; local prices for true 339 and 446 midpoints

Zhang, Yongxian

All statements concern one actual SRG(99,14,1,2), at any rank. A directed ordinary 020 below is a signed-unit neutral field δ=1_S−1_T with ten points per shore and exactly one graph edge inside either shore. No absence of any other marking is assumed.

## Eight negative sites suffice, and full shore readback is a threshold

At a support site there are four more opposite neighbors than same-sign neighbors. At an exterior site the two heights agree; denote the common height by h. The exterior has 79 points, total height 96=140−42−2, and sum of binom(h,2) equal to 21: the ten T sites permit 2 binom(10,2)−1=89 same-shore pair contacts in all, S consumes 8 binom(4,2)+2 binom(5,2)=68 and T consumes none. Thus
```
 n0 + sum_{h≥3} binom(h−1,2) n_h = 79−96+21 = 4.
```
At exterior x, the sum of the heights on its exterior neighbors is at most 20−5h(x): the SRG equation A²1_T at x gives 20−h(x); its h(x) positive neighbors take at least four apiece, and T-neighbor contributions are nonnegative. Height ≥5 is impossible. Height four requires all six exterior neighbors blind, contradicting n0≤4. A height-three site needs at least three blinds among its eight exterior neighbors (their total height ≤5). Thus if n3≥2 the displayed identity gives n0≤2, a contradiction. In particular n3≤1. Consequently the full negative shore determines the entire positive shore by the exact readback S={x : |N(x)∩T|≥4}; the negative shore itself has internal degrees at most one.

For any eight-site subset L of T, put H={x : |N(x)∩L|≥3}. At most two points of S lie outside H, since such a point must see both of the two omitted negative vertices and an arbitrary pair has at most two common neighbors. At most one member of H lies outside S: T points see at most one and an exterior point must be the unique possible height-three vertex. Suppose another actual directed one-edge 020 S′,T′ contains L in T′. Then |S∩S′|≥7: at least eight of S are in H, at most one of H outside S′. There is no opposite overlap: every positive site in either field sees ≥2 of L whereas a negative site sees at most one. Thus the neutral squared distance is at most 2(10−7)+2(10−8)=10, below the ordinary nonzero neutral minimum 14. The fields agree. **Each directed field therefore owns 45 globally nonreusable eight-site labels.** There is no need to know a common positive edge a priori. Even the labels of different signs on different physical lines cannot coincide after both axes are directed to label their negative shore. In particular the total number of directed such fields is bounded by one forty-fifth of the number of eight-sets passing this intrinsic H filter (a necessary filter is 8≤|H|≤11 and at most two actual host edges on L; in fact at most one).

## Going from fixed correction field to actual short pairs without multiplying by the 020 shell

Use the common-slot different-secondary-positive r=10,e=1 transfer at 6ded00b5. The auxiliary charge-three field g is either genuine 339, g=W−d_y for a true 446 with unique positive y, or the separate maximum-coclique branch handled there. On the support of δ,
```
                    g(i)=[i is the secondary point of its shore]−deg_own(i).
```
Knowing g and the unoriented physical axis gives at most one actual requested 337 pair, over ALL slots, by recovery of the sole negative blind root from that transfer. For a fixed g as in the first two alternatives we now price candidate axes using only the host adjacency and g entries.

Let X=(x,x′) be the positive-shore edge. Its end values in g are (−1,−1) or (−1,0), up to interchange. Its triangle cap c necessarily belongs to T: the station sum D_X has norm 36; D_X−δ has charge two, norm 36+20−28=28 and therefore no negative double (adding that station would give charge three norm ≤31<33). At c this field is −2−δ(c), hence δ(c)=−1. Besides c, x and x′ each see four more negative sites. Their respective twelve private neighbors L_X,R_X are disjoint, and internally consist of six matched pairs apiece; the whole set N(x) has seven matched edges, one being x′ c. The cross edges L_X–R_X are a perfect matching: any private vertex in L_X has two common neighbors with x′, one being x, and the other must be in R_X (the cap cannot touch a private vertex). Symmetry gives the matching. Call it φ. Choose A⊂L_X and B⊂R_X, four sites apiece. Every physical requested pair contributes the unique signature
```
                  J = {c} ∪ A ∪ B,       J⊂T,   |J|=9.
```
J contains at most one edge. Every coordinate of g on J is 0,1 or −1, at most one is positive and at most two are negative. If there are two negatives they are precisely the opposite shore edge and so adjacent. If g(c)=−1 this cap must be on that edge and has no neighbor in A or B; hence J is independent and the missing tenth site is its mate. Coordinates of absolute value ≥2 anywhere on X or J reject the trace. All these checks are tests on a fixed physical g, not single-station choices multiplied by all neutral lines.

Here is an inexpensive list-size price. For a fixed X order its ends arbitrarily, and fix the four-subset A. Compute the family F(A) of R-pairs as follows. For each nonmate pair in A, inspect its other common neighbor besides x (if any). Keep its two R_X contacts if there are exactly two and the vertex misses c and is outside the closed stars of the two endpoints. A pair in A has at most one additional common neighbor, so |F(A)|≤6−e(A); no repeated R-pair is needed because an R-pair likewise admits at most one such exterior vertex. Any actual source B must contain **at least three** of these pairs, and at least four if J contains an edge. Indeed the missing tenth point t of T is outside N[X] and sees four or five positives, none in X. Of the eight positive sites outside X, at least three see all four of their T-neighbors inside J; if T's edge is already internal to J then t is isolated and there are four. Every such positive vertex must miss c: seeing c uses one of its two common neighbors with each of x,x′, leaving at most three distinct contacts with J. Otherwise it sees exactly two members each of A and B, and gives one of the distinct physical pairs of F(A).

Let P_g(X,A) be the number of four-subsets B obeying the preceding physical checks on (X,A,B), including the F(A) count. One may cheaply add the 8-set H filter above, or require that a complete decoded shore passes the actual g value test; these are optional strengthenings. Any two realized B for this same A intersect in at most two: otherwise c, all A and three common B already give eight shared negative sites, forcing the same whole directed field.

If e(A)=1, B avoids all four φ(A) sites because J has at most one internal edge. For each member of F(A) the remaining two B sites are disjoint between B containing it, and must be in a pool of size at most six. Therefore it occurs in at most three such B; each B uses at least four of these at most five pairs, proving at most floor(3·5/4)=3 realized B. If e(A)>1 no trace exists.

If e(A)=0 let n0 count realized B with J independent and n1 all others. Each pair in F(A) occurs in at most five B by disjointness of the two extra sites in the pool of ten. Hence 3n0+4n1≤30. Also 6n0+4n1≤36: count only extra sites *outside* φ(A), summed over the F(A) pairs actually contained in B. A source of class n0 uses two such extras for each of ≥3 pairs, and a class n1 uses at least one for each of ≥4 pairs because B has at most one member of φ(A). For a fixed pair avoiding φ(A) there are only six available extra sites outside it. For a pair with just one φ(A) member every B using it has two extras from the seven remaining nonforbidden sites, giving at most three disjoint two-sets and hence at most six charged extras. A pair with two forbidden members is unusable. Six pairs therefore contribute at most 36. These inequalities imply n0+n1≤8. Thus the actual number of requested 337 pairs for this fixed g obeys the graph-wide numerical tariff
```
  sources(g) ≤ floor( (1/2) sum_{eligible edges X} sum_{A⊂L_X, |A|=4}
                           min(P_g(X,A), [8 if e(A)=0; 3 if e(A)=1; 0 else]) ).
```
The half is real: each unsigned source marks the positive edge in each of the two directions, producing two different physical X; conversely each fixed (g,X,A,B) reads a unique physical axis by eight-site decoding, hence at most one source. Ordering X does not order the original pair. One can choose either private neighborhood as L_X to optimize this price separately for each edge. There are 240 subsets A in each of the e(A)=0 and e(A)=1 classes, giving a coarse ceiling of 2640 per eligible edge before the physical g filters or choosing the better shore.

For a true 339 let j be the number of edges inside its three positives. Its 36 negatives meet the positives in 30+2j edges and have 51+j internal edges, by the field equation Ag=−4g−6. Thus the total number of eligible (−,−)/(−,0) edges is 423−3j. In the true 446 case g has a unique −2 at y; its two positive singles are exactly the two zero neighbors of y in W, and it has 33 negative singles, none adjacent to y. If j is the adjacency of those two positives, the positive-to-negative single edge count is 16+2j, and the negative singles have 41+j internal edges. There are 405−3j eligible edges. Hence very coarse all-graph ceilings are respectively 558360 and 534600 sources per actual correction field; the local tariff, with actual counts or filtered traces, is normally preferable, and one can still use min with the old L20,1 when smaller. These are formal universal caps; no reduction of a particular 138-coordinate optimum or full-rank contradiction is asserted. The positive-double Hoffman branch has not been charged again.

Arithmetic replay (standard Python):
```python
from math import comb
assert 79-96+21==4 and 8*comb(4,2)+2*comb(5,2)==68
assert 2*(10-7)+2*(10-8)<14
assert max(a+b for a in range(15) for b in range(15) if 3*a+4*b<=30 and 6*a+4*b<=36)==8
assert comb(6,4)*16==6*comb(5,2)*4==240
assert (8+3)*240==2640
assert [2640*k//2 for k in (423,405)]==[558360,534600]
print("PASS eight-site one-edge 020 readback and physical corrected traces")
```