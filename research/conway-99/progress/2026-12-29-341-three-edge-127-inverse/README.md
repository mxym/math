# Three-edge 127 fields: at most 36 per actual two-double 341

Zhang, Yongxian

Let A be the number of positive-charge genuine 127 fields of a putative
srg(99,14,1,2), E their total number of positive-shore edges, and A3 the
number with three such edges. Let M2 count positive-charge raw 341 fields
with two negative doubles. These are *not* unit 341 fields. At every rank
and independently of the marker palette,
```
E - 2A <= A3 <= 36 M2.
```
This prices a real inventory, rather than the number of all norm-41
fields, or a separate charge for each choice of an edge. No existence or
nonexistence conclusion for a full palette by itself is asserted.

**Anchor.** Write K for the graph adjacency, d_x=(3I-K)e_x and
D_S=sum_{x in S}d_x. A field of charge q has K F = -4F-2q 1 and
sum F = -11q. By the [three-edge 127 classification](../2026-12-29-genuine127-three-matching/README.md),
the positive shore P of a three-edge 127 Y consists of three disjoint
edges on M (six vertices) and two isolated vertices i,j. The field
F=2Y-D_P-1 is a raw 341 with precisely two negative doubles i,j, the
two positive singles h,k (the common neighbors of i,j), and 31
negative singles L. Thus i,j are nonadjacent, and h,k cannot be adjacent:
otherwise their edge would have two common neighbors. We only have to
bound inverses for a field F that actually has at least one inverse.

At i and j the field equation gives neighbor sum 2. Since h,k already
supply 2, no L vertex neighbors i or j. At each of h,k the equation
gives neighbor sum -10; the two doubles contribute -4, so each sees six
of L. Their six-sets are disjoint since i,j exhaust their common
neighbors. At v in L the equation gives neighbor sum -2, so the
graph induced on L has degree 2 plus the number of positive neighbors.
It has 19 degree-two vertices, 12 degree-three vertices, and 37 edges.

At a matched endpoint the formula F(v)=deg_P(v)-2 gives F(v)=-1.
Consequently every inverse gives an induced matching on a six-set
M in L, and M determines Y from
```
2Y = F + d_i + d_j + 1 + D_M.
```
In particular, if two different M occur then
(I+K)1_(M symmetric-difference M')=0 modulo 2. Notice also that
T=F+d_i+d_j+1 vanishes on all of L.

**The binary equality case.** For any nonempty support S of a vector
annihilated by I+K modulo 2 let s=|S| and a be its induced edge count.
Every exterior degree d(v)=|N(v) intersect S| is even. Since a pair in S
has two common neighbors, or only one when adjacent,
```
14s-2a = sum_out d(v)
       <= 2 sum_out binom(d(v),2)
       <= 2 (2 binom(s,2)-a).
```
Thus s>=8. For s=8 equality holds at both steps: every exterior degree
is 0 or 2, and no interior vertex is a common neighbor of two vertices
of S. Every interior degree is odd by the binary identity, so is exactly
one. These conclusions use the actual full graph, including all exterior
vertices.

**Multiplicity of one marked physical edge.** Fix an edge e of L. For
each of its m inverses (meaning e is one of the actual three positive
edges), remove its two endpoints from M, leaving a four-set R inducing
two independent edges. For two distinct inverses the symmetric
difference of their R sets has size at most eight; hence it has size
exactly eight. The R sets are therefore disjoint, and their union induces
a matching by the equality case. In particular there are no cross edges.

If m>=2, every vertex outside one fixed R has at most two neighbors in
it: vertices of another R' have none, and other vertices lie outside the
weight-eight equality support R union R'. For one R, the total degrees
towards outside are 52. Counting the common neighbors of pairs of R gives
10 (two edges with one witness each, four nonedges with two each, and
no interior witnesses). Hence exactly ten vertices have two neighbors
in R, and 32 have one. For any pair R,R', the 32 one-neighbor vertices
are the same because exterior counts into R union R' are 0 or 2. The
two-neighbor sets are disjoint across different R, disjoint from the common
32, and disjoint from all 4m points of the R sets. Thus 32+14m<=99, or
m<=4. The bound is automatic if m=0 or 1.

If a vertex v of L outside e sees just one endpoint of e, it lies in
none of the R (the six-set is an induced matching). For each inverse,
integrality of 2Y(v)=T(v)+D_M(v) and T(v)=0 makes its number of
neighbors in R odd. The R sets are disjoint, so deg_L(v)>=1+m. This is
impossible for m>=3. Consequently both endpoints of such a heavily
used e have exactly the same other neighbors in L. Each has at least
one, and an adjacent pair has at most one common neighbor in the entire
graph. Both endpoints therefore have degree two in L and lie in an
L-triangle.

Count these exceptional edges. A degree-two vertex can appear in only
one L-triangle. A triangle with three low endpoints contributes three
exceptional edges at cost three low vertices; one with two low endpoints
contributes one at cost two. Thus their number is at most 18:
with a mixed triangle the cost exceeds the number of edges by at least
one out of the 19 available vertices; otherwise it is a multiple of
three at most 19. All other edges cost at most two inverses and
exceptional ones at most four. Summing over the 37 possible marked edges,
each actual inverse counted exactly three times, gives
```
3 A3(F) <= 2*37+2*18=110,  A3(F)<=36.
```
Summing over actual F proves the upper bound. Every genuine 127 has at
most three positive edges, so E-2A<=A3, proving the other half.

**Original rank-38 coordinates.** M2 = 4158*344*a334 = 4158*344*a3296.
The first atom counts an unordered nonedge with values (-2,-2); each such
field pays once. The second counts a length-two path with values
(-2,+1,-2): there are 8316 rooted unordered-tip paths, and two per
two-double field. The raw 341 classification cited above rules out any
other field with two negative doubles. Neither W atom has a C correction.
In particular, when genuine 226 is absent,
```
693*344*a774 - 2*(G127-18 N018) <= 36*4158*344*a334.
```
E=693*344*a774 on this face by the same 127 positive-edge debit. The raw
G127 has exactly 18 nonunit one-double translates per unoriented true
018 axis (9 tips at each orientation); absence of 226 removes the other
nonunit family. Do not use these two substitutions unchanged if 226 is
present. The geometric inverse bound does not require this absence.

Replay with Python standard library:
`python3 -IB verify.py [path/to/2026-12-21-rank38-six-type-convex/replay.tar.gz]`.
