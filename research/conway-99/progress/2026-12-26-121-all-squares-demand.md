# A global repeated-square demand from the entire 121 inventory

Zhang, Yongxian.

In the no-018 branch under consideration, every charge-oriented genuine 121 supplies exactly six physical oriented square-diagonal receipts: choose one of its two main positive endpoints and one of its three isolated positives. These two sites are nonadjacent and both of their common neighbors are negative (the [established 121 geometry](2026-12-20-cost21-six-exceptional-dark-witnesses.md)). The two positive sites determine the entire physical square and its marked diagonal. Marking also which site is main specifies its directed role. There are 99·84/2=4158 possible square-diagonal labels, and 8316 with roles specified. Write g for the charge-oriented full-graph 121 count.

**One pair of fields cannot supply three different coincident diagonals.** If two distinct fields have the same main edge their dark triples are disjoint (different lines have disjoint darks; partners on one line have opposite dark triples). If the main edges are disjoint then on each edge at most one vertex can be positive in the other field, else its two adjacent positives would constitute that other field's own unique main edge. A common receipt in this case must join the two opposite-role positive vertices; hence there is at most one. If the main edges share p, their other tips P,Q cannot be positive in the other field because they already neighbor its positive p. Thus all common receipts consist of p and a common positive isolate. Three receipts would force identical three positive isolates and four total common positives. For each isolate x the two actual common neighbors of p and x are negative in both fields and H-blind: their only f- and h-positive neighbors are p,x. These six blind common negatives are distinct since one negative has only two positive neighbors.

Let H=f−h. There can be at most two opposite contacts, at the two private positives P,Q. In the unit case f dot h>=4+6=10 so H has square <=22. Since neutral 14/16 differences of actual 121 are globally excluded and 018 is absent, it has square 20 or 22. For square 2m note that the positive shore of H consists of the private positives of f and the private negatives of h. Let e be the number of its internal edges, E the edge count between both private positive sets, and L the incidence from joint negatives to joint positives. Each joint negative sees two f-positives. At any f-private positive, h is zero, so the number of h-negative neighbors is two plus its h-positive degree. Exactly one f-private-positive to joint-positive edge occurs (to p); f-private positives are independent. It follows, just as in the crossed-square height ledger, that L=31−2m+e−E. On the shared main root the height of H is eight minus joint-negative neighbors (only the private main mate of f is another H-positive neighbor); at the three common isolates it is six minus joint-negative neighbors. Thus their four heights sum to 2m−5−e+E. For m=10, six blinds force e=0 by n0+n3+3n4<=9−5e. There cannot be two height-fours, and if one occurs it is the only height>=3, so the sum of these four heights is at most 12, below 15. For m=11 the corresponding budget 11−5e−n3−3n4>=6 gives e<=1 and at most one height-four. The sum is at most 13, below 17−e.

If there is only one double then f dot h>=9 and H^2<=24, impossible for a double by station subtraction (absolute charge-one norm floor 21). Two doubles force f dot h>=8 and H^2<=26, hence equality. Here P is a negative of h and has two h-positive neighbors. As an f-positive it sees only shared p among all the shared positives, so its second h-positive neighbor must be Q. Thus p,P,Q form a real triangle, and the exact two adjacent-edge midpoint formula f dot h=2+W dot Z for the centered directions W,Z gives W dot Z=6. This is forbidden without any palette assumption by the [triangle-dark theorem](2026-12-24-121-triangle-dark-nine/README.md). This completes the at-most-two physical repeats per actual pair across every case.

For b(t,n)=n binom(q,2)+r q with t=nq+r, ordinary integer occupancy gives, for the SAME physical field set:
* At least b(6g,4158) unordered pair-receipts agree on a marked square diagonal.
* At least b(6g,8316) agree on its main/isolated role as well. These specifically lie on distinct main edges sharing a primary endpoint.
* Each distinct unordered source pair is charged at most twice (the disjoint-main-edge pairs at most once). In particular at least ceil(b(6g,4158)/2) real field pairs share a signed diagonal and at least ceil(b(6g,8316)/2) pairs share one with the same roles. Do not add these overlapping lower bounds.
* More explicitly, let C_i count unordered distinct intersecting-main-edge source pairs sharing exactly i signed diagonals (i=1,2), and B count the disjoint-main-edge source pairs sharing a signed diagonal. Then C1+2C2+B>=b(6g,4158), C1+2C2>=b(6g,8316). Both inequalities count real pairs, not formal graph profiles.

At g>=2070 the respective receipt floors are 12366 and 4104, the distinct-pair floors 6183 and 2052. Either a physical oriented diagonal already carries four or more genuine 121s, or at most 54 of the 4158 possible diagonals have fewer than three, since 3·4158−6·2070=54. At g>=1714 the analogous lower quadruple is 8094,1968,4047,984. The supplied lower bounds are inventories ([+230 g≥2070](2026-12-26-rank38-230-2070/README.md)) of the appropriate exact-eight support (+230 or +125); absent a contrary upper bound neither is excluded.

```python
from math import comb
def b(t,n):
 q,r=divmod(t,n)
 return n*comb(q,2)+r*q
for g,expected in [(2070,(12366,4104)),(1714,(8094,1968))]:
 assert tuple(b(6*g,n) for n in [4158,8316])==expected
assert 3*4158-6*2070==54
```
