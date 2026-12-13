# Eight H-pairs and mark degree 69: equality conditions

Suppose an even binary code of length 21, size 44 and minimum distance at least ten has exactly four unordered distance-twenty pairs. Append a column of ones to its sign matrix to form $U$, where $U^\top U=44I+2P$ and $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2=68$. Delete the eight endpoints, leaving $Z$ with $E=25$ unordered pairs at distance twelve and $h=16$ endpoints $H$ of pairs at distance eighteen. Put $W=Z\setminus H$. Assume the sum $A$ of distance-fourteen degrees on $H$ is 69.

**Theorem.** The number $l$ of arms from cubics to degree-two rows must be **20**. Two necessary alternatives are described in Sections 3–4. In particular the case $l=18$ is impossible. The five-TT4 subgraph and the nine-row estimate in Section 4 are conditional on the indicated alternatives; they do **not** cover the six-TT4 case.

The separate ADDENDUM.md in the same directory rules out one of the two five-TT4 cases and sharpens the other. This does not exclude $A=69$ or assert any remaining type is realized. The optional **sh replay.sh** (Python 3.10+, sha256sum and cmp) checks the small arithmetic splits and the admissible subsets of the nine-row graph under the spacing condition, not the earlier inputs.

## 1. Prior inputs and the exact weight budget

Use the profile and marks results at 86d1801fc3491778374ee408f5c3cacfa3fae0e6. Contacts, marks, arms and H-pairs mean distances twelve, fourteen, sixteen and eighteen in $Z$, and degrees refer to arms. There are eight H-pairs with no incident arms. The ten cubic vertices $T$ and ten degree-two rows (K-rows) partition $W$. The ordinary sign rows sum to zero. For mark and contact degrees $p_v,q_v$ we have $q_v=5-2p_v$ on $T$ and $q_v=8-2p_v$ on K-rows. The arm graph has girth at least six. Write $l_v$ for the number of K-neighbours at a cubic, so $\sum_T l_v=l$. Every cubic has $1\le p_v\le\min(2,l_v)$.

The graph on $T$ induced by arms is a union of paths of at most four vertices each, counting isolates as paths. There are $m=(l-10)/2$ paths. Let $z$ count isolates, $u$ those isolates with one mark, and $y$ the number of **nonisolated endpoints of paths** with one mark. Internal path vertices have $l_v=p_v=1$. There are at least five H9 (pairs with nine marks), since $A-4h=5$. We will use the following consequence from the earlier marks result: any three distinct one-mark cubics must have a contact among them. Indeed some H9 anchor misses their three marks, and without an internal contact these three rows would violate its exterior bound $3(3-2)>E-23=2$. Three consecutive one-mark cubics are therefore forbidden, since the two outer vertices would be siblings at distance ten. In particular a four-vertex path has no one-mark endpoint, and a three-vertex path has at most one.

A TT4 is a four-mark K-row adjacent to two cubics. Write $n_4$ for their number, $r=\sum_T(l_v-p_v)$. In this profile the earlier incidence weights $\kappa_v$ at cubics are:

* 2 at a one-mark isolate;
* 1 at a two-mark isolate or a one-mark nonisolated endpoint;
* 0 otherwise.

Call a vertex with $\kappa_v=1$ a unit vertex. Write $R=\sum_T l_v\kappa_v=2r+z+u$. By Sections 1–2 of the earlier marks result, every TT4 receives weight at least two and $n_4\ge70-A+r=1+r$. The waste $D=R-2n_4$ counts all weights sent to K-rows other than TT4 and the excess over two at each TT4. Each one-mark isolate wastes at least two: an incidence outside TT4 loses two, and if all three go to TT4 the local theorem of 70aeaf7117e63ab5d1e2200ab5affd506da4e9fc forces positive weight at every opposite end, losing at least three (one at each), as proved there in the marks argument. Thus
$$
 2u\le D\le z+u-2,\qquad z-u\ge2 .
$$

