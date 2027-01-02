# A (5,23) coherent seventeen covers at least 98 sites

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) take seventeen actual ordinary 016 fields oriented to mutual products +2, with completed coherent cut (L,K)=(5,23). **At most one of the 99 vertices is missed.** If a vertex z is missed, the four marked roots must have exactly a four-cycle as their shared-label graph H, with no diagonal. The empty vertex has six negative neighbors and misses all four roots. For each of the two diagonals of H there is a unique common neighbor of its ends which is also a neighbor of z.

In particular if this family is perpendicular to another coherent seventeen with completed cut (1,27), the latter [forces a common missed vertex](../2027-01-02-ordinary-seventeen-peak-perpendicular/). Thus that pairing requires this exact bare-square case, with z the center of the (1,27) family. We do not eliminate the pairing itself. In both statements the four-cycle is a label graph: the four roots are independent as vertices of the physical graph. There is no rank or Fano assumption.

## Marking a missed vertex

Use the notation and necessary flags of [the repeated-label square](../2027-01-02-ordinary-seventeen-marked-label-square/) and [the four marked five-sites](../2027-01-02-ordinary-seventeen-four-marked-fives/). Write m for the site load, e for its completed sign, d for its opposite degree, q=9−d, and C for the marked set with indicator δ=e(m+6−d). The four roots are the positive five-sites in C. A vertex y has h_i=1 if adjacent to root i, zero otherwise.

At an empty site z the sign must be positive, since flipping a negative empty sign gives L=7, impossible with any empty site by the [cut ledger](../2027-01-02-ordinary-seventeen-triply-covered/). The possible opposite degrees r at z are 5,6. For r=5 we have z in C, so it misses all roots. For r=6 its root neighbor set a is independent in H: two roots sharing a label have both common neighbors on its negative shore. Now flip just z to negative. The resulting cut is
~~~
(L',K') = (3,23+4r−28) = (3,4r−5).
~~~
For each y other than z, putting t=[y adjacent to z], the type (m,d+et,e) must be allowed by the flipped ledger. The verifier regenerates its one-site exclusions as well as the original ones using exact integer prices.

## Nine small tests

Starting with the four-root columns and totals of the repeated-label square, subtract the contribution of z, including its actual h=a. For any other unnamed site append its adjacency bit t as follows. Reject a·h>2−t (common neighbors among the four roots). Add the rows
~~~
t (1,e,em,eq, h_0,h_1,h_2,h_3, e t_0, ..., e t_last),
~~~
where t_j denotes label counts in class j as in the four-root calculation, not the bit t. With s=Σa_i their totals outside the five named sites are
~~~
14−s, 14−2r−s, −5s, 3(9−r)+5+s,
2−a_i for each i, and minus the number of class-j labels
on the s roots adjacent to z, counted with multiplicity.
~~~
Indeed A(em)=−4em, A(eq)=3eq+5, and the product of the adjacency matrix with the signed sum of a class of fields vanishes at z. The roots have e=1, m=5, q=−1 and no mutual adjacency.

For each possible H (4, 5 or 6 edges), up to its actual automorphisms test r=5 and also every nonempty a at r=6. These are nine tests. The separate integer functionals in prices.json give nonnegative cost for every remaining column and strictly negative cost for its target. The widths are 779, 780, 772; 1140, 1155, 1140, 1155; 1414, 1489. Hence r=6 and a=0.

## Why the label graph is exactly a square

All four roots are nonadjacent to z. Counting their common neighbors with z gives **eight** incidences of roots with vertices of N(z). Since Aδ=5·1−3δ+(3−m)e, exactly eight of the fourteen neighbors of z belong to C and cannot meet any root. The eight incidences must be supplied by the other six neighbors.

A negative neighbor outside C has m≤2: its original type is (m,m+6,−1) and after the flip it must admit (m,m+5,−1) at (3,19). As a negative neighbor of a root it must carry two of that root's labels. It cannot be adjacent to two roots: their sets of five labels intersect in at most one. A positive neighbor can meet at most two roots, independent in H. A particular nonedge of H can be used by at most one such neighbor, since two witnesses would have both its endpoints and z as common neighbors. Hence
~~~
8 ≤ 6 + (6−|E(H)|).
~~~
The square theorem forces equality. All six neighbors outside C meet a root, and both missing diagonals are used, once each. These two special neighbors are positive and cannot carry any repeated label, since every edge of H meets either given diagonal.

## No second missed site

If a second site is missed, the result for arbitrary z shows it too has type (0,6,1), avoids all roots and lies outside C. It misses z by the preceding equality. Use the square case with r=6 and a=0. Remove all other empty-site possibilities and require every neighbor of z outside C to see a root. Append the two incidence columns t h_i h_j for the nonedges ij of H, each with total one, then the indicator m=0 with total at least one on the remaining 94 sites. The final row has a negative slack column. The integer price in second.json is nonnegative on the 683 distinct station columns and the slack, and equals −10590 on the demand. This contradiction proves the bound.

Run `python3 -IB verify.py` (standard library, Python 3.10+). The optional argument is the path of the sibling marked-site ledger. The checker reconstructs all seventeen-label subsets and all flip rows. No floating-point decision or assumed parity of the unmarked sites is used.
