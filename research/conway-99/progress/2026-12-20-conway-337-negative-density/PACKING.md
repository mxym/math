# Packing tight six-sets on one 337 negative shore without unit 026

Zhang, Yongxian

Fix any 337 marking b and assume unit 026 is absent (absence among the markings eligible in the same fixed maximal extension suffices). In its negative graph D call a six-set tight if it has exactly seven edges. By the [six-point transfer](SIX.md), each tight set is a subdivided theta with path lengths 1,3,3 or 2,2,3. Let a,b' count the two types respectively (each unordered six-set counts once). Then
```
7a+6b' ≤45,          14a+13b' ≤92.
```
In particular there are at most seven tight sets, and if there are seven at most one is of type 1,3,3. No assumption on the presence of negative triangles or on the Seidel rank is needed. This is an upper bound, not a claim that any such set exists.

**The outer boundary is independent.** Write p,q for the original positives. Every tight S has an exceptional original zero z and a true 121 field v=b+(3I−A)1_S+1+d_z. On any original negative y outside S this gives v_y=−d_S(y)−[y~z]. Thus if y touches S, it touches S just once, misses z, and belongs to the independent negative shore of v. Hence all external negative neighbors of S are independent in the original graph. An original negative has D-degree 2+[i~p]+[i~q]. Consequently D has (2·35+20)/2=45 edges (each positive sees ten negatives), maximum degree four, and at most two sites of degree four: those are common neighbors of p,q. No edge can join two degree-four sites; its ends would then share both p and q.

**Intersections.** For distinct tight sets S,T write R=S∩T, Y=T\R. Any vertex of Y which sees R has just one R-neighbor, and all such vertices form an independent set in Y.

* If |R|=5, the triangle-free five-set R has at most five edges (six would force K₂,₃). The single vertex of Y adds at most one.
* If |R|=4, the triangle-free R has at most four edges. Two vertices in Y contribute at most two edges including their R-contacts, since two with contacts are nonadjacent.
* If |R|=3, then R has at most two edges; Y also has at most two. If all three of Y touch R there are no internal edges in Y, while if at most two touch R the total is at most six.
* If |R|=2 and the sites of R are nonadjacent, both need at least two T-neighbors in Y, since every site in any tight set has internal degree at least two. This forces all four of Y to touch R and hence to be independent, leaving only four edges of T.

Thus an intersection of size two is exactly an edge of each tight set. Moreover, it always lies on the **unique length-three path in a 2,2,3 theta**, in both sets. To see this inside T, mark the shared edge R. The sites of Y adjacent to R must be distinct and independent, with no double contact to R. In a 1,3,3 theta the pole edge has adjacent outer contact sites along either long path; an internal edge of a long path has the two adjacent poles among its external contacts; a terminal edge of a long path has the opposite pole adjacent to the next internal contact along that path. So none can be shared. In a 2,2,3 theta, an edge of a short length-two path has the other pole and the internal site of the other short path among its outside contacts, which are adjacent. Only length-three path edges remain.

**Edge accounting.** Each edge of D belongs to at most two tight sets. Indeed at least one endpoint has degree at most three in D; each set using that edge requires at least one more neighbor there, and different sets cannot use the same additional neighbor by the intersection bound. All poles across all tight sets are distinct: if two poles coincided, the corresponding three-neighbor sets would have union of size at least five, since the two tight sets share at most one other site. Also, a shared edge cannot be a terminal length-three path edge of both sets. If the two pole ends were the same we would have a repeated pole. If different, each endpoint would have D-degree at least 3+2−1=4, impossible on an edge. Thus each repeat consumes at least one occurrence of a central path edge, of which there are just b'. Counting the edge union gives 7(a+b')−b'≤45.

More precisely let k count shared edges central in one set and terminal in the other, and l those central in both. Each of the k has its terminal pole of D-degree at least 3+2−1=4. These poles are distinct: each 2,2,3 theta has just one terminal length-three path edge at any one pole, and two tight sets never have the same pole. Therefore k≤2. Since k+2l≤b', the number of repeated edges k+l is at most (b'+2)/2. The stated second inequality follows from 7(a+b')−(k+l)≤45.

## Refinement when negative triangles do occur

Let θ be the number of negative triangles and s the number on which the two positives touch the same vertex. The triangles are pairwise anticomplete when unit 026 is absent; each has two negative external incidences. No negative triangle edge can belong to a tight set: the tight set itself is triangle-free and an exterior negative point cannot touch it twice. On the θ−s triangles where the two positives touch distinct vertices, each vertex has negative degree at most three. Once its two triangle edges are unusable, it cannot belong to any tight set of minimum internal degree two. Thus neither outgoing edge of such a triangle can be spent on a tight set. This leaves at most 45−5θ+2s available edges.

There are at most two degree-four sites in the negative graph. Each of the s triangles uses one of them at its common contact with the positives. It has at most two available incident edges outside its own triangle and therefore cannot serve as a pole of a tight set. In the earlier central/terminal count this strengthens k≤2 to k≤2−s. Consequently
```
7a+6b'+5θ−2s ≤45,        14a+13b'+10θ−3s ≤92.
```
For example, since s≤2, at θ=7 there are at most two tight sets. At θ=0 the original bounds apply unchanged.
