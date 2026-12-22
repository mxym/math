# An empty eight-Hoffman binary relation has exactly two common stations

Zhang, Yongxian

The hypothesis is an actual eight-coclique binary relation in one
maximal extension with no eligible Fano line, with each two of the
eight cocliques intersecting in eight. The term “empty” refers to
its overlap-one graph. This does not assume M52, nor prove that
an empty eight-label relation exists.

There are **exactly two physical stations common to all eight**,
and no physical station appears in exactly six. Among their 22
four-occupancy labels, at least nine complementary pairs occur.
This is a refinement of 5d49ed56, not an exclusion of M52 or of
the two-common-station configuration.

## The missing pairs when there are no common stations

Retain the notation and missing-pair inequality of 5d49ed56:
n_j is the number of stations of occupancy j, and
    3r+s+o ≤ 4−n_8
for an actual six-occupancy station, where r and s count identical
and singly intersecting missing pairs and o counts four-label
blocks missing that pair. When n_8=0, the missing-pair graph is
a simple graph with only single-edge and two-edge-path nontrivial
components. Suppose it contains the two edges ab,ac. Both have
o=0, so every four-label block omitting a contains b and c.
Recall
    n_4=34−3n_6−6n_8,
    v_i=17−3n_8−2n_6+2t_i,
where t_i counts missing pairs containing i and v_i counts
four-label blocks containing i. Now t_a=2. Thus the four-label
pair frequency lambda_bc is at least 13−n_6. All other n_6−2
missing pairs avoid both b,c, so their contribution gives
lambda_bc≤10−n_6. The missing pairs must therefore be a matching.

If there were four missing pairs, each would be missed by at most
one four-label block. Each nontransversal misses an axis; there
are at most four such blocks and at most sixteen transversals.
This is fewer than the required 22 four-label blocks.

If there were three missing pairs, there would be 25 four-label
blocks. Each axis is missed by at most one block and is wholly
present in at most two blocks, since lambda_P=1+o_P for each
missing pair P. There are at most sixteen ordinary blocks (one
from each axis and one of the two remaining labels), at most six
other blocks meeting every axis, and at most three blocks
missing an axis. Thus all the upper limits are attained. In
particular all sixteen ordinary blocks appear; each axis is
wholly present twice in meeting-all-axes blocks. The remaining
three blocks miss one axis each, take one sign from the other
two axes, and take both residual labels.

For an ordinary block station x its complementary block also
occurs. This pair is a physical edge. The four labels missing
at x must each see four neighbors from their own coclique. The
complementary station supplies one occurrence of each; only
two-occupancy stations can supply the twelve remaining occurrences.
Exactly six two-occupancy neighbors are therefore needed.
Take the four labels T complementary to x (three axial choices
and one residual). Of the six pairs in T, the three
axial–axial pairs have baseline multiplicity three and the three
axial–residual pairs have baseline multiplicity two in the
two-occupancy class, before subtracting the additional nine blocks.
Thus there are 15 minus the total of these nine blocks’ pair
contributions available, and that contribution must be ≤9.
Fixing the residual and averaging over all eight axial sign
choices, each of the nine blocks has one forced matching label
and two independent half-probability additional labels; its
mean pair contribution is 5/4. Their mean 45/4 exceeds 9,
a contradiction. Hence n_6≤2 if n_8=0, as also proved in
5d49ed56 for n_8=1.

## A uniform four-label second-moment bound

For a present four-label block S, set s_j(S) to its number of
other four-label blocks meeting it in j labels. In particular
s_0 is 0 or 1, since the labels are distinct. Set r(S) to its
total intersection size with the six-occupancy missing pairs
and u(S) to the number of such pairs wholly contained in S.
Let lambda_ab be the number of four-label blocks containing
both a and b.

The row totals v_i give
    s_1−s_3 = 2+2n_6−2r−2s_0,
    lambda(S) := sum_{ab⊂S} lambda_ab
               = n_4+3+s_0−2n_6+2r+s_3.
Also lambda(S^c)−lambda(S)=6n_6−6r. A six-occupancy station
with missing pair P contributes binom(2+|P∩S|,2) to the pair
frequency on S^c, so the six-occupancy contribution there is
n_6+2r+u. Subtracting these contributions and the n_8 terms
from the six pair intersections of size eight shows that the
number of eligible two-occupancy neighbors (label contained in
S^c) is
    11−2n_6+2r−u−s_0−s_3.
The only other nonzero-occupancy neighbor is the complementary
station if it exists. Thus the four missing coclique labels
demand exactly 8−2s_0 two-occupancy neighbors. We obtain
    s_3 ≤ 3+s_0−2n_6+2r−u,
    sum lambda_ab² ≤ n_4(n_4+6−4n_6)+2 sum s_0
                    +4 sum r−sum u.                (*)
