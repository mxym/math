# At most 21 six-grid triangles and 161 nine-point grids, without any rank hypothesis

Zhang, Yongxian

Let X be any strongly regular graph with parameters (99,14,1,2). A *grid* is an induced 3 by 3 rook graph, and g(C) is the number of such grids containing a graph triangle C (necessarily as one of its six lines). Call C **full** when g(C)=6. A *matched* pair of triangles is disjoint with three cross edges; a *far* pair is disjoint with no cross edge. We obtain
```
number of full triangles ≤ 21,
number of distinct grids ≤ 161.
```
If there are 21 full triangles, the 231 graph triangles resolve into seven spreads (partitions of the 99 vertices into 33 triangles). Equality at 161 grids forces that resolution and every non-full triangle to lie on exactly four grids. These bounds are conditional necessary graph properties, not a construction or an exclusion of any whole rank. In particular the six-grid condition is a local property, not a regularity assumed for every triangle.

## The actual subgraph around one full triangle

We recall the short [triangle neighbourhood argument](https://github.com/mxym/math/commit/6998d30dab2bafd2ea699b83c5b5e7872540c707). Each of the 36 vertices in L adjacent to C has a unique centre label (its neighbour in C); the other 60 vertices R have none. Every point of L has precisely one L neighbour of each of the three labels: for its own label take the triangle cap of its edge to the centre; for each other label use the second common neighbour of that centre site. Thus the three within-label edges form perfect matchings on their respective label classes, as do the bipartite graphs between label classes. Each component of L has the same even number of vertices of each label, so its order is a multiple of six. A six-component is either a triangular prism or K(3,3), by the three matchings between its pairs of points. K(3,3) would give three common neighbours. A prism together with the centre is a real grid; conversely a grid on C uses an entire six-component. Consequently g(C) is in {0,1,2,3,4,6}: five six-components would leave a sixth.

Suppose now C is full, with prisms indexed h=1,…,6. Denote the two disjoint row triangles of a prism by A_h,B_h. A remote point sees at most one vertex of each prism. In fact an adjacent same-row pair has its cap in that row, a vertical edge is capped on C, and nonmatched vertices of opposite rows already have both their common neighbours inside the prism. The remote point also has two common neighbours with each of the three vertices of C, so it sees six distinct points in L, exactly one in each prism. These six neighbours are independent, as they belong to distinct components of L. They lie in six different pairs of the seven-edge matching induced on the fourteen neighbours of the remote point. The matching partners of these six and the remaining matched pair are all remote. In particular each remote vertex belongs to **precisely one** triangle contained in R: the two unused remote neighbours form this triangle, and all others are already paired to L. Thus exactly 20 far triangles partition R; together with C and its twelve prism rows they form a spread.

No disjoint triangle has exactly two cross edges to C. Otherwise it would contain two vertices in L and one in R; disjoint-triangle cross edges are a matching by the unique triangle cap. The L-L edge would need a cap in R, but all edges of the six prisms are capped in their own row or on C. The matched neighbours of C are exactly the twelve prism rows.

## No two full triangles are far

Let P=(3I−A+J/9)/7, the real orthogonal projector onto the eigenvalue −4 subspace; this follows from A²=12I−A+2J and A1=14·1. For any graph triangle U put v_U=7P1_U. Then
```
v_U·v_V = 7(3|U∩V| − 1_UᵀA1_V + 1),      v_U²=28.
```
For distinct triangles the product is zero if they meet (one common point, four internal cross incidences and no additional cross edge by the unique caps); for disjoint triangles it is 7 times one minus their number of cross edges.

The six d_h=v_Ah−v_Bh are mutually orthogonal and perpendicular to v_C. They have square 84: each pair of rows of the same prism has three cross edges; rows in different prisms have no cross edge. If E is any of C's 20 far triangles, write m_h for its number of cross edges to A_h. Its three vertices each see one point in this prism, all distinct (a shared L witness would be a second cap of an E edge), so the number of cross edges to B_h is 3−m_h. Now v_C·v_E=7 and d_h·v_E=7(3−2m_h). Bessel gives
```
  7/4 + (7/12) Σ_h (3−2m_h)² ≤ 28.
```
Thus at most four of the six prisms have m_h=0 or 3: h homogeneous coordinates would contribute 6+8h to the square sum, whose upper bound is 45. At least two prisms therefore give rows with **exactly two cross edges** to E. A full E cannot have such a row, by the preceding local argument. In particular two full triangles can never be far.

## Packing closed matching neighbourhoods inside the 231 actual triangles

Let E be any triangle (not necessarily full). If a full C is matched to E, the latter is one row of a prism around C, and they are parallel lines in a real grid. Viewed from E, the other two parallel grid lines, one of them C, fill a whole six-component of L_E. Thus all full matched neighbours of E belong to **one** such prism: full neighbours in different components would be far from each other. A six-prism has only two triangles. If E has two full neighbours C,D, those are matched to one another and E is their unique parallel third triangle. Uniqueness follows also by fixing the six-component around C containing D.

As a result the graph on full triangles, joining matched pairs, consists of isolated points, edges, and triangles: its maximum degree is two and two neighbours of a vertex are adjacent. Let the component counts be u,v,w. Take each component's union of *closed* matched neighbourhoods in the set of **all** 231 triangles. Different components give disjoint unions, since a common neighbour of two full triangles forces them matched. Each closed neighbourhood has size 13. For a matched full pair the two closed neighbourhoods intersect in exactly three objects (the two lines and their unique parallel third); for a full triple all pairwise intersections are this same three. Hence
```
    13u+23v+33w ≤231,       n_full=u+2v+3w,
    11 n_full + 2u+v ≤231.
```
In particular n_full≤21. Each of the other 231−n_full triangles lies on at most four grids. Counting the six lines of each grid gives 6G≤6n_full+4(231−n_full)≤966, proving G≤161.

If n_full=21, equality requires u=v=0,w=7 and all closed unions cover all triangles. For a full triple C,D,F in one prism-grid we have v_C+v_D+v_F=0 (their pairwise products are −14 and all three squares are 28). A triangle E far from C is matched to exactly one of D,F: the other two products must sum to −7, and a full triangle has no two-edge contacts, leaving only −14,+7. Conversely, outside the triple any matched neighbour of D or F is far from C: its products with the other two full lines sum to 14 and each is at most 7. Thus this component's closed union is precisely the spread already obtained around C: C, its twelve matched neighbours, and its twenty far triangles. The seven unions are disjoint as sets of triangles and collectively partition all 231 triangles. The additional equality clause for G follows from the flag count.

Run `python3 -I -B verify.py` (standard library only). It reconstructs all cross-matchings for a six-vertex component, the neighbourhood/six-grid products and 60-vertex matching bookkeeping, checks Bessel on all 4⁶ integer profiles, and enumerates all possible packing populations. No search for a graph, floating point calculation or external data file is used.
