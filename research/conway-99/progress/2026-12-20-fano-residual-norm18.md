# A two-edge bound and a three-site restriction at residual norm 18

Research progress, 2026-12-20. Zhang, Yongxian.

**Theorem.** In a hypothetical SRG$(99,14,1,2)$, suppose a norm-14 Fano field has a norm-18 field in its [16-dimensional residual lattice](2026-12-20-fano-rank16-residual-lattice.md). Among the seven sites of each Fano sign exactly two see two positives of the second field. The other five see one each. The two distinguished pairs have **one or two edges** between them. If there are two edges, an explicit integer vector on the 70 contact sites differs from a zero-one vector at exactly three sites.

The following argument uses no finite-field rank, graph symmetry or computer search. It restricts equality at the residual minimum bound 18. Neither the existence of a residual vector at that norm nor its impossibility is asserted.

## The exterior heights are forced

Use $P,N$ for the seven positive and seven negative sites of the Fano field, $Z$ for its 15 exterior sites seeing neither sign, and $Y$ for the other 70. Each $y\in Y$ sees one site in each signed shore, three sites in $Z$, and nine in $Y$. The set $Z$ sees only $Y$. See the [Fano setup](2026-12-20-rank-free-m9.md). Write $A$ for the adjacency matrix.

Let $g$ be an integral $(-4)$-eigenfield of squared norm 18 supported within $Y$. Here is a direct check of its [short-support shape](../short-support-packing/README.md) in this setting. The positive and negative masses agree and are at most nine. An absolute entry $j$ requires opposite mass at least $4j$. A double entry would force mass eight and exactly one double, since each double contributes two to the excess of squared over absolute mass. The double sees all eight opposite sites. Any unit of its own sign needs at least four of these neighbors, violating the common-neighbor bound. Therefore $g$ has two nine-site shores $S,R$ with unit entries. Put $T=S\cup R$.

Every site $x$ outside $T$ sees the same number $h_x$ of sites of $S$ and $R$. The sums of $h$ on $P,N,Z$ are $9,9,27$. These sets therefore account for at least $2+2+12=16$ common neighbors of pairs in $S$, counted with multiplicity, by $\binom h2\ge h-1$. Sites in $R$ account for at least $9\binom42=54$ more. An internal edge of $R$ would raise the two endpoint contributions by at least four each, exceeding the total bound $2\binom92=72$. Interchanging signs shows that $S,R$ are independent and induce a 4-regular bipartite graph. Thus

$$
\sum_{x\notin T}\binom{h_x}{2}=18,\qquad
\sum_{x\in N(v)\setminus T} h_x=18-5h_v\quad(v\notin T).
$$

The latter follows from $A^2\mathbf1_S$ at $v$ after subtracting the $4h_v$ paths through $R$. In particular $h\le3$. Let $B$ consist of height-two sites in $Y\setminus T$. Subtracting the lower bound 16 leaves just two units. On $P\cup N\cup Z$ each height zero or three costs one. On $Y\setminus T$ a height three is impossible and each member of $B$ costs one.

A zero in $Z$ would need height sum 18 on 14 neighbors, at most $14+|B|\le16$. Hence at least three sites of $Z$ have height one, and each needs a neighbor in $B$ to reach height sum 13 on its twelve exterior neighbors. If $|B|=1$, its three $Z$ contacts cover exactly three height-one sites, leaving no height three in $Z$. There would be one exceptional signed site. A signed height three needs sum three, yet its four opposite signed neighbors contribute at least four. A signed height zero needs sum 18, yet the four opposite signed neighbors contribute at most six and the ten $Y$ neighbors at most eleven. Both are impossible. Consequently $|B|=2$.

Write $P_2,N_2$ for the two height-two sites on each signed shore and $Z_1$ for the three height-one sites of $Z$. The other twelve in $Z$ have height two. Each site of $S$ has ten neighbors outside $T$, so $\sum_{x\notin T}h_x=90$. The 52 remaining $Y$ sites thus have total height 45. There are 41 of height one and nine of height zero, the latter denoted by $W$.