These are necessary counts at actual stations.

### No common station

* n_6=0: n_4=34. The upper bound in (*) is 1428 while the
  minimum square sum on 28 integers totaling 204 is 1492.
* n_6=1: n_4=31, sum r=34 and sum u≥3. Since sum s_0 is
  even it is ≤30. Thus (*) is at most 1216, while 28 pair
  frequencies totaling 186 have square sum at least 1242.
* n_6=2: n_4=28, sum r=60 and sum u≥4. For either missing
  pair P its 2+o_P containing blocks have only o_P potential
  complements, so at least two blocks lack a complement.
  The upper bound in (*) is at most 1016. The 28 frequencies
  total 168. Relative to baseline 6 their row sums deviate
  by +3 on each of the four axial labels and by −3 on the
  four residual labels. Therefore sum (lambda−6)² is at
  least 12, since the sum of absolute row deviations is 24,
  counted at most twice in the entrywise absolute deviations,
  and integral squares dominate absolute values. The lower
  bound is 1020.

### Exactly one common station

* n_6=0: n_4=28. The upper bound in (*) is at most 1008,
  equal to the minimum for 28 frequencies totaling 168.
  Equality requires all frequencies 6, every block with a
  complement, and each s_3=4. Each pair label therefore has
  exactly one two-occupancy station, and a four-label station
  must take all six pair labels in its complement. Two
  blocks meeting in three labels would then share three
  distinct two-occupancy neighbors, impossible.
* n_6=1: n_4=25. The three blocks containing the missing
  pair have no complementary block, so sum s_0≤22.
  Sum r=28 and sum u=3; (*) is at most 828.
  The missing pair has frequency 3. The 12 axis–residual
  frequencies total 78, and the 15 residual–residual
  frequencies total 69. Balancing integers within these
  two categories gives square sum ≥9+510+321=840.
* n_6=2: n_4=22. Each missing pair has frequency 2; the
  blocks containing an entire axis have no complement,
  and at least three such blocks exist (only one can
  contain both axes). Thus the even sum s_0 is ≤18.
  Sum r=48 and sum u=4, so (*) is at most 664.
  Let K be the total frequency on the four cross-axis
  pairs. The 16 axis–residual pairs total 136−2K, and the
  six residual–residual pairs total K−8. By Cauchy the
  square sum is at least
      8+K²/4+(136−2K)²/16+(K−8)²/6
       = 1341/2+(2/3)(K−55/2)² > 664.

## At least nine paired four-label blocks

The previous paper excludes three common stations, so exactly two
remain, and n_6=0. Let T be the two common stations, B their two
common neighbors, A the 24 stations adjacent to exactly one
member of T, U the 22 four-occupancy stations, V the 36
two-occupancy stations, and R the 13 remaining zero-occupancy
stations. The two T-stations are nonadjacent. Their neighbors
all have zero occupancy, so the ordinary counts give this
partition.

Write p=e(U), q=e(B,U), and s=e(R). The genuine charge-one
norm-37 field h=D_T−g is negative on B∪U, positive on R, and
zero elsewhere, where g is the half-sum minus one used in the
previous paper. Each b in B has exactly one neighbor in each
of the two A arms: the adjacent pair b,t has its unique cap
there, since the two B-stations cannot be adjacent. At b,
the field equation gives d_R=d_U+2. Thus e(B,R)=4+q.
Each u in U has 2−d_B neighbors in each A arm, by codegree
two with each of the nonadjacent T-stations. This gives
e(U,A)=88−2q. Also e(U,R)=78+2s−(4+q) by applying the h-row
to R. Every U-station has 6+d_U zero-occupancy neighbors,
hence
    e(U,A)+e(U,B)+e(U,R)=132+2p,
    p+q−s=15.
The graph on U is a matching, so p≤11. At each B-station the
T-neighbors consume two of the four required neighbors in
every old coclique. If it has u neighbors in U, it therefore
has 8−2u in V; in particular u≤4 and q≤8.

At a B-station the two T-neighbors are matched to their unique
A caps in its seven-edge neighborhood link. The remaining ten
neighbors consist of u U-stations, 8−2u V-stations, and 2+u
R-stations. For u=4, at least one link edge is entirely in R.
The two B-stations have no common R-neighbor, so they pay
distinct R-edges. For p=7, the equation forces q=8,s=0.
For p=8 it forces q=7,s=0 or q=8,s=1. These all violate
s≥number of B-stations with u=4. Since p≥7 already follows
from q≤8, this proves p≥9.

In addition a B-station with u=4 cannot neighbor both ends
of a complementary U-pair. Those three stations form a
triangle and their R-neighbor sets are disjoint by the
adjacent codegree one. The sets have sizes 6,4,4, exceeding
the 13 available R-sites. For u=3 and such a pair, the
sizes are 5,4,4, so they partition R.