The earlier marks result gives $l=18$ or 20 at $A=69$. The path size bound $10\le4m-3z$ gives respectively $z\le2$ or $z\le3$.

Define a simple graph $Q$ on the unit vertices by joining them whenever they share a TT4 neighbour. Two such neighbours for the same pair would give a four-cycle. Each edge represents a different actual TT4, so a path of $d$ edges lifts to a path of $2d$ arms. In particular two endpoints joined by an actual arm on $T$ have distance at least three in $Q$ (infinite distance allowed), by girth.

## 2. Isolates and exclusion of $l=18$

If $z=2$ then $u=0$ and $D=0$. All unit incidences are paired with another unit at a TT4, since there are no weights of two and every TT4 must receive at least two. Hence $Q$ has two vertices of degree three, namely the isolates, and $y$ vertices of degree two. Each isolate needs three distinct neighbours, so $y\ge2$.

At $l=18$, $m=4$ and $z=2$; the other two paths have four vertices each. Thus $y=0$, impossible.

Now $l=20$ and $m=5$. If $z=3$, the two other paths have sizes four and three, so $y\le1$.

* If $u=1$ then $D=2$. The one-mark isolate cannot have all three incidences at TT4, as that would lose at least three. A non-TT4 incidence consumes both units of waste. Every unit incidence must therefore be at a TT4 opposite a unit vertex (a weight-two opposite would incur excess). But there are at most $2+y\le3$ unit vertices, too few for a unit isolate to have three distinct neighbours.
* If $u=0$, there are three unit isolates. Their nine incidences and the $2y$ other unit incidences give $R=9+2y$. Thus $D$ is odd, necessarily one. TT4 edges always join two units here. With $y=0$ at most three such edges could use six of nine incidences. With $y=1$ there are exactly five edges, on four unit vertices, so $Q$ is $K_4$ minus one edge. Its degree-three vertices are both isolates; at least one degree-two vertex is a one-mark endpoint.

## 3. The $l=20,z=2$ alternatives

The three nontrivial paths have sizes $4,2,2$ or $3,3,2$. Therefore $2\le y\le4$.

**Two endpoints.** At $y=2$ the degree sequence of $Q$ is $(3,3,2,2)$, again $K_4$ minus an edge. Its two degree-two vertices are the one-mark endpoints.

**Three endpoints.** At $y=3$ the graph has degrees $(3,3,2,2,2)$. If the two degree-three vertices are not adjacent they exhaust the other six incidences, yielding $K_{2,3}$. Otherwise they have four incidences to the other three vertices, so there is one edge among those three. The third vertex joins both degree-three vertices and the two ends of that edge go one to each. This is the theta graph with lengths $1,2,3$ between the degree-three vertices. In both cases the three degree-two vertices have pairwise distance at most two in $Q$. Thus no two can be adjacent in the arm graph. The only possible paths are $3,3,2$ with one such endpoint on each path. This case has **six** TT4 and remains separate.

**Four endpoints.** At $y=4$ there are two possibilities.

1. Shape $4,2,2$. The four one-mark endpoints form two arm pairs. No vertex of $Q$ can be adjacent in $Q$ to both members of an arm pair. Thus the two degree-three vertices must be adjacent to one another, since each can see at most two endpoints. There are just two edges of $Q$ among endpoints, and they form a matching across the two arm pairs: no endpoint can see its own mate, or both members of the other pair. Combining these two length-two lifts with the two arm pairs gives an actual six-cycle. Four endpoint pairs on this cycle (the two arms and two sibling pairs) are clean of contacts. Hence each of the two remaining opposite endpoint pairs must be in contact, by the three-one-mark rule. But the six sign rows would have squared sum at most $6\cdot26-6\cdot24-2\cdot8<0$.
2. Shape $3,3,2$. Both ends of the two-vertex path and one end of each three-vertex path have one mark. All K-rows are TT because $l=20$. Every incidence of a unit vertex to a K-row has been used in $Q$. Thus the other K-rows form length-two paths among the four remaining cubics: on the first three-vertex path its middle $m$ and the other endpoint $a$, and on the second the corresponding $n,b$. Upon suppressing these K-rows the graph on $m,n,a,b$ is simple, of degrees $1,1,2,2$. The edge $ab$ is necessary, since otherwise $m,n$ cannot absorb four incidences. Neither $ma$ nor $nb$ may occur in this graph, since they already occur as direct arms. Hence $mb$ and $na$ must occur. The two lifted paths $m$ to $b$ and $b$ to $a$ now form with the arm $am$ a forbidden five-cycle.

