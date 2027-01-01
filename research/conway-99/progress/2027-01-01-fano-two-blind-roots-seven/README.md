# Two blind roots and the 11-of-51 incidence bound

Zhang, Yongxian

Let a family of distinct physical Fano axes be blind at two different
vertices x,y of SRG(99,14,1,2). For a subfamily of m axes write b,h for
its numbers of blue and heavy four-contacts, respectively; all remaining
pairs have absolute product one. At station rank 38 this covers every
palette by [the heavy-contact theorem](../2026-12-31-fano-four-no-cheap-edge/).
The basic inequality is

    beta(11m,51) + 2 beta(m,10) <= C(m,2) - b + 2h,

where beta(n,q) is the minimum of sum C(n_i,2) for q nonnegative integer
loads summing to n. It uses no global number of axes; the 26-axis
consequences below use the matching condition.

The fifteen blind points of each Fano form an independent set, with no
neighbour in its support, and every bright point has exactly three blind
neighbours (see the individual-axis profiles and
[the pair intersection table](../2026-12-31-fano-venn-cubic-native/)).
In particular x,y are not adjacent; their two common neighbours p,q are
not adjacent either, since an edge cannot have two common neighbours.
Each selected axis is bright on the 26 distinct neighbours of x or y.
The union of the two closed neighbourhoods has 28 vertices. Among the
other 71, exactly ten are adjacent to p: of its fourteen neighbours,
x and y account for two and their edge mates on xp and yp account for
two other, different points. These mates cannot be common to x and y
(their only common neighbours are p and q). The same holds for q. These
two ten-sets are disjoint since p,q have just the two common neighbours
x,y. Thus the three remote regions have sizes 10,10,51.

For each axis the first two regions receive exactly one blind point
each: p and q are bright and have x,y as two of their three blind
neighbours. The remaining eleven lie in the 51-region. Counting
blind-blind coincidences at remote points now proves the inequality.
Indeed red, blue and heavy pairs have 3,2,5 common blind points in
total, and x,y already use two. Their remaining allowances are 1,0,3.

In particular, for the full F=26 layer, whose heavy graph is a matching
([source](../2027-01-01-fano-four-contact-independent-26/)), **any two
different points are simultaneously blind to at most seven axes**.
A common family of at least eight would give a selection of eight with
h<=4 but beta(88,51)=37>28+8. For seven, beta(77,51)=26 and h<=3,
so **h=3 and b<=1**. In that case the number of coincidences beyond the
three separate convex minima is exactly 1-b. In particular at b=1
all 51 sites have one or two of the seven blind flags and every site
in either ten-set has at most one. At b=0, at most one of the 51 sites
is unused (sum C(n,2)>=77-51+#unused). For six, the same bound also
gives b<=2h. These are necessary conditions, not exclusion of seven.

    python3 -IB verify.py
