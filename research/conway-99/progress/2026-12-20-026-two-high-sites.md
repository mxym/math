# The two height-five sites of a signed-unit 026

Zhang, Yongxian · 20 December 2026

Suppose $A$ is the adjacency matrix of an SRG$(99,14,1,2)$ and
$u=1_P-1_N$, where $Au=-4u$, the sets $P,N$ are disjoint and each has
size 13. Write $T=P\cup N$. An exterior site is a vertex outside $T$.
Its height is the number of its neighbors in either sign, the two counts
being equal. The letter $H_i$ counts exterior sites of height $i$.

**Theorem.** Every exterior height is at most five. There are at most two
sites of height five. If there are two, say $x,y$, then the following hold.

* Both signs are independent. The ten signed neighbors $X$ of $x$ and the
  ten signed neighbors $Y$ of $y$ are disjoint. Each of $X,Y$ spans a
  matching of five edges.
* The two common neighbors of $x,y$ have height zero. Besides these, each
  of $x,y$ sees one more zero and one height-one site. Write $w,v$ for
  these last two sites of height one. Put $F=T\setminus(X\cup Y)$.
  Each of $w,v$ has one signed neighbor in $F$ and one in the other
  height-five site's signed neighborhood. The two neighbors in $F$ have
  opposite signs and form the only edge on $F$.
* The exterior distribution $(H_0,H_1,H_2,H_3,H_4,H_5)$ is either
  $(4,19,43,5,0,2)$ or $(4,18,46,2,1,2)$.

The proof uses no rank, symmetry, other shell absence or computer search.
It leaves both displayed distributions open.

## The height equation

Define $\eta=A1_P-4\,1_N=A1_N-4\,1_P$. On a sign this is the internal
degree and on the exterior it is the height. Since $A^2=12I-A+2J$,
$$
 A\eta=26\mathbf1-4\,1_T-5\eta.                                      \tag{1}
$$
Use the [026 sign and budget theorem](2026-12-20-unit-26-37-transport.md).
The signs span the same number $e$ of internal edges. With $s$ the total
number of three-vertex paths on the two signs, the exterior budget is
$$
 H_0+\sum_{j\ge3}\binom{j-1}{2}H_j=21-5e-s.                           \tag{2}
$$
Nonnegativity in (1) gives the height bound. For a site of height five
the neighbor sum is one, so it sees at least three exterior zeros. Three
such sites would have only three zeros available by (2), contradicting
the common-neighbor bound. Two sites $x,y$ of height five are nonadjacent
and require at least four exterior zeros. Hence $e\le1$.

If $e=1$, equality is forced. There are four zeros, all other exterior
heights besides $x,y$ are at most two, and each of $x,y$ sees exactly
three zeros. They share two zeros and no signed neighbor. The ten signed
neighbors of each have internal degree zero, as the fourth exterior
neighbor already contributes one in (1). Choose a positive isolated in
its sign and missed by $x,y$, possible since at least eleven positives
are isolated in their sign. Its four negative neighbors and ten exterior
neighbors must contribute 22 in (1), requiring both negative edge
endpoints and ten height-two sites. Yet its two common neighbors with
each of $x,y$ have to be signed. This uses four distinct negatives
isolated in their sign, a contradiction.

## Two stars on independent signs

Thus $e=0$. Each signed site has four signed neighbors and ten exterior
neighbors. For every signed $p$, (1) gives
$$
 \sum_{\substack{t\sim p\\ t\notin T}}(h_t-2)=2.                    \tag{3}
$$
The exterior neighbors $L_x$ of $x$ are three zeros and one height-one
site $w$. Define $L_y,v$ similarly. Every neighborhood induces a perfect
matching since adjacent vertices have one common neighbor. The three
zeros of $L_x$ cannot be matched to signed sites, so $w$ is matched to a
zero and $X$ is matched internally. In particular $w$ misses $X$. The
same holds at $y$.

Write $a,b$ for the positive and negative sizes of $X\cap Y$, ordered so
$a\ge b$ by negating $u$ if needed. Write $F_+=P\setminus(X\cup Y)$,
$F_-=N\setminus(X\cup Y)$, of sizes $3+a,3+b$. Put
$\ell_p=[p\sim w]+[p\sim v]$, with multiplicity if $w=v$. For $p\in F_+$
the two common neighbors with $x$ belong to $X$ or are $w$, and similarly
at $y$. Therefore
$$
 d_F(p)=\ell_p+d_{X\cap Y}(p) \qquad (p\in F).                       \tag{4}
