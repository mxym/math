# Charging every triangular prism to an actual 339, with a unique grid exception

Zhang, Yongxian

Let A be the adjacency of an SRG(99,14,1,2), d_x=(3I−A)e_x, and D_C=∑_{x∈C}d_x. In the native charged notation, 339 means charge 3, cost 39. Let P and G be the **unoriented** numbers of induced triangular prisms and induced 3×3 rook grids in the graph. The prism-to-field construction and the geometric capacities below do not require a specific rank. Only the interpretation of I and J in the last formula uses the selected rank-42 face from the [339 census](https://github.com/mxym/math/commit/fc837b07ca5922ebd80070b1415256c9a86db73e).

* All grid prisms number exactly 6G.
* Every other prism is charged to a unit 339 with three positive tips K. A one-edge K field carries at most 2 prisms. An independent K field carries at most 3; if 3, K is an independent transversal of a genuine rook grid, and for each such transversal at most one field attains 3.
* In particular if I,J are the counts of all independent and one-edge three-positive 339s, then
  **P ≤ 6G+2(I+J)+min(I,6G).**
  No lower bound on P or G is asserted.

## Prism and inverse

Write a prism C as two triangles joined by a matching of three edges. Each matching edge has a unique external common neighbor, its tip. Each pair of nonmatching vertices on different triangles already has both common neighbors in the prism; matched vertices are adjacent. No exterior point can meet two vertices on one face. Thus the only exterior points with two neighbors on C are the three distinct tips, one per matching edge, and all other exterior points have at most one. Each vertex in C has internal degree three. Therefore the actual field g=−1−D_C is 1 at the three tips K, −1 at C and the other blind vertices W, and 0 at the remaining E. Here W denotes the **whole** negative set, including C. It has size 36 and E has size 60, as follows either from the edge count or ∑g=−33, cost 39. This is an actual charged field (sum of original stations followed by the constant fold). Every vertex x in E has precisely one neighbor on C, and none of W outside C has any.

Conversely the prisms charged to g are exactly the triangular-prism components in its negative set W. Indeed at w∈W, the number of W-neighbors is 2+deg_K(w), by Ag=−4g−6. In a cubic component C each vertex is adjacent to one K. For a component which is a triangular prism, at most two vertices can meet each tip, and the six such incidences use all three tips twice. Each of the 60 points of E meets C at most once (the only possible double neighbors are those three tips). The 6·14−2·9−6=60 remaining edges therefore give one each. This reconstructs g exactly. Any connected simple cubic graph on six vertices is either a prism or K3,3; the latter violates the two-common-neighbor bound. In particular distinct prisms with the same g are disjoint and mutually anticomplete.

Two edges on K are impossible: a nine-point grid with one edge missing cannot occur. Indeed for its indicator h, (3I−A+J/9)h has neutral cost 14, equals 1 at the endpoints and zero at a common neighbor, contradicting the standard Fano positive-pair property. See also the independent [Cinna Davis / Orda grid account](https://itsdavis.com/solved-conjectures/docs/conway-99-crossings/proof/). If all three tip edges occur, C∪K is a full grid, and it is uniquely determined by C. Conversely each grid has six such prisms (take two rows, or two columns). No prism is paid twice.

## Restrictions from all components in the same negative field

Suppose g carries m non-grid prisms C_i. Label the vertices of every C_i by their tip p∈K, twice per tip. For x∈E, its unique neighbor on each C_i has a tip p **nonadjacent** to x: the edge from p to this C_i vertex already has its unique common neighbor at its mate in C_i. Thus for each p∈K not adjacent to x at most two of the m indices can have this label, using the two-common-neighbor budget of p,x. In particular
```
m ≤ 2(3−deg_K(x)) for x∈E.
```
This inequality does not require the labels to be different.

If K has the one edge ab and isolated c, a has 11 negative neighbors and one positive neighbor, hence two E-neighbors. Fix one x among those two. A b-labelled vertex y in any C_i cannot be x's neighbor either: y and a are nonadjacent and already have two common neighbors, b and the a-labelled vertex in y's prism triangle. Therefore all m labels for x are c, so m≤2.

Suppose K is independent. If m≥4, take four prisms. No E point can be a common neighbor of two tips. All six pair/common-neighbor incidences of the three pairs of K must therefore use W outside the four prisms. Each tip has exactly 10 W-neighbors, of which eight are already in the prisms: there are exactly six remaining incidences with K. For d=0,1,2,3, binom(d,2)≤d, with equality only for 0 or 3. The six incidences and six pairs force two points touching all three K, impossible. Thus m≤3.

## Three prisms force a grid containing the independent tips

Let m=3 with K={a,b,c} independent. Write W₀=W outside the three prisms (18 points). Every E point sees zero or one tip. The twelve E-neighbors of K (four per tip) are distinct. Each tip has four W₀-neighbors. Each pair of tips has exactly two common W₀-neighbors. Let z be the number of W₀ points touching all three tips; z=0 or 1. For each pair there are exactly 2−z W₀ points touching that pair only; for each individual tip, exactly z touching only it.

Here is a useful exact local budget. For y outside K with d=deg_K(y),
```
sum_{u ~ y} deg_K(u) = 6−d
```
by A²=12I−A+2J. An E point already spends three units on the selected prisms, one each. If an E point touches a tip p and is adjacent to a W₀ double site (touches exactly two tips), that double must contain p: it exhausts the two remaining units, and p and the E point, being adjacent, must still have their unique common neighbor (none of the three prism labels is p). Such an E neighbor is therefore the mate at that tip. A triple W₀ site cannot touch any E point of positive tip-degree.

**z=0.** There are six double sites (two of each type), no singles and no triples. A double site with tips a,b has d=2. Two distinct doubles of the same type cannot be adjacent since they share two tips; every double neighbor of a different type consumes the mate slot at their common tip. If t is its number of double neighbors, its number of positive-tip-degree E-neighbors is exactly 2−t, by the unique common neighbor on the edges from this site to a,b. In the displayed budget no prism or K contributes for this site. Therefore 2t+(2−t)=4, giving t=2. The six doubles form a simple 2-regular graph, with one neighbor of each other type per vertex. There is no triangle since an edge between doubles already has its common tip. Hence it is a six-cycle. The three tips and six doubles induce a 4-regular graph on nine vertices. Their external contacts have sum 90 and square sum 90 by A², so each outside vertex has precisely one contact. Internally the nine vertices constitute an SRG(9,4,1,2), the 3×3 rook grid. One direct identification: the positives a,b,c are independent and the cycle of double sites is colored by its three pair-types in cyclic order; each two consecutive triples of types are identified with the six off-diagonal positions of a rook grid. Equivalently in an SRG(9,4,1,2) the neighborhood of any point consists of two edges; the remaining four vertices are uniquely specified by choosing one endpoint on each edge and so recover the four remaining grid positions.

**z=1 is impossible.** Let v be the triple site. There are three doubles d_ab,d_ac,d_bc and three singles s_a,s_b,s_c. The triple site is not adjacent to a double (two shared tips) or to a positive-tip-degree E point. The unique common neighbor on the edge from v to each tip must be the corresponding single, so v sees all three singles. A single can no longer be adjacent to a double containing its tip (the single's edge to this tip already has common v). For a double, let t be its number of double neighbors and u∈{0,1} indicate adjacency to the complementary single. It has 2−t positive-tip-degree E-neighbors, by the same mate accounting. Thus 2t+u+(2−t)=4, or t+u=2. The three doubles all have degree ≥1 among themselves and cannot form a triangle. They form a path, say d_ab is central. Its ends d_ac,d_bc are adjacent to s_b,s_a, respectively.

Take X=K∪{v,d_ab,d_ac,d_bc,s_a,s_b}. On these nine points there are 17 known edges; the only unresolved one is s_as_b. If there are 18, the projector field (3I−A+J/9)1_X has norm zero (the formula is 7(27−2e+9)); all nine degrees would be four, whereas v has five. If there are 17, the field has norm 14 and hence is Fano. At the points of X it equals 4−deg_X. The two points c,s_a are positive and have the common zero neighbor d_bc (as well as the common negative neighbor v), again impossible because any two positive Fano points have their entire common-neighbor quota on the negative side. This closes z=1 without assuming Fano absence.

## Uniqueness of the three-prism charge for a grid transversal

A positive independent triple K in the forced grid is a transversal, one point per row and column. Each grid has six such triples. If a field as above is charged three times, its grid is actually unique given K: the other six points are the two common neighbors of each of its three pairs. Every true prism with tips K lies outside the grid. Indeed every grid point outside K sees two tips, whereas each prism point sees precisely one. Each tip has five mate pairs outside the grid: its other two mate pairs form its grid row and column. All six grid points outside K belong to the negative set of **every** 339 charged by a prism with these tips: every exterior grid point sees just one grid vertex, and each prism point sees its own tip.

Suppose g,g' were two different charges for K, each with three prisms. At each tip they use three of the five private mate pairs and so share at least one pair. Together with the six other grid vertices this gives |W∩W'|≥12. On the other hand choose a prism C for g and C' for g' sharing a mate pair. They cannot share a second pair: the edge matching the two pairs has unique third vertex and determines the last pair. The two shared points each have three neighbors on C', and each other point of C has one (its prism-row neighbor in the shared pair). It cannot have more since the only external double neighbors of C' are the tips. Hence |C∩C'|=2 and 1_C^t A 1_C'=10. The original field Gram gives
```
g·g' = 39 + 7(3 |C∩C'| − 1_C^t A 1_C') = 11.
```
Both fields have positives exactly K and their negatives avoid K, so this would give |W∩W'|=8, a contradiction. This proves the 6G exception bound.

On the selected face the [literal physical census](https://github.com/mxym/math/commit/fc837b07ca5922ebd80070b1415256c9a86db73e) gives J=21B+E₁ and I=N−450−23B+S−14M−D+A₋−E₁, 0≤E₁≤2S. Thus the two ordinary terms combine without charging E₁ twice:
```
P ≤ 6G + 2(N−450−2B+S−14M−D+A₋) + min(I,6G).
```
Cinna Davis and Orda's [crossing bound](https://itsdavis.com/solved-conjectures/docs/conway-99-crossings/crossings/) independently gives P≤978, not a positive lower bound on P; the new incidence inequality is not by itself an exclusion.

Run `python3 -I verify.py` to reproduce the finite local counts.
