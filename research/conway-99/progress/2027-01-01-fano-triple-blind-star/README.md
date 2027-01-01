# Four axes through a triple of blind points: the star incidence

Zhang, Yongxian

Use the hypotheses of the companion triple-blind incidence bound: four
physical Fano axes with matching strong graph at rank 38, through three
common blind points X (indices denote blind, not support, incidence).
The three points **have no common physical neighbour**. Of the six
double-contact points in their open neighbourhood (two per pair in X),
the induced graph has no edges if the four Fanos have one strong pair,
and at most one if they have two. The zero-strong case is already
impossible by the companion incidence bound.

Put c=|intersection of the three open neighbourhoods|, so c=0 or 1.
Outside their closed union the size is 60-c. Write w(v) for the number
of the four selected blind sets containing an outside point v.
With h strong pairs, exactly 2h outside points have w=2, none have
w>=3, and exactly e=12+2h-c have w=0, as in the companion count.

Let P be the points seeing exactly two vertices of X, so there are
(2-c) for each pair and |P|=6-3c. Let d be the number of physical edges
within P. Each p in P sees its two associated roots. Its 14 neighbours
also include the two edge mates at those roots (different points), and
two neighbours of the third root (by nonadjacency). These last four
count a neighbour twice precisely when that neighbour belongs to P.
Indeed the two mates cannot coincide with one another (a common
neighbour of the two roots cannot be adjacent to p), and if a mate is
also a neighbour of the third root it sees exactly those two roots.
When c=1, the all-three neighbour is not adjacent to p since they share
two roots. It follows that p has outside degree 8+deg_P(p).

For outside points put q(v)=|N(v) intersect P|. Directly,
sum q=8|P|+2d. Each p is bright to each axis, and sees exactly one
more blind point after its two roots; this point must be outside.
Thus sum qw=4|P|, forcing sum(q on w=0)>=4|P|+2d. In addition
sum C(q,2) is at most 12-d if c=0, or 3-d if c=1. To see this,
same-root-pair vertices of P already share two roots. Each pair of
points in two different P-classes shares a root and has at most one
further common neighbour, or none if adjacent. There are 12 or 3 such
cross-pairs; all d internal edges are cross-pairs.

When c=0, the zero-blind sites can supply at most e+12-d by q<=1+C(q,2).
Comparison with 24+2d gives 3d<=2h. When c=1, the unique triple neighbour
has three root neighbours and their three distinct edge mates, all
remaining eight neighbours outside. They are outside every blind set
(the triple neighbour already sees its prescribed three blind points).
Also none can see P: a vertex of P and the triple neighbour already
share two roots. Removing these eight zero-blind q=0 sites leaves at
most e-8<=7. Their supply is at most 7+3-d, less than the required
12+2d. This contradiction excludes c=1.

    python3 -IB verify.py
