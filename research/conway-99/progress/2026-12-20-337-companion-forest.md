# A second path forest for every 337 field

Zhang, Yongxian · 20 December 2026

Let $A$ be the adjacency of an SRG$(99,14,1,2)$ and let $b$ be any field of [type 337](2026-12-20-three-family-cover/README.md). It has two positive sites $p,q$, 35 negative sites and otherwise zeros. Write $F$ for the negatives adjacent to neither positive. The [first forest theorem](2026-12-20-337-short-paths.md) bounds the component sizes of $F$. Here we bound its total edge count by studying a different induced subgraph.

Let $h$ count the common zeros of $p,q$. We know $p,q$ are nonadjacent and $h\le1$ by the [unit transfers](2026-12-20-unit-26-37-transport.md). Form the set $K$ of

* zeros adjacent to exactly one of $p,q$,
* negatives adjacent to both $p,q$.

**Theorem.** Both $K$ and $F$ induce path forests. Their edge counts satisfy
$$
 e(F)=e(K)+1+2h.
$$

| $h$ | Size of $K$ | Largest allowed component in $K$ | $e(K)$ | Size of $F$ | $e(F)$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 10 | 4 | $0$ through $6$ | 17 | $1$ through $7$ |
| 1 | 7 | 3 | $0$ through $3$ | 16 | $3$ through $6$ |

There is at most one four-vertex component in $K$. Such a component meets every site of $F$ by an edge, and its two ends are the positives of another 337 field. These statements hold without any rank, symmetry or other shell hypothesis. The intervals are necessary bounds only.

## A charge-one field

Write $D_S=(3I-A)1_S$ and $w=b-D_{\{p,q\}}$. Since each positive sees four zeros and ten negatives, $K$ contains $8-2h$ zeros and $2-h$ negatives. The entries of $w$ are
$$
 w=-2\cdot1_{\{p,q\}}+1_K-1_F+2\cdot1_Y,
$$
where $Y$ is the set of common zeros. We have $Aw=-4w-2\mathbf1$, $\|w\|^2=35$ and $\sum w=-11$. When $h=1$, write $Y=\{y\}$. Then $w-D_{\{y\}}$ is precisely the unit 026 produced by the marked path $p,y,q$. Consequently $y$ misses $K$, which is a subset of the 13 positives of this 026. The scalar equation at $y$ gives $d_F(y)=6$.

For $i\in K$ let $a_i$ count its neighbors in $\{p,q\}$. Reading the equations at $K$ and $F$ gives
$$
 d_F(i)=6+d_K(i)-2a_i,\qquad
 d_K(v)+2d_Y(v)=2+d_F(v)\quad(v\in F).
$$
The first formula sums to $36-10h+2e(K)$. The second gives the same incidence total as $2(17-h)+2e(F)-12h$. This proves the edge identity.

## The shape of K

For $S\subset K$ of size $r$, the charge of $D_S-w$ is $r-1$ and
$$
 \|D_S-w\|^2=35+3r+2r^2-14e(S).
$$
Indeed $\|D_S\|^2=21r+2r^2-14e(S)$ and $w^\top D_S=9r$. A triangle would give cost 20 at charge two, impossible since the entries sum to $-22$.

Any connected four-set has at least three edges. Four or more give cost at most 23 at charge three, below the signed-sum floor 33. With exactly three edges the cost is 37, so $D_S-w$ is [necessarily unit](../unpublished-neighbor-sieve/short-shell-moments.md). Its values at the leaves are $+1$. A claw would produce three positives instead of two, so the four-set is a path. It is a whole component, since any other point of $K$ adjacent to it would have value at most $-2$. Also $h=0$, since $y$ would give a value at most $-2$. This proves the component size bounds. When $h=1$, the 026 above already has a negative path. If there were four edges inside $K$, they could not be a matching on seven sites, so that 026 would also have a positive path at edge count four, contrary to the unit transfers. Thus $e(K)\le3$ for $h=1$.

If $S$ is a four-vertex component, the two positive entries of $D_S-w$ are already accounted for by the leaves. Every $v\in F$ has value $1-d_S(v)$ there, so it sees one or two of $S$. At either original positive $i$ the value is $2-d_S(i)$, so $d_S(i)$ is two or three.

To see uniqueness, let $c_S$ be the number in $S$ adjacent to both original positives. We have
$$
 \sum_{v\in F}d_S(v)=22-2c_S,\qquad
 d_S(p)+d_S(q)=4+c_S.
$$
For two such components $S,T$ the contribution of $F$ to common-neighbor counts between them is at least $27-2(c_S+c_T)$, by $ab\ge a+b-1$ for positive integers. The original positives contribute at least $8+2(c_S+c_T)$, by $(a-2)(b-2)\ge0$ at $a,b\ge2$. This totals at least 35, exceeding the 32 slots on the sixteen pairs.

## The edge bound for h = 0

Put $g=e(K)$ and let $s_K,s_F$ count degree-two vertices of the two forests. Over all unordered pairs in $K$, the graph permits $90-g$ common-neighbor incidences. The vertices of $K$ contribute $s_K$ and the original positives contribute $2\binom62=30$. The sites of $F$ contribute
$$
 \sum_{v\in F}\binom{2+d_F(v)}{2}
 =17+4(g+1)+s_F.
$$
Thus $5g+s_K+s_F\le39$. If $g\ge7$, the ten vertices of $K$ have at least $2g-10$ degree-two sites. Necessarily
$$
 g=7,\qquad s_K=4,\qquad s_F=0.
$$
All slots would be used by the three groups just counted. There are six leaves in $K$, so choose a leaf $i$ adjacent to only one original positive. It has five neighbors in $F$. Each sees at most three sites in $K$ because $s_F=0$. Thus on the nine pairs in $K$ through $i$, the $F$ sites can supply at most ten incidences. The original positive supplies five, and the single neighbor in $K$ supplies at most one. The total is at most 16, below the required $2\cdot9-1=17$. This proves $g\le6$.
