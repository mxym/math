# Independent-sign unit 026: the low exterior height cases are impossible

Zhang, Yongxian

Let u=1_P−1_N be a signed-unit neutral norm-26 field in a hypothetical SRG(99,14,1,2), with both 13-site shores independent. A zero site has height h equal to its number of neighbors in either signed shore; write H_i for the number of sites of height i. We use the previously established height ceiling h≤5, the identity Aη=26·1−4·1_(P∪N)−5η with η=h on zero sites and η=0 on the independent shores, and the exterior budget
```
                  H_0 = 21−H_3−3 H_4−6 H_5 .
```
No Seidel-rank, automorphism, or other absent-shell hypothesis is made.

**Theorem.** If H_4=H_5=0, then H_3≥5. Also the profile H_3=H_5=0,H_4=1 is impossible.

Write Z for the H_0 zero-height sites. For z∈Z let d_i(z) count neighbors of height i. It has no signed neighbors. The height identity and degree fourteen give
```
  2 d_0(z) = 2 + d_3(z) + 2d_4(z) + 3d_5(z) − d_1(z).
```
Since P and N are independent and miss Z, Hoffman's bound α(G)≤22 gives α(Z)≤9. If an independent 9-set in Z is chosen, its union with P is a 22-coclique. Two distinct 22-cocliques exchange at least seven sites. A direct proof: any exterior vertex to a 22-coclique sees exactly four of its points by the degree and pair-incidence equality. For two such cocliques exchanging r sites, each site in one changed shore sees four of the other changed shore, and the common part sees none. Counting common neighbors of pairs in a changed shore shows that the exterior pair-incidence total is r(r−7), forcing r≥7 for r>0. Consequently two independent 9-sets in Z cannot differ by an exchange of at most six.

A useful consequence is that when Z is bipartite with 18 points, every component must have balanced bipartition: the sum of the larger parts is at least 9, and larger than 9 if one component is imbalanced. With 17 points, the sum of the absolute part imbalances is exactly one, so exactly one component is imbalanced. In either case a balanced component with at most twelve vertices can be switched between its two colors while keeping choices on the other components, contradicting the exchange gap.

## Zero through three height-three sites, and the lone height-four

If H_4=H_5=0 and H_3≤1, each z∈Z has degree in Z at most one; H_0≥20 then α(Z)≥10. If H_3=2, only a vertex adjacent to both high sites can have degree two in Z. There are at most two such vertices by codegree, so Z is a path forest on 19 vertices and α(Z)≥10.

If H_3=3, Z has 18 vertices, maximum degree two, and at most six vertices of degree two by the pair codegree budget on the three high sites. A degree-two vertex needs at least two of them as neighbors. Thus an odd cycle could only have length three or five. A triangle cannot have six high contacts because each high site contacts at most one vertex of it. On a 5-cycle a high site can touch at most three vertices: three consecutive contacts would give two common neighbors on the edge between the high site and the middle of those consecutive vertices. The required ten contacts therefore cannot fit. Hence Z is bipartite. All components must be balanced, and there is more than one since an 18-vertex connected path or cycle has at least 16 degree-two sites. A small balanced component contradicts the exchange gap.

If H_3=H_5=0 and H_4=1, Z again has 18 vertices and maximum degree two. Every Z-degree-two vertex sees the one height-four site. Therefore a cycle would lie in that site's neighborhood, which is a matching. There are at most six degree-two sites, since the height-four site uses eight incident edges on the signed support. Again use the balanced-component contradiction. The H_5=0 condition is explicit; the global height ceiling rules out any taller exterior site.

## Four height-three sites

Suppose H_3=4 and H_4=H_5=0. Then |Z|=17, Z-degree is at most three, and Z has no triangle: a triangle requires six high contacts but each of the four high sites can touch it at most once. Each high site has eight exterior neighbors whose heights sum to 11 (its six signed neighbors contribute zero to η). It sees at most four zero-height sites; if it sees four, all three other high sites must be adjacent to it. At most one high site has that property, because two would be adjacent with the other two as common neighbors. Thus total high-to-Z incidences are at most thirteen.

A degree-three site in Z must see all four high sites. There are at most two such vertices, and if there are two then they consume every high-pair common-neighbor slot, so there is no degree-two site in Z. The degree-three stars (whether their centers are adjacent or not), plus a matching and isolates elsewhere, then yield an independent set of at least 10 on Z. If there is just one degree-three site, there are at most four degree-two sites, each needing at least two high contacts. If Z is bipartite in this case, every component has at most eight vertices: for a connected component of order v its degree sum is at most v+6, while it needs at least 2(v−1). There is a balanced component, because there are several components and at most one may be imbalanced. The exchange gap excludes it. If Z is nonbipartite in this case, its odd cycle uses the degree-three vertex and all four degree-two vertices, so it is a 5-cycle with one attached leaf. Its independence number is three; the remaining eleven sites induce only a matching and isolates. To avoid an independent 10-set they must contain five isolated edges, any of which can be switched in an independent 9-set to violate the exchange gap. Thus no vertex of Z has degree three.

Now at most six Z-sites have degree two, by the thirteen-contact bound. If Z is bipartite, all components have at most eight vertices (there are only six degree-two sites), and again a balanced component can be switched. Otherwise there is a unique odd cycle C5, and the other twelve vertices have at most one degree-two site. If their independence number is at least seven, an independent pair on C5 makes an independent 9-set and can be switched by exchanging one vertex. Hence their independence number is six, which forces six isolated edges: a 3-path would raise it to at least seven. We have proved that Z is C5 plus six isolated edges.

## The forced C5 cannot be supported

Each C5 vertex has at least two high neighbors, so the cycle receives at least ten contacts. A high site touches at most three cycle vertices. A triple of such vertices contains exactly one adjacent cycle pair (not zero, since the C5 independence number is two, nor two, by the consecutive-contact prohibition). It uses two nonadjacent cycle pairs as well, and each nonadjacent pair can accept at most one high witness because it already has the intervening cycle vertex. Thus at most two high sites touch triples, and the contact counts on the C5 are exactly 3,3,2,2.

Each triple-contact high site needs a high neighbor, since it sees at least three zero-height sites among its eight exterior neighbors, and five neighbors of height at most two cannot sum to 11. The two high triples must meet in exactly one cycle vertex: two common cycle vertices would duplicate either an adjacent edge's cap or the residual slot of a nonadjacent pair. This common vertex cannot be the isolated vertex in both triples (on C5, the triple with a given isolated point is unique). Hence it is an endpoint of an adjacent pair in one triple, and the two high sites cannot be adjacent: the associated high–cycle edge already has its triangle completed. 

A double-contact high site whose cycle pair is adjacent also cannot neighbor a triple high site. It cannot be disjoint from the triple, since the complement of a triple having one edge is a nonadjacent pair. At any common cycle vertex its own edge to that vertex already has a cap in its adjacent cycle pair. Finally a nonadjacent double pair must be the one remaining unused nonadjacent cycle pair. Up to rotation and reversal the two allowable triples are {0,1,3} and {0,2,4}; this follows by checking the five triples with one adjacent pair, or reflecting the alternative {1,2,4} across the edge {0,1}. The unused pair is {1,4}, and it contains an endpoint of the unique adjacent pair in each triple. It therefore blocks high adjacency for the same unique-cap reason. The triple highs have no possible high neighbor, a contradiction.

The result does not exclude an independent-sign 026 with at least five height-three sites, or general height-four/height-five profiles.