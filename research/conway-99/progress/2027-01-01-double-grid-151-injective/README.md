# A single genuine 151 cannot own two distinct neutral double grids

Zhang, Yongxian

Assume only an SRG(99,14,1,2), at any rank. A matching octad is an induced
four-edge matching whose outside vertices each touch zero or two of its points.
Choosing two matching edges positive and the other two negative gives a true
neutral 028 field by applying half of `D=3I-Adj` to the signed octad. A
double grid is one unordered field axis {f,-f} with two such octad splits.

**The genuine native 151 assigned to a double grid determines the entire
unoriented double grid.** In the notation of the
[earlier exact grid counts](../2026-12-21-native236-reciprocal-bad-caps/literal-octad-double-grid.md),
if S is the eligible true native 151 stock with at least two isolated cubic
negative components of order eight, then **I₂≤2S**, improving 6S.
Consequently 6O=Igrid+I₂≤I+2S. The conclusion does not assert S=0; in
particular two isolated cubic components without grid signs are not excluded.

## Reduction to three cubic components with two signings on the common one

Write the two octads as A∪B and C∪D′, with positives A,C. The cited
rank-free theorem shows that U=A∪D′ and V=B∪C are anticomplete connected
cubic eight-sets and that H=−1−D 1_U=−1−D 1_V is an actual native 151.
H has 31 negatives; U,V are separate negative components. Given just U,V
and H there is already at most one unoriented axis, by the two connected
four-by-four sectors of the one-touch bipartite graph in that theorem.
In particular, two different double-grid axes with owner H require three
pairwise anticomplete cubic components U,V,W, and the two pairs can be named
(U,V), (U,W). Every point outside these 24 has equal contact k=0,1,2
into all three, since D 1_U=D 1_V=D 1_W. H equals k−1 there. The
respective populations are 7,48,20. Denote the two axes f and g in any
orientations. On U write their signs h and j, respectively. The two
four-site sign shores induce two matching edges each and a root has two
opposite-shore neighbors, so A_U h=−h, A_U j=−j.

Write M for the 20-by-8 matrix of the exterior two-touch marks into U.
For two different roots i,l in U their shared double marks number
2−A_U[i,l]−(A_U²)[i,l]: no one-touch mark or root outside U pays any
part of this remainder. For fixed i its sum over l≠i is
(3+2·4)−(3²−3)=5. Each such mark hits a pair of roots, so every column
has five ones. Thus MᵀM=6I+2J−A_U−A_U², and MᵀM j=6j.

For the f split on U,V choose A=U positive, B=V negative, so 2f=D(1_A−1_B).
If an external vertex sees one root in each component, they must lie in
the same octad by even contact, so its f value is zero. At double marks,
both octads receive two incidences. Writing underlying positive root counts
a,b in U,V gives a+(2−b)=2 and f=(2−b−a)/2=1−a. Thus on the 20 marks
f=−Mh/2. The parallel result gives g=−Mj/2. Neither field is supported
on the unused third component; both vanish on the seven blind points.
Multiplying literally gives f·g=h·j+(Mh)·(Mj)/4=(5/2)h·j.
But Dg=7g, g(B)=0 and g|U is balanced, so
2f·g=7 g(A)=(7/2)h·j. It follows that h·j=f·g=0.

## Rebuilding the local charts

Use bits 0…3 and 4…7 for the two shores of each cubic component; each has
the matching i↔(i xor 1) within its shore. A cross matrix has row and
column sum two. Remove violations of the common-neighbor bound, and
normalize by the two independent matching-preserving permutations, **not**
by swapping signs. The Python checker generates all four types. In three
types the 4+4 signing with one positive-neighbor on its own positive side
and two positive-neighbors on its negative side is unique up to reversal;
in the fourth type (the cube) there are three, mutually orthogonal. Thus
the common component U must be the cube. The remaining V,W can have any
of the four colored types. In each component we put its positive roots
first; this is only a relabeling. The common cube's canonical signing can
be fixed in each chart before the two copies of U are identified.

Independently rebuild all necessary charts for **one** marked pair U,V,
with U distinguished. The 20 two-touch labels in each component form the
multiset of root pairs with multiplicities 2−A[i,l]−(A²)[i,l]. Exactly
6,8,6 have respectively zero, one, two first-shore contacts. The same
numbers of positive-root contacts must agree in U and V at each mark, so
within each of these three classes try all bijections of multisets. For
any u in U and v in V there are exactly two common neighbors, all outside
these components. Two-touch contributions cannot exceed two. Where u,v
have the **same** sign, one-touch contributions are impossible, so
two-touch contributions must equal two. This last equality means the
middle class specifies the exact multiplicity table required from each
of the two remaining classes in its own four-by-four block. This dictionary
join is exhaustive. Lastly, no two exterior marks may have more than two
common roots in U∪V. Quotient only by actual sign-preserving automorphisms
within U and within V. There is no exchange of components.

Choose two remaining charts allowing equality. Glue their distinguished
cubes by each of its 48 automorphisms; 32 send the second signing to a
signing orthogonal to the first. The physical two-touch marks are precisely
the 20 positives of H in both charts. By their U-root pair label, twelve
are singletons and four are doubletons, so there are exactly 16 possible
identifications per glued chart pair. For any two different marks x,y,
the intersections of their two-root sets in U,V,W are disjoint parts of
their common-neighbor set. They must sum to at most two. The checker
tries **every** identification and finds none satisfying this necessary
condition. No adjacency assumptions on the 48 singles, external marks
or seven blind roots are used. A relaxed chart that survives an intermediate
filter is not an actual graph construction.

## Reproduction

Run `python3 -IB verify.py` in this directory. Standard library only:
all arithmetic, candidate generation, permutation quotients, and the
final common-neighbor test are exact. No tables from a previous run,
external LP solvers, floating-point tests, or search budgets are used.

The four ordered colored types yield 2,2,1,4 charts with distinguished
cube. The 45 chart pairs and 32 orthogonal identifications give 1,440
intermediate cases and 23,040 lifts; zero survive.
