# Joint high-distance wedge prices in all actual double 337 cells; four-pair cap per radius-17 axis

Zhang, Yongxian

Let D_r denote the number of actual unordered radius-r 337 pairs sharing both eligible root slots, taking every such field, not just edges of one forest. The same results apply if one restricts to cells with both slots unanchored. Sources are disjointly partitioned into cells by their two actual slots; an individual source with both records belongs to only one cell. In any specified collection of these whole cells let B* count their sources. Thus B*<=B, the full physical 337 count. Write H_t for their simple graph joining double pairs with r>=t.

## Whole-graph receipts for high wedges

In each subfamily the [real occupancy theorem](https://github.com/mxym/math/commit/1c50ad8b3c6048c0c7547229ec19ca0a866ffcb1) gives sum r <= (326/33)m²/2 on m sources. Thus three distinct sources have total radius at most 44, four at most 79, and every true double distance is in [10,17].

A wedge at b with distinct endpoints x,y and both edge radii >=15 produces the **actual opposite pair** x,y in the same cell, of radius <=44−r(b,x)−r(b,y)<=14. Moreover no second wedge centered anywhere else can have these endpoints and both its radii >=15: it would be in the same unique cell and four sources would have total radius >=4·15+2·10=80. Thus the full set of all such unordered wedges, across every radius split and all cells, injects into one stock of low pairs. The graph H15 in particular has neither triangles nor quadrangles. For any threshold t=15,16,17,
```
 sum_b binom(deg_Ht(b),2) <= D_{<=44−2t} .
```
One can retain the finer simultaneous bins: wedges (17,17) must pay D10, (17,16) pay D10 or D11, and (16,16) pay D10,D11 or D12. The same physical low pair never pays two high wedges, *even when the distance bins differ*. Thus, for example, the combined 17+17 and 17+16 counts are <=D10+D11. For each t, binom(d,2)>=d−1 on positive degrees yields
```
 2D17 <= B* + D10,
 2(D16+D17) <= B* + D10+D11+D12,
 2(D15+D16+D17) <= B* + D10+D11+D12+D13+D14 .
```
The number of sources of positive degree in that particular H_t may replace B*. These bounds avoid multiplying the entire high-cost norm-30/32/34 shells by an inverse constant. In particular if D10=0 then H17 is a matching and its entire stock costs two distinct source fields per edge. More generally max deg H17<=2 (three 17-neighbors already give total >=81 on four sources) and a matching of size at least D17−D10 remains after removing at most one edge from every wedge.

**Joint lower and upper accounts.** We can enter D10 here without using a second copy of the budget [113ad20c](https://github.com/mxym/math/commit/113ad20c629e0eef6a4ef19c38217851221771b7): L28+V6^(6)+2D10<=N020[independent]. For example
```
 2 sum_b binom(deg_H17(b),2)+L28+V6^(6) <= N020[independent] .
```
Similarly use the same D11 and the [joint low/high 022 row](https://github.com/mxym/math/commit/1fc56a51ca83eae0b489aa049ce47105edb781ac), plus max(0,D11−B1), when paying the mixed 17+16 wedges; do not add separate copies of those resources. In the [all-slot Turan account](https://github.com/mxym/math/commit/a9e56fe64b070b5b22e889610eac3aed9fe68ea6) D is the sum of all D_r in the unanchored double cells. Hence D<=(B*+3D_{<=14})/2 and
```
 E20+M+(B*+3D_{<=14})/2 >= 48616,   E19+M+(B*+3D_{<=14})/2 >= 5588
```
on the no-018/no-genuine-026 face, where D13=0 and the original stronger unrounded source-specific demands may be kept. Here B* counts sources with both ends unanchored and is <=B−ceil(M/2) on that face: all ends eligible, and the M actual anchored ends must touch at least ceil(M/2) different sources. This substitution retains the joint allocation; it does not by itself improve the previous unconditional 24308 bound or prove a rank contradiction.

## What a single physical high switch forces on all blind points

Fix any source pair on a given δ, with positives P={p,q}. Let F be its common negatives, F_near those in the union of the two root neighborhoods, and W its remaining common negatives. The two roots see ten negatives each; if i of their two common neighbors are zero then |F_near|=18+i and |W|=17−r−i. Let y be any δ-blind point other than the two positive roots. There it is zero or negative in both inputs. Write a for the number of roots adjacent to y. At most 4−a neighbors of y can belong to F_near: each root has one common neighbor with y when adjacent and two otherwise, with repetitions only decreasing the count. All negative neighbors of y lie in F since it sees no switch shore. If y is a zero its required negative degree is 6+a, and if negative its required negative degree is 2+a.

At r=17, W is empty, so y cannot be zero, cannot see both roots, and cannot miss them both (it is in F_near). Thus every blind nonroot is negative and adjacent to **exactly one** member of P. At r=16, |W|<=1: again all other blind stations are negative, none sees both roots, and at most one misses both (then it is the unique far negative). At r=15, |W|<=2, and every blind zero must miss both roots and see both members of W; there are at most two such zeros.

## Entire radius-17 axis: closed-neighborhood complementation

On the original graph induced by all blind sites K define the closed neighborhood T(x)={x} union N_K(x). Every genuine candidate pair {p,q} at r17 therefore has T(q)=K minus T(p). This is an actual exact partition of **all** blind vertices, not just other used roots. Group vertices by equal closed neighborhood. Every class is a clique: two members sharing a closed neighborhood belong to one another's closed neighborhoods. A class with at least two vertices has closed neighborhood of size at most three, since its two adjacent members have only one common neighbor in the whole graph. In particular a class has at most three vertices. Each class has at most one complementary class, so used class pairs are disjoint in vertices. Edges between any one complementary pair of classes form a subgraph of a complete bipartite graph, not necessarily the full graph.

Two further real restrictions finish the cap. First no candidate vertex can have three neighbors. If p had leaves x,y,z, they would have identical closed neighborhoods and hence would form an original triangle. All three candidate source fields b_i at p have value +1 on their corresponding leaf and -1 on the other two (all blind nonroots are negative). Two such fields have a secondary coordinate ±2, hence squared distance at least 26 by the charge-one cost bound after a station shift.

For clarity an exact three-vector projection excludes these three sources. Let u_i=(b_i+(b_i+δ))/2+1/3 be the centered physical midpoint of each pair; it belongs to the real minus-four space and has squared norm 26−17/2=35/2. Its average u satisfies 3 times its scalar products with the three indicators p, {x,y,z}, Z=U union V equal to w=(4,0,-17). For 63Pi=27I−9A+J their Gram is
```
 K_m=[[28,3,34],[3,36,102],[34,102,850−72m]].
```
The middle 36 uses the six directed edges of the original leaf triangle; m is the internal edge count per switch shore. For t=K_0^{-1}w, the projector inequality gives 35/2−||u||²<=35/2−7(2w^t t−t^t K_m t)<=35/2−7w^t K_0^{-1}w=308/39. But the three pair squared distances are at least 26 each, so their variance is at least 78/9>308/39. This contradiction bounds every candidate degree by two.

Second, no path of three consecutive candidate edges has four distinct roots. Along such a path the four original closed neighborhoods alternate by complementation. Hence the induced original graph on roots 0,1,2,3 has the two chords 02,13 and no other edges. Every source has value -1 on both omitted roots. Apply exactly the actual station-counting equations of the [four-cycle theorem](https://github.com/mxym/math/commit/a346ba81eb3390609cf9cc4065dffcef89979284) now to the **three** successive sources. The two incident source comparisons have squared norm >=26, of which eight is on the roots, leaving at least eighteen differences outside. The small independent certificate below separates the 35 equality rows and these two necessary inequalities (with their actual shared station multiplicities and m,j parameters). It is supplied in full rather than treating an untested path as an extra four-cycle.

Thus the physical candidate graph consists only of single edges and three-vertex paths. If its edges are a matching there are at most four since K<=8. Otherwise pick a two-edge component with leaves x,y and common root p. The leaves are adjacent twins in the original blind graph. Any candidate edge outside that component must contain a common neighbor of x,y, since it dominates x and the two leaves have identical closed neighborhoods. That common neighbor is unique in the entire 99-graph. Thus any outside edges all share one endpoint, and there are at most two by the degree bound. This proves **at most four physical radius-17 pairs per unoriented true 034 line**, including all root pairs together. This extra bound does not replace the separate, often much stronger graph-wide 2D17<=B*+D10.

```python
from itertools import product, combinations
P=[(0,1),(1,2),(2,3)]; IJ=list(combinations(range(3),2)); R=list(combinations(range(4),2))
s=[[1 if v in e else -1 for v in range(4)]for e in P]
o=[[int(abs(v-w)==2)for w in range(4)]for v in range(4)]
b=[61,170,340,13,13,13,13,2,1,2,2,1,2,34,34,34,34,16,16,16,34,34,34,9,9,3,3,3,9,9,3,3,3,9,9]
expected=[61,170,340]+[14-sum(row)for row in o]+[2-o[v][w]-sum(o[v][i]*o[w][i]for i in range(4))for v,w in R]+[34]*4+[18-t.count(-1)for t in s]+[34]*3
for t in s: expected += [6+4*t[v]+sum(t[w]*o[w][v]for w in range(4))for v in range(4)]
assert expected==b
c=[6,-4,1,6,14,14,6,4,4,2,8,4,6,-2,-4,-4,-2,-2,-2,0,2,4,2,-2,-4,-2,0,-4,-8,-8,-4,-2,-4,-6,-4]
assert len(b)==len(c)==35
def dot(x,y):return sum(v*w for v,w in zip(x,y))
# exactly the first 35 equalities of the four-source table with three sources;
# the two incident norm-26 demands get nonnegative weight 2 apiece
assert dot(b,c)+2*(-18-18)<0
for h,a,f in product(range(8),product(range(2),repeat=4),product(range(2),repeat=3)):
 if any(h>(2 if f[j] else 6)+a[v]+a[w]for j,(v,w)in enumerate(P)):continue
 z=[1,h,h*(h-1),*a,*[a[v]*a[w]for v,w in R],*[a0*h for a0 in a],*f,*[v*h for v in f],*[v*w for v in f for w in a]]
 assert dot(z,c)-2*(abs(f[0]-f[1])+abs(f[1]-f[2]))>=0
cm=[0]*35; cm[1]=4;cm[2]=18;cm[20:23]=[2]*3
cj=[0]*35;cj[2]=2
assert dot(cm,c)>=0 and dot(cj,c)>=0
print('PASS: no three-edge radius-17 path on four distinct blind roots.')
```