$$
Each vertex of $X\cap Y$ has distinct mates in $X,Y$, as a signed edge
cannot have both $x,y$ as common neighbors. Its other two signed
neighbors lie in $F$. Counting edges of $F$ from the two sides now gives
$$
 e(F)=2b+\sum_{p\in F_+}\ell_p
     =2a+\sum_{p\in F_-}\ell_p.                                      \tag{5}
$$
The sums are at most two, so $a-b\le1$ and $a+b\le2$.

If $w=v$, both its signed neighbors are in $F$. Thus $a=b$ by (5) and
$a+b\le1$ since $w$ is shared. Then (4) gives internal degree two at
each of the two signed neighbors of $w$ and zero elsewhere in $F$,
impossible in a simple bipartite graph. Hence $w\ne v$.

Put $r=H_3$ and $k=H_4$. There are $2-a-b$ common zeros and $4+a+b$
zeros in $L_x\cup L_y$, whence
$$
 H_0=9-r-3k,\qquad r+3k\le5-a-b.                                    \tag{6}
$$
Every $p\in F$ needs at least $2+\ell_p$ incidences with the sites of
height three and four, counting each height-four incidence twice by (3).

## The signed neighborhoods are disjoint

If $a=b=1$ and $k=0$, each of eight sites in $F$ needs at least two
height-three neighbors, whereas the pairs of the at most three
height-three sites can have at most six common neighbors in total.
Thus $k=1,r=0$. Its height-four site $t$ sees all of $F$ and $\ell_p=0$
throughout $F$. By (5), $F$ spans two edges, so four of the eight signed
neighbors of $t$ require exterior mates in the matching on $N(t)$.
But $t$ is nonadjacent to $x,y$ and misses $X,Y$. It must see two sites
from each of $L_x,L_y$, which are disjoint and miss $F$. This leaves
only two of its six exterior neighbors available.

Suppose $a=1,b=0$. Now $|F_+|=4$, $|F_-|=3$, and $w,v$ each sees a
positive in $F$ and a negative outside $F$ by (5). We use two counts.

1. At most eight exterior witnesses, counted with multiplicity, are
   available to pairs of $F_+$. Indeed the six pairs have twelve
   common-neighbor slots. A negative $q\in X$ sees its mate in $X$
   and $2-[q\sim v]$ positives in $Y$. Its remaining count in $F_+$
   is $1+[q\sim v]+[q\sim i]$ with $i$ the common positive of $X,Y$.
   Summing the two indicators over the negatives of $X$ gives two,
   since the negative neighbor of $v$ is in $X$ and $i$ has a mate
   in $X$. These negatives account for at least two pair slots, and
   the disjoint negatives of $Y$ account for at least two more.
2. No exterior height-one site other than $w,v$ can see $F$. If $k=0$,
   the seven sites of $F$ require at least sixteen incidences with the
   at most four sites of height three. Seventeen incidences would use
   at least $4\binom22+3\binom32=13$ pair slots on those height-three
   sites, above $2\binom42=12$. Hence $r=4$ and (3) proves the claim.
   If $k=1$, then $r\le1$. The two extra incidences from $w,v$ require
   distinct positive neighbors in $F$, a height-three site meeting
   both, and a height-four site meeting all of $F$. These two high
   sites cannot share any further neighbor. Again (3) proves the claim.

In both cases the common zero $z$ of $x,y$ sees $x,y$ and two distinct
mates in $L_x,L_y$. Write $j$ for the number of these mates of height
one. There are no zeros outside $L_x\cup L_y$ by (6). The ten remaining
neighbors of $z$ have heights summing to $16-j$ and account for $8-j$
incidences with $F_+$ by common-neighbor counting. In particular their
total number of incidences with $F_+$ exceeds the sum of their heights
minus one per vertex by two.

