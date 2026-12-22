# The excess-(3,7) split cannot have negative girth seven

Zhang, Yongxian.

In a true337 with no signed-unit 026, if its 35 negative sites have two connected components and contain no cycle of length at most six, their edge excesses can only be **(4,6) or (5,5)**. The argument is independent of Seidel rank and also works with absence in the same eligible maximal extension. This removes (3,7), in addition to the earlier rank-independent exclusion of (2,8). It does not remove (4,6) or (5,5).

## Necessary integer constraints for the component of excess three

Write n for its order, x,y for the counts in the two positive root-neighborhoods, h for the number belonging to both, and e for its number of edges minus vertices. For any whole component x+y=2e, here x+y=6; the previously proved height theorem gives x,y≥2, and 0≤h≤2. Up to interchanging the roots x,y are (2,4) or (3,3). Each negative has internal degree 2 plus its number of root incidences.

For a girth-at-least-seven component, the nonbacktracking paths of lengths 0,1,2,3 from a fixed vertex have distinct endpoints. Summing over vertices, on putting t_v=d_v−2, their counts give
[
 n^2\ge 7n+24e+6h+2\sum_{uv\in E}t_ut_v.
]
Indeed length one gives 2n+2e, length two gives 2n+8e+2h, and length three counts the oriented edge sum of (d_u−1)(d_v−1), giving 2n+14e+4h+2Σt_ut_v. Also Σt_ut_v≥max(0,5e−2h−n): there are 2e−2h degree-three sites and h degree-four sites, hence 6e−2h high-degree stubs. At most 2(n−2e+h) are paired to low-degree sites; each high-high edge counts at least one in the sum. This implies n≥13 for e=3 and n≥19 for e=7 (at 18, the e=7 right side is 328,330,332 for h=0,1,2; the inequality also fails for all smaller positive n). Thus 13≤n≤16 for the smaller-excess component.

For completeness, any component containing a common negative neighbor H of the two roots (a hat) has ≥15 sites at girth at least seven. Fix either root p. If H has a private p-neighbor at distance one there is nothing to show for this root. Otherwise the unique link mate of H at p must be a zero z in the four-site p-near deck, since the other hat is nonadjacent to H. As z is adjacent to H and shares their common neighbor p, z cannot hit any of the four negative neighbors of H. Each of the other three deck members already shares neighbor p with H and therefore hits at most one of the four negative neighbors of H. One neighbor v of H is missed by this whole p-near deck (and is not adjacent to p). It needs two common neighbors with p. H supplies one, the other cannot be the other hat (the hats already share p,q as their two common neighbors); hence it is a private p-negative. The same holds for q, with distinct private sites. Write a,b for the numbers of private sites at distance one and two from H. The radius-three tree has at least 1+4+(4+a)+(4+a+b)=13+2a+b sites, and a+b≥2. Thus n≥15+a. This uses no negative triangles provided the stated girth holds.

We apply the three-pool integer variance from [the whole-component height identities](2026-12-20-conway-337-negative-density/COMPONENT-HEIGHTS.md). With B(m,T) the least sum of m integer squares at fixed total T (write T=mk+s and take (m−s)k²+s(k+1)²), the necessary nonnegative slack is
[
 6n+2n^2-6(x+y)-2h-x^2-y^2 - B(4,2n-4x-h)-B(4,2n-4y-h)-B(54,8n+2(x+y)+2h).
]
For n=13,14 the hat bound requires h=0. For n=15,16 all three h values must be checked. The rows below give the slack for x:y=2:4 and 3:3, respectively.
```
n   h       2:4   3:3
13  0        -4     6
14  0       -12    -2
15  0       -24   -14
15  1       -18    -8
15  2       -12    -2
16  0       -32   -22
16  1       -26   -16
16  2       -20   -10
```
The sole outstanding case is n=13,h=0,x=y=3.

## The remaining six-branch subdivision

There are six degree-three vertices and seven degree-two negatives. Suppressing the degree-two vertices gives a connected cubic multigraph on six vertices, with edge weights equal to lifted lengths. Every weight is at most five by the no-026 far-path theorem: at most four successive degree-two (far negative) vertices. A loop would then give a cycle of length at most five. A parallel pair consumes at least five of the seven subdivisions, since its weights sum to at least seven. The other four branch vertices induce ≥5 core edges: at most two stubs run from the double-edge endpoints into those four vertices. In their induced core a parallel pair would require five additional subdivisions; if simple, ≥5 edges on four vertices contain a triangle that requires four. At most two remain. The core is therefore simple.

The complement of a simple cubic graph on six vertices is a disjoint union of cycles: either C6 or two C3. The two possibilities for the core itself are the triangular prism and K3,3. In the prism the two disjoint triangles each need at least four subdivisions, exceeding seven. In K3,3 put its seven subdivisions in a 3×3 matrix, one entry per edge. Each 2×2 rectangle must sum to at least three. Fix any two rows and sum the three column-pair inequalities: twice the total of these rows is ≥9, hence the two rows sum to ≥5. Each of the three individual rows sums to at most 7−5=2, a contradiction. This disposes of (3,7).

Dependencies: the no-026 root/zero decomposition and whole-component height identities, far-path theorem `2026-12-20-337-short-paths.md`, and earlier excess-two result `2026-12-22-337-excess-two-girth-six.md`. The argument is entirely finite arithmetic and elementary combinatorics; no search or solver is used.