This finishes the path split.

## 4. The five-TT4 case only

The two cases giving $Q=K_4$ minus one edge are $(z,u,y)=(2,0,2)$ and $(3,0,1)$. In either one, call the degree-three vertices of $Q$ $a,b$, the degree-two vertices $c,d$, and denote the five distinct TT4 by $ab,ac,ad,bc,bd$ according to their endpoints. Thus the required nine rows consist of these four cubics and five K-rows.

**Odd norm.** These nine rows already have ten arms. The sum of their 21-coordinate sign rows has an odd entry in every coordinate, so its squared norm is at least 21. On the other hand it is at most
$$
 9(9+20)-10\cdot24=21 .
$$
This is the ordinary sign space, with no extra column. Every additional arm, internal mark or internal contact would decrease this last bound strictly. Therefore there is none. Every coordinate of the sum has absolute value one.

**All possibilities for three marks.** A fixed H-pair cannot mark two rows at arm distance one or two in this subgraph. Every row marked to it disagrees with it throughout its three agreement positions by the distance sum. For adjacency each arm here has a cubic endpoint. If that cubic is marked, each of its three neighbours has mismatch count on the triple equal to the number of triple places in its agreement block with the cubic. Each count is at least one (otherwise the two distances to the H-pair sum to eighteen), so by disjointness each is exactly one. None is marked. This is the closed-star rule of 8e5ecae82037e76388407e8d937915645cd7c22e. For distance two, the marked rows are siblings. Their common neighbour would have to match the H-pair on all three positions (otherwise it agrees with both siblings there, impossible), violating minimum distance to the H-pair.

It follows that a marked subset of the four cubics has no pair of adjacent vertices **in $Q$**, since each such pair shares its TT4. Among the TT4, a marked subset is a matching of edges of $Q$ and cannot use a marked cubic. Two disjoint edges use all four cubics. Three cubics cannot occur. Thus the only possible three-row set is $c,d,ab$ (the only two nonadjacent vertices of $Q$ together with its remaining edge), and no larger set is possible. This is a necessary condition, not a realization. At least one of $c,d$ has just one mark in total. Distinct H-pairs have disjoint endpoints, so at most one H-pair may attain three. The eight H-pairs together therefore receive at most $3+7\cdot2=17$ marks from these nine rows.

**Internal mark budget.** Let $M_W,M_H$ count unordered marks within $W,H$ respectively and $C_H$ unordered contacts within $H$. The five TT4 have twenty marks in total, and the four cubics have six or seven according as there are two or three two-mark isolates in $Q$. No such mark is internal to the nine rows, so each mark from them to the other eleven rows of $W$ is a distinct unordered mark there. Hence
$$
 M_W\ge 26-17=9\quad\text{or}\quad M_W\ge27-17=10,
$$
respectively. Since total mark degree is 120 and $A=69$, subtraction gives $M_H=9+M_W$. Thus for $V=\tfrac12\sum_Hv$,
$$
 \|V\|^2+2C_H=\tfrac14\,16\cdot36-8\cdot8-4M_H=44-4M_W\le8\quad\text{or}\quad4
$$
respectively. This final inequality uses the five-TT4 subgraph and is not asserted for the two six-TT4 possibilities.

Reproduction archive: `binary-a21-k68-25-contacts-eight-h-69-equality-v2-20261213.zip`, SHA-256 `913a7e541b41288f39d7693c2f06ef572a054ca27d24721fa9f0715239122183`.