## A short integer calculation

Set $H=P_2\cup N_2$, let $e$ count edges between $P_2,N_2$, and define

$$
v=\mathbf1_T+\mathbf1_H-\mathbf1_{Z_1},\qquad
d=(3I-A)v+2\mathbf1.
$$

The sum of $v$ is 19 and its squared norm is 25. The graph on $T$ has 36 edges. The $H$ sites have 16 edges into $T$ and the $Z_1$ sites have six. Hence $v^TAv=92+2e$. Using $(3I-A)^2=7(3I-A)+2J$ and $(A+4I)(3I-A)=-2J$ gives

$$
\sum d=-11,\qquad \sum d^2=163-14e,\qquad (A+4I)d=-2\mathbf1.
$$

For $x\in P\cup N$ let $k_x$ count neighbors on the opposite distinguished pair. On each shore these seven counts are one zero, four ones and two twos, since the opposite pair has two common neighbors in the shore. Also $\sum_{x\in H} k_x=2e$. Direct evaluation gives

$$
d_x=\mathbf1_H(x)-k_x\quad(x\in P\cup N),\qquad
d_z=-2-\mathbf1_{Z_1}(z)\quad(z\in Z).
$$

Thus the signed sites contribute sum $-12$ and square sum $28-4e$. The $Z$ sites contribute $-33$ and 75. On the remaining sites we obtain the exact identity

$$
\sum_{Y} d_y=34,\qquad \sum_Y d_y^2=60-10e,\qquad
\boxed{\displaystyle\sum_{y\in Y}\frac{d_y(d_y-1)}2=13-5e}.
$$

Every summand is nonnegative by integrality, forcing $e\le2$. Each signed shore has only one site missing both opposite distinguished sites, so $e\ge1$.

## The small exceptional set

For $y\in Y$ let $a_y$ count its signed neighbors in $H$, let $\ell_y$ count its neighbors in $Z_1$ and let $k_y$ be the sum of the two signed neighbors' $k$ values. With $b_y=\mathbf1_T(y)+2\mathbf1_W(y)-2\mathbf1_B(y)$ we have

$$
d_y=\ell_y-a_y+b_y,\qquad
\sum_{u\in N(y)\cap Y} d_u=4-3d_y+k_y-b_y.
$$

These follow from the definitions and $(A+4I)d=-2\mathbf1$. On $T$ one also has $d_y=|N(y)\cap B|$. Indeed $A^2\mathbf1_S$ at a member of $S$ gives height sum 14 on its ten exterior neighbors after the four neighbors in $R$ contribute 16. Exactly four exterior neighbors have height two. They comprise the $a_y$ signed sites, $3-\ell_y$ sites of $Z$ and the neighbors in $B$. The computation on $R$ is identical.

When $e=2$ the budget is three. The only way a value outside $\{-1,0,1,2\}$ could occur would be a single $3$ or $-2$ with all other values zero or one. A $3$ cannot be in $B$, where $d_y\le1$, so $b_y\ge0$ and the neighbor sum is at most $4-9+4=-1$. A $-2$ cannot lie in $T$ or $W$, where $d_y\ge0$. It would have neighbor sum at least ten on just nine sites. Thus precisely three sites have value $-1$ or $2$ and all the rest are binary. If $j$ of the three have value $2$, there are $37-3j$ ones and $30+3j$ zeros.

When $e=1$ the budget is eight. A $4$ or $-3$ would consume six units, leaving at most two for its neighbors. Their sum is between $-2$ and 11, whereas the displayed identity would require at most $-4$ or at least 13 respectively. Larger deviations cost at least ten. Hence all values on $Y$ are in $[-2,3]$, with at most eight nonbinary sites.
