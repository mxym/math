# Extreme values of the residual field in the one-edge case

Use the notation and the integer $d$ of the [rank-free residual norm-18 theorem](../progress/2026-12-20-fano-residual-norm18.md). Assume $e=1$. Let $H_0$ consist of the two isolated sites of the graph on $H$ and $H_1$ of the endpoints of its single edge. Each signed shore contains one member of each pair. In particular the only signed sites with $k_i=0$ are those in $H_0$.

**Theorem.** The following restrictions hold.

1. Each exceptional point $b\in B$ has $\ell_b\ge 1+a_b$. In particular it meets $Z_1$.
2. A value $-2$ can occur at most once. Its point lies in $O$, has both signed labels in $H$ and at least one in $H_0$, and has no contact in $Z_1$.
3. A value 3 can occur at most once. Its point lies in $O$, has both signed labels outside $H$ and its triple is $Z_1$. In that event the low counts on $B$ are 1 and 2.
4. If both extremes occur then the $-2$ point has both labels in $H_0$, and no member of $B$ has any neighbor in $H$. The two extreme points are adjacent and complete a triangle with a point of value zero.

The first conclusion uses the [one-edge high-label bound](one-edge-high.md). The deductions below need no additional search. In the two-edge case the interval $[-1,2]$ already implies the first conclusion and precludes either extreme.

## A fiber inequality

Put $X_x=N(x)\cap Y$. Every $x\in Y$ has nine neighbors in $Y$. For a signed site $h$, let $F_h=N(h)\cap Y$. The [degree and fiber identities](README.md), valid also for $e=1$, give

$$
\sum_{z\in X_x}d_z=4-3d_x+k_x-b_x,\qquad
\sum_{z\in F_h}d_z=2+3k_h-2[h\in H],
$$

where $b=1_T+2\cdot1_W-2\cdot1_B$. Write $c(j)=j(j-1)/2$ for integers $j$. The budget is $\sum_Y c(d_x)=8$, and all $d_x$ lie in $[-2,3]$.

Take $x$ with $d_x=-2$ and $h\in H_0$ not adjacent to $x$. Abbreviate $X=X_x$, $F=F_h$, $r=|X\cap F|$. Since $x\notin F$ and the fiber sum is zero,

$$\sum_X d=\sum_{X\setminus F}d-\sum_{F\setminus X}d\le 9-r+5.$$

Indeed $x$ has used three units, and $j\le1+c(j)$ and $-j\le c(j)$ for every integer $j$. More precisely the difference between the right side and left side is the sum over $z\in Y\setminus\{x\}$ of the following nonnegative terms.

| Position of $z$ | Term |
|---|---|
| $X\setminus F$ | $c(d_z-1)$ |
| $F\setminus X$ | $c(d_z+1)$ |
| All other positions | $c(d_z)$ |

The table follows by expansion, including at negative arguments.

## Exceptional points and the upper extreme

If $x\in B$ has $d_x=-2$ then $\sum_X d=12+k_x$. The [bound on edges to $H$](one-edge-high.md) gives $a_x\le1$. If $a_x=0$, both signed labels have $k_i\ge1$, so $k_x\ge2$. Either $h\in H_0$ gives $r\ge1$, because at most one common neighbor can be signed. This contradicts $12+k_x\le14-r$. If $a_x=1$, choose $h\in H_0$ on the shore opposite the high label of $x$. This high label misses $h$, so there are no common signed neighbors and $r=2$. Now $k_x\ge1$ again contradicts the inequality. Thus $d_x=\ell_x-a_x-2\ge-1$ on $B$.

On $W$, a value of 3 would give $w_x=1-d_x+v_x\ge0$, forcing both exceptional contacts. It would also give $\ell_x\ge1$. Each low site seeing a $W$ sees both members of $B$. The adjacent $W$ and low site would then have two common neighbors. Hence this value is impossible on $W$. The formulas for $T$ and $B$ exclude it there.

A value of 3 on $O$ forces $\ell_x=3$ and $a_x=0$. Only one vertex can carry the entire triple $Z_1$, by the bound on common neighbors. Moreover $w_x=2-d_x+v_x$ forces an exceptional neighbor. It shares at most one low contact with $x$, hence has exactly one. The other exceptional point covers the remaining two low sites and cannot have all three, proving part 3.

## A point with value $-2$

Such a point $x$ lies in $O$, since $d$ is nonnegative on $T,W$. Necessarily $a_x=2$ and $\ell_x=0$. Thus $\sum_X d=10+k_x$. For any missing label $h\in H_0$, both common neighbors of $x,h$ lie in $Y$, since $h$ misses the other high label of $x$. The difference in the table is $2-k_x$.

Suppose $k_x=2$, so $x$ carries both labels in $H_1$. Equality holds for both fibers $F,G$ of $H_0$. It follows that every other negative value lies in $(F\cap G)\setminus X$ and is $-1$. A value of 2 must lie in $X\setminus(F\cup G)$. All entries of $X\cap(F\cup G)$ are binary, and those of $X$ in precisely one of the two fibers are 1.