When $k=0$, at least ten incidences with $F_+$ occur at the four
height-three sites. They use at least eight pair slots on $F_+$, by the
minimum at counts $2,2,3,3$. Thus every height-two site sees at most one
member of $F_+$. To supply the excess of two at $z$, two height-three
neighbors of $z$ must each see three members of $F_+$. They then share
$z$ and at least two positives, impossible.

When $k=1$, the two high sites use $6+1=7$ of the eight pair slots.
Thus at most one height-two site can see two members of $F_+$. The
height-three site sees just two. To supply the excess of two at $z$,
the height-four site and a height-two site seeing two members of $F_+$
must both see $z$. This again gives three common neighbors.

## An integer square on four far sites

It remains that $a=b=0$. The two common zeros $z,z'$ of $x,y$ are
nonadjacent since they already share $x,y$. Each member of $L_x\setminus
L_y$ is matched to one of them in $N(x)$ and likewise on the other
side. In particular $w$ shares at least one of these zeros with $y$.
Thus $w$ has at most one neighbor in $Y$, and similarly $v$ has at most
one in $X$. These two counts are equal. Indeed counting the edges between
$X$ and $Y$ from either side gives $20-d_Y(w)=20-d_X(v)$.

Let $R$ comprise the exterior sites other than $x,y$ and $L_x\cup L_y$.
For $t\in R$ let $c_t$ indicate adjacency to $z$ or $z'$, never both
since $x,y$ are already their common neighbors. Each common zero sees
$x,y$, its two mates, and ten members of $R$. The four mates between
the two common zeros include $w,v$ once each, so (1) gives
$$
 \sum_{t\in R} c_t(h_t-1)=10.
$$
For any four-element subset $D$ of $F$, write $d_t=|N(t)\cap D|$.
By (3) each $p\in D$ contributes $2+\ell_p$ to
$\sum_{t\in R}d_t(h_t-2)$. By counting common neighbors with $z,z'$
it contributes $4-\ell_p$ to $\sum_{t\in R}d_tc_t$. Finally (2)
gives $\sum_{t\in R}\binom{h_t-1}2=5$, with
$\binom{m}2=m(m-1)/2$ also for negative integers. Expanding yields
$$
 0\le\sum_{t\in R}\binom{d_t-h_t+2-c_t}2
     =\sum_{t\in R}\binom{d_t}2-9.                                 \tag{7}
$$

If $w$ misses $Y$ and $v$ misses $X$, choose $D$ containing all their
signed neighbors. They lie in $F$ and number at most four. By (4),(5)
both edges of $F$ have endpoints in $D$. The twelve pair slots on $D$
lose two to these edges and two to $w,v$, leaving at most eight for $R$.
This contradicts (7). Consequently $w,v$ each sees one member of $F$
and one signed neighbor from the other star. Equations (4),(5) give
the claimed single edge of $F$.

## No fifth exterior zero

Each private zero in $L_x\setminus L_y$ and $L_y\setminus L_x$ has one
neighbor among $z,z'$ and needs another private site across the two
stars to make its two common neighbors with the opposite height-five
site. Each of $w,v$ already supplies its two such witnesses by its
matched zero and its signed contact. Hence the two private zeros are
adjacent, matched to different members of $\{z,z'\}$ because two mates
of the same zero cannot be adjacent.

An exterior zero outside both stars must see two members of each
$L_x,L_y$. It cannot see a common zero. Indeed, if it sees $z$, it
misses its two mates since each such edge already has a triangle. It
misses $z'$ since $z,z'$ share $x,y$. It also misses the private zero
matched to $z'$ since that zero and $z$ already have two common neighbors,
the appropriate height-five site and the other private zero. This leaves
fewer than two possible contacts in one of the stars. Therefore the
exterior zero sees all four private sites.

These contribute only two to (1), so its other ten neighbors must supply
24. This needs $r+2k\ge4$. Together with (6) and the extra zero this
forces $k=0,r=4$, with all four height-three sites adjacent to that
zero. Yet the six sites of $F$ need at least fourteen incidences with
those four sites, hence at least $4\binom22+2\binom32=10$ pair slots.
Each of the six pairs already shares the extra zero, leaving only six.

Finally $H_0=4$ gives $r+3k=5$. The two distributions follow by counting
the 73 exterior sites and their 130 incidences with one sign.
