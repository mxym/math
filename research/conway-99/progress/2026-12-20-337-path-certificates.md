# Five forbidden path lists for the disjoint 337 case

Zhang, Yongxian · 20 December 2026

Take a signed-unit 337 on an SRG$(99,14,1,2)$. Thus $Ab=-4b-6\mathbf1$ with two positives $p,q$ and 35 negatives. Suppose both common neighbors of $p,q$ are negative. This includes every 337 in the absence of unit 026 by the [two transfers](2026-12-20-unit-26-37-transport.md).

Let $F$ be the 17 negatives adjacent to neither positive. Write $K$ for the eight zeros adjacent to one positive together with the two common negatives. The [two forest bounds](2026-12-20-337-companion-forest.md) give path components of order at most four in both sets, with $g=e(K)\le6$ and $e(F)=g+1$.

**Theorem.** At most one component of $F$ has four vertices. The forest $F$ has at most three vertices of degree two. If it has seven edges it has at most **two** vertices of degree two. The only remaining seven-edge lists, omitting isolated sites and writing $P_j$ for a path on $j$ vertices, are
$$
7P_2,\qquad P_3+5P_2,\qquad 2P_3+3P_2,\qquad P_4+4P_2.
$$
No choice of the edges between the two forests enters the certificates.

## Integer certificates

For any real vector $v$, put $s=\sum_i v_i$, $a=\sum_i v_i^2$ and $b'=\sum_{\{i,j\}\in E}v_iv_j$, counting each edge once. We must have
$$
 27a-18b'+s^2\ge0.
$$
Indeed $G=3I-A+J/9$ satisfies $G^2=7G$ by $A^2=12I-A+2J$, so the left side is $9\|Gv\|^2/7$.

A certificate has value $p_0$ on the two positives and $k$ on all of $K$. On each nontrivial path of $F$ it takes the indicated consecutive values, with zero on every omitted site. There are twelve edges from the positives to $K$, none from the positives to $F$, and each $i\in F$ sees $2+d_F(i)$ members of $K$. Therefore
$$
 b'=12p_0k+gk^2+k\sum_{i\in F}(2+d_F(i))v_i
       +\sum_{\{i,j\}\in E(F)}v_iv_j .
$$

| $g$ | Orders in $F$ | $p_0$ | $k$ | $P_4$ | $P_3$ | $P_2$ | $s$ | $a$ | $b'$ | $27a-18b'+s^2$ |
|---:|---|---:|---:|---|---|---|---:|---:|---:|---:|
| 5 | 4,4 | 4 | 3 | 2,4,4,2 | — | — | 62 | 202 | 517 | −8 |
| 6 | 3,3,3,2 | 6 | 5 | — | 3,5,3 | 2,2 | 99 | 459 | 1234 | −18 |
| 6 | 4,3,2,2 | 3 | 2 | 1,2,2,1 | 1,2,1 | 1,1 | 40 | 78 | 206 | −2 |
| 6 | 4,3,3 | 3 | 2 | 1,2,2,1 | 1,2,1 | — | 40 | 80 | 212 | −56 |
| 6 | 4,4,2 | 3 | 2 | 1,2,2,1 | — | 1,1 | 40 | 80 | 213 | −74 |

Two four-vertex paths would use six or seven edges including any other components. These are exactly the first and last rows. With at most one such path and at most six edges, at most three vertices can have degree two. With seven edges, every list having at least three vertices of degree two occurs in the final four rows. The inequalities therefore prove the theorem.

The case of a common zero remains subject to the [separate bounds](2026-12-20-337-short-paths.md). These certificates do not exclude every 337.
