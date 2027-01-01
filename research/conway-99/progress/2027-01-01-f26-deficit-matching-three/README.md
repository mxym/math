# Defect pockets and the third strong pair at 26 Fano axes

Zhang, Yongxian

Here the station rank is 38; no other palette restriction is used.
For a family of 26 genuine Fano axes, let $h$ count its unordered strong pairs
(absolute product four). **The layer $h=2$ is impossible.** Combined with the
previous exclusion of zero and one strong pair, this leaves $3,\ldots,9$ or
$13$, not an exclusion of the whole layer.

There is a second conclusion independent of the finite search. If $h\ge2$
and there is a point covered by precisely three supports, then $h=5$,
there are exactly eight such points, and they are independent. Their
indicator is in the binary kernel of adjacency; every outside point sees
zero or two. The six points in no support induce three independent edges,
have no neighbours among these eight points, and all remaining points
have occupancy four.

**Exact population.** The [four-at-a-point theorem](../2027-01-01-fano-four-at-a-point-26-total/)
gives $k\le4$ and $\delta(S_i\cup W_i)=2-2d_i$, where $\delta=4-k$,
$S_i,W_i$ are the 14 support and 15 blind points of axis $i$, and $d_i$
is its strong degree. Thus the strong edges form a matching. No point
can have occupancy one, because that would put deficit three on a support.
Let $X,B,Z$ have deficits 1,2,4 respectively, with sizes $a,b,z$. Then
$a+2b+4z=32$. Write $w$ for the number of blind sets through a point.
The neighbour count $A\delta=2(\delta+w-2)$ follows by summing
$A1_{S_i}=2+2\,1_{S_i}-2\,1_{W_i}$.
Every point of $Z$ has $w=0$, so $A\delta=4$ there. Thus $Z$ induces
a matching plus $t$ isolated points, and a paired zero has no
positive-deficit neighbour outside $Z$. Since
$\sum_x\delta(x)(k(x)+w(x))=52-4h$, the edge counts satisfy
$$52-4h=4(a+b)+e(X)+2e(X,B)+4e(B)+8t.$$
Indeed $w=1+d_X/2+d_B+2d_Z$ on $X$ and $w=d_X/2+d_B+2d_Z$ on
$B$; the cross term $e(X,Z)+2e(B,Z)=4t$. Internal edges are counted once.

Every point has even $d_X$. For $a>0$ we have
$7a\le\sum_x\binom{d_X(x)}2=2\binom a2-e(X)$, by the common-neighbour
parameters and $\sum d_X=14a$. Hence $a\ge8$; equality forces $X$
independent and every vertex to have zero or two neighbours in $X$.
For $h\ge2$, $a+b\le11$. The even $a\ge8$ and population equation
leave only $(a,b,z)=(8,0,6),(8,2,5),(10,1,5)$.
The last two require $t\ge1$ and exceed 44 on the right. In the first
case an isolated zero would need four $X$ neighbours, impossible.
The identity now gives $h=5$. This proves the extra conclusion.

**The two-edge layer.** If $h=2$, then $a=0$, $b+2z=16$, and
$11=b+e(B)+2t$. In particular $b\le8$: at $b=10$ the odd $z=3$
forces $t\ge1$; larger even values already exceed 11.
Write $b_i$ for the blue degree of vertex $i$ in the contact graph
(absolute product two). Support incidence gives
$b_i=17-3d_i-\delta(S_i)$. Summing yields
$\sum b_i=314-6h+\sum_x\delta(x)^2=346-6h+2b+12z$.
At $h=2$ this is at least 398 (minimum at $b=8,z=4$).
Every matched vertex has $b_i=14$, and each unmatched vertex has
$b_i\ge15$. Delete one endpoint of each strong edge. Each of the two
remaining matched vertices can lose at most one blue neighbour, because
its own partner is not blue. The remaining graph therefore has minimum
blue degree at least 13, and degree sum at least $398-2(14+14)=342$.
These 24 vertices have no strong pair. Convexity gives at least
$18\binom{14}2+6\binom{15}2=2268>8\binom{24}2$ unordered blue paths
of length two; some pair, red or blue, has nine common blue neighbours.

The original [two-root finite enumeration](../2027-01-01-fano-four-contact-independent-26/)
is run unchanged with the new necessary parameters: red or blue anchors,
nine common blue vertices, total size 24, minimum blue degree 13, and
sum at least 342. It exhausts the normalized anchor cases and every
compatible extension; neither has a surviving family. We do not assert
this test for a smaller minimum degree or when there is a strong edge.

    python3 -IBu verify.py ../2027-01-01-fano-four-contact-independent-26

Only the Python standard library and a C++17 compiler are required.