Put $q=|X\cap F\cap G|$. The fiber $F$ has $2-q$ entries in $X\setminus G$, all equal to 1. Balancing its sum needs at least $2-q$ negative entries outside $X$. But $|F\cap G|=2$, since the two isolated signed labels are nonadjacent. This uses all remaining positions in the intersection, forcing $d=0$ on $X\cap F\cap G$.

No exceptional point can be negative now, since both labels of every negative point are high and the high-label bound gives at most one such label on $B$. Hence each exceptional point has at least two low contacts. A shared low contact exists and sees a member $w\in W$. Since $\ell_w\ge1$, the formula $d_w=2+\ell_w-a_w\le2$ forces $d_w\ge1$ and at least one high label.

If $w\notin X$, it cannot carry a label in $H_0$, by equality in the table. It also cannot have $d_w=2$. Thus both labels are in $H_1$, impossible since the adjacent signed pair already has common neighbor $x$. If $w\in X$, it cannot carry either label in $H_1$, since the edge from $x$ to either such label is already in a triangle. Thus it carries at least one label in $H_0$, forcing $d_w=1$. Now $2+\ell_w-a_w\le1$ would put both labels in $H_0$, where the intersection inside $X$ has value zero. This contradiction proves $k_x\le1$.

## Two lower extremes cannot coexist

Suppose $d_x=d_{x'}=-2$. They cannot be adjacent. If they were, the neighbor sum at either one would be at most $-2+8+2=8$. Beyond these two points there are only two budget units, so the only possible positive excesses over 1 are entries equal to 2. Write $X'=X_{x'}$.

First let $k_x=1$. The sum on $X$ is 11. Hence both excesses are present there, and every entry on $X$ is positive. Take the missing label $h\in H_0$ of $x$. Its two neighbors in $X$ have positive values. Its fiber sum is zero, and the only possible negative entry there is $x'$. Thus $x'$ carries $h$, both those positive values are 1 and the fiber has no other positive entries.

The fiber of $h$ meets $X'$ once, because the other signed label of $x'$ misses $h$. If $k_{x'}=1$, the two entries equal to 2 lie in $X'$ as well, and every entry of $X'$ is positive. If $k_{x'}=0$, the pair $x,x'$ already shares a signed label. Thus at most one of the two entries equal to 2 can lie in $X'$. The required sum 10 forces exactly one and again every entry in $X'$ is positive. In either case $X\cap X'$ must also contain a point of value 1 in the fiber of $h$. Counting the shared labels and shared points of value 2 already gave two common neighbors. This is impossible.

Finally suppose $k_x=k_{x'}=0$. The two sites share both signed labels, so $X$ and $X'$ are disjoint. Each needs one of the two excesses, forcing positive values on both sets. A label in $H_1$ has two common neighbors in $Y$ with each of $x,x'$, because it misses the opposite isolated label. Its fiber would have at least four positive entries and no negative ones. Its prescribed sum is three. This proves uniqueness.

## If both extremes occur

Let $d_x=-2$ and $d_y=3$. Let $u,v$ have low counts 1 and 2 respectively. Then $a_u=0$ and $d_u=-1$. If $k_x=1$, choose the missing isolated label as above. The difference in the table is one. Neither $y$ nor $u$ lies in its fiber. Each contributes at least one to the difference, a contradiction. Therefore $k_x=0$.

Suppose $a_v=1$. Then $d_v=-1$ and the four sites $x,y,u,v$ use all eight budget units. Since $v$ shares two low contacts with $y$, they are not adjacent. Every neighbor of $v$ in $Y$ has value at most 1. Its required sum $9+k_v$ is at least 10 since $v$ has a low signed label. Thus $a_v=0$ as well.

There is a further restriction in this case. The two exceptional values must occur on adjacent sites $x,y$, and the unique third vertex of their triangle has value zero.

To see this, $x$ and $y$ share no signed label and no contact with $Z$. Outside $x,y,u$ there is only one unit of budget left. If $x,y$ were nonadjacent, the required sum 10 on $X$ would force one value 2 and eight values 1. There would be no other negative point beyond $x,u$. The neighbor sum on $X_y$ is $k_y-5\le-1$. Its only negative contribution would be $d_u=-1$, so all its other entries would vanish. Thus $x,y$ could have no common neighbor, a contradiction.

For adjacent $x,y$ let $z$ be their common neighbor, necessarily in $Y$. Since $y$ and $u$ already share a low point, $z\ne u$. The vertex $y$ has one exceptional neighbor and no $W$ neighbor, so $z\in T\cup O$. It has no low contact, since it already shares $x$ with $y$. Also $z$ meets neither exceptional point. A contact with $u$ would give $y,u$ an additional common neighbor, and $y,v$ already have two common low neighbors. Hence $d_z=0$ on $T$ and $d_z=-a_z\le0$ on $O$. A negative $d_z$ would consume the last budget unit, bounding the sum on $X$ by $3-1+7=9$. This proves the restriction.
