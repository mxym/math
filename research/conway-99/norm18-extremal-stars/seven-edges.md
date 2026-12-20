# Seven zero-star edges without a branch force a signed-unit 123

Zhang, Yongxian · 20 December 2026

**Theorem.** Take an integral $(-4)$-eigenvector of squared norm 18 in a hypothetical SRG$(99,14,1,2)$. Suppose there is a height-three site and the eight zero-stars span seven edges, with maximum degree two. Then both leaves of this graph see the height-three site. The 15 height-two sites span a matching of size three. There is a canonical signed-unit vector $b$ with six positives and 17 negatives, satisfying $Ab=-4b-2\mathbf1$, zero on the original support. Its positive set spans at most one edge.

The [cycle bounds](../unpublished-neighbor-sieve/shared-norm-18/n18-zero-stars-switches.md) leave the path $P_8$ and the union $C_6+K_2$ in this case. This argument applies to both shapes and leaves their existence open. It uses no rank or symmetry assumption.

## Two counts at the height-three site

Use the [notation for the eight-edge problem](README.md). The support $T$ has two independent shores of nine. The height $h$ is zero on $T$ and otherwise counts neighbors in either shore. There are eight sites $Z$ at height zero outside $T$, 57 sites $Y$ at height one, 15 sites $H$ at height two, and one site $x$ at height three. The last site sees five members of $Z$, three of $Y$, and none of $H$.

Write $z_i=d_Z(i)$, $n_i=d_H(i)$ and $s_i=[i\sim x]$. We have
$$
 n_i=4+z_i-2s_i\quad(i\in Z),\qquad
 z_i=2+n_i\quad(i\in H),\qquad
 n_i=1+z_i-2s_i\quad(i\in Y).
$$
These follow by summing neighboring heights, using $Ah=18\mathbf1-4\cdot1_T-5h$. In particular, summing the first two formulas counts 36 edges between $Z$ and $H$, so $H$ spans three edges.

Put $D=A1_Z-h$. It is zero on $T$, equals $z$ on $Z$, $n$ on $H$, $w=z-1$ on $Y$, and 2 at $x$. The graph identity gives
$$
 (A+I)D=12\cdot1_Z-2\mathbf1+4\cdot1_T+4h.                    \tag{1}
$$
Each $i\in Y$ adjacent to $x$ has $w_i\ge0$ by $n_i\ge0$. At $x$, (1) now gives
$$
 \sum_{i\in Z,\,i\sim x}z_i+\sum_{i\in Y,\,i\sim x}w_i=8.
$$

Suppose every $z_i$ on $Z$ is at most two. The three sites of $Z$ missing $x$ must have total degree at least $14-8=6$. Hence they all have degree two, and all three neighbors of $x$ in $Y$ have $w=0$. The deficits $\delta_i=2-z_i$ on $Z$ total two and occur only among neighbors of $x$. Thus
$$
 \sum_{i\in Z}\delta_i n_i=\sum_{i\in Z}\delta_i(4-\delta_i)\le6,    \tag{2}
$$
with equality only for two distinct leaves.

## The height-two matching

Write $W_Z=\sum_{i\in Z}\binom{z_i}{2}\ge6$ and $W_H=\sum_{i\in H}\binom{n_i}{2}$. Counting all edges at $Z$ gives $\sum_{i\in Y} z_i=57$. Counting pair witnesses on $Z$ gives
$$
 \sum_{i\in Y}\binom{z_i}{2}
 =2\binom82-7-\binom52-W_Z-\sum_{i\in H}\binom{2+n_i}{2}
 =12-W_Z-W_H.
$$
Let $V$ be the sites in $Y$ with $w=-1$, and $U$ those with $w>0$. Consequently
$$
 |V|=\sum_{i\in U}w_i\le6-W_H.
$$
Each member of $V$ sees exactly one member of $H$.

Let $B$ consist of the nonisolated sites of $H$ and set $a=|B|\le6$. Write $E_i=\sum_{j\in Y,\,j\sim i}w_j$. On $H$, (1) reads
$$
 E_i=6-n_i-\sum_{j\in Z,\,j\sim i}z_j-\sum_{j\in H,\,j\sim i}n_j.
$$
Summing on $B$ gives, by (2),
$$
 6-W_H\ge |V|\ge-\sum_{i\in B}E_i
 =24+2W_H-2a-\sum_{j\in Z}\delta_j d_B(j)
 \ge 6+2W_H.
$$
Indeed $\sum_{i\in B} n_i=6$, $\sum_{i\in B} z_i=2a+6$, and the last double sum over neighbors in $H$ contributes $\sum_{i\in H} n_i^2=6+2W_H$.

Equality is forced. Thus $H$ is a matching of three edges and nine isolated sites. The two leaves in $Z$ have all their $H$ contacts in $B$. Every site of $V$ sees $B$, and no site of $U$ sees $B$. We have $|V|=6$ and equality in $w_i\le\binom{z_i}{2}$ on $U$, so $U$ consists of six sites of weight one. Each of the nine isolates in $H$ sees two degree-two sites in $Z$, and hence $E_i=2$. It sees exactly two sites of $U$.

## The second field and its edge counts

Let $L$ be the two leaves and $I_H=H\setminus B$ the nine isolates. Define
$$
 b=(3I-A)(1_T-1_Z)+\mathbf1.
$$
Since $|T|-|Z|=10$, the adjacency identity gives $(A+4I)b=-2\mathbf1$. Its value on $T$ is zero. At $x$ it is $-6+5+1=0$. On $Z,H,Y$ it is respectively $z-2,n-1,w$, so
$$
 b=1_U-1_N,\qquad N=L\cup I_H\cup V.
$$
In particular $\|b\|^2=23$. Also $b^\top f=7(1_T-1_Z)^\top f$ for every integral $(-4)$-eigenvector $f$.

Write $e=e(U)$, and let $\epsilon$ be 1 if the leaves are adjacent, 0 otherwise. Each positive has $6+d_U(i)$ neighbors in $N$, and each negative has $2+d_N(i)$ neighbors in $U$. Counting edges between the signs gives $e(N)=1+e$. The three parts of $N$ are pairwise anticomplete, so
$$
 e(V)=1+e-\epsilon,\qquad d_U(j)=2+\epsilon\quad(j\in L).
$$
In particular the leaves always account for some contacts of $U$ with $Z$. All six members of $U$ have two neighbors in $Z$. The number of contacts with $Z\setminus L$ is therefore $8-2\epsilon$.

For a zero of $b$ with $c$ positive neighbors, its $2+c$ negative neighbors already account for at least $2(2+c)$ of the $12-c$ two-step walks from that site to $U$. Hence $c\le2$. The six sites in $Z\setminus L$ include at least $2-2\epsilon$ zeros seeing two positives. If $W_N=\sum_{i\in N}\binom{d_N(i)}2$, the negatives contribute
$$
 \sum_{i\in N}\binom{2+d_N(i)}2=21+4e+W_N
$$
common neighbors to pairs in $U$, counted with multiplicity. The total available is $30-e$, proving $5e+W_N\le9$ and $e\le1$. The graph on $U$ thus contributes no pair witnesses itself. Exactly $9-5e-W_N$ zeros of $b$ see two positives.
