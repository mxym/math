# Two exact transfers between the unit families 026 and 337

Zhang, Yongxian · 20 December 2026

Suppose $A$ is the adjacency matrix of an SRG$(99,14,1,2)$. Use two of the three families in the [unconditional cover](2026-12-20-three-family-cover/README.md). An 026 here always means a **signed-unit** vector $u$ with $Au=-4u$, with 13 sites of each sign. A 337 is a signed-unit vector $b$ with $Ab=-4b-6\mathbf1$, with two positives and 35 negatives. The assertions hold graph-wide and also among the eligible fields of any one of the determinant-49 extensions. No rank, automorphism or absent family is assumed.

**Theorem.** The two positives of every 337 are nonadjacent and have at most one zero common neighbor. A triangle with one positive and two zeros cannot contain a neighbor of the other positive.

Each sign of an 026 induces only isolated vertices, isolated edges and **at most one** three-vertex path. Each edge of the path has its triangle completed by an opposite sign. Both signs have the same edge count $e$, with $e\le4$. At $e=4$ at most one of the two signs can contain a path.

There are two bijections. In the left column the marked object belongs to a 337. In the right column it belongs to an oriented 026.

| Marked object on $b$ | Marked object on $u$ |
|---|---|
| A zero common neighbor of the two positives | A path component on three negatives |
| A triangle with one positive and two zeros | An edge of two negatives whose triangle has a zero third vertex |

In particular, **in the absence of unit 026 alone**, both common neighbors of the 337 positives are negative, and neither positive lies in a triangle with two zeros. This removes the extra charge-one and charge-two absence conditions from this part of the [far-negative path reduction](../unpublished-neighbor-sieve/shared-norm-18/g337-far-paths.md). The condition on the maximum length of a far path in that reduction is separate.

## The charge-one obstruction to a doubled entry

Write $D=3I-A$, $d_i=D e_i$, $D_S=D1_S$. A field of charge $a$ satisfies $Af=-4f-2a\mathbf1$. We have
$$
 f^\top d_i=7f_i+2a,\qquad
 \|D_S\|^2=21|S|+2|S|^2-14e(S).
$$
Adding $D_S$ increases the charge by $|S|$. All the translations used here preserve eligibility, since the centered site translations have zero component at seven. We use the [short-shell bounds](../unpublished-neighbor-sieve/short-shell-moments.md). In particular integral fields of charge one and squared norm 21, and of charge three and squared norm 37, are signed units. For the latter statement a positive entry at least two permits subtraction of its mark, giving charge two and cost at most 20. A negative entry at most $-2$ permits addition of its mark, giving charge four and cost at most 44. Equality would require only nonpositive entries while the pivot has become positive.

Recall two facts about a charge-one field $v$ of squared norm 21. Its five positives $P$ span a single edge and its 16 negatives $N$ are independent, by [positive-pair counting](../unpublished-neighbor-sieve/shared-norm-18/cost21-hoffman-edge.md). Each negative sees two positives.

1. Every pair of positives has a negative common neighbor. Each endpoint of the positive edge sees seven negatives. These give seven incidences with other positives, saturating the available $1+2+2+2$. Each isolated positive sees six negatives, four paired with the two endpoints. The remaining pair multiplicities on the three isolated positives have degree two at each, hence are all one.
2. A zero site $x$ seeing two positives has four negative neighbors. They exhaust all $10-2=8$ two-step walks from $x$ to $P$, by $A^2=12I-A+2J$. Hence no neighbor of $x$ outside $N$ can itself see a positive.

Let $p,q$ be the positives of a 337. If they are adjacent, $b-d_p-d_q$ has charge one and squared norm $37+36-2(14+12)=21$. Its entries at $p,q$ are both $-1$, contradicting independence.

Now let $T$ be a triangle with $b$-values $1,0,0$, say at $p,x,y$. Then $u=b-D_T$ is neutral of cost $37+39-2(7+18)=26$. On $T$ its values are $0,-1,-1$. Elsewhere it adds the number of neighbors in $T$, at most one. The only possible doubled entry is $+2$ at $q$, if $q$ sees, say, $x$. In that event $v=d_q-u$ has charge one and cost $23+26-28=21$. Its values at $q,y$ are positive, and $x,p$ are zero. But $x$ sees both $q,y$ and its zero neighbor $p$ sees $y$, violating fact 2. Thus $q$ misses $T$ and $u$ is unit.

Finally let $x$ be a zero common neighbor of $p,q$, and put $T=\{p,x,q\}$. The field $u=b-D_T$ is neutral of cost $37+53-2(14+18)=26$. Its entries on $T$ are all $-1$. An exterior point with two neighbors in $T$ is either the other common neighbor $y$ of $p,q$ or the triangle mate on $px$ or on $qx$. No point sees all three, since $x$ and that point would be adjacent with two common neighbors. The two mates must be negative by the preceding paragraph. If $y$ were zero, $u_y=2$ and $v=d_y-u$ would again be a charge-one field of cost 21. Its positives $x,y$ would have as their only common neighbors the two zeros $p,q$, contradicting fact 1. Thus $y$ is negative and $u$ is unit. This proves the two forward maps, including the exclusion of nonunit outputs even when charge-one fields exist.

## The inverses and the shape of each sign

For an 026 and a triple $T$, the field $u+D_T$ has charge three and squared norm
$$
 107-14\left(e(T)-\sum_{i\in T}u_i\right).
$$
A negative triangle would give cost 23, impossible by the signed sum $-33$. A negative path of length two gives cost 37, hence a 337. Its endpoint values become positive and its middle value becomes zero. A triangle of values $-1,-1,0$ also gives a 337, with values $0,0,1$ in the same order. In either case an exterior negative adjacent to $T$ would give an entry below $-1$. Consequently the negative path is an entire component, and any negative edge with a zero third vertex is isolated in its sign. These constructions recover the same triples as in the forward maps. They also show that both triangle mates along a path must be positive.

Here is the extra restriction on the number of path components. Let $T$ be one such negative path. In $b=u+D_T$ both positive places are already taken by its endpoints. Every one of the 13 positives of $u$ therefore meets $T$. Their incidences with $T$ sum to $5+6+5=16$, by the neutral eigen-equation. If $T'$ is a second negative path, the positive common neighbors counted over $T\times T'$ number at least
$$
 \sum_{i:u_i=1} d_T(i)d_{T'}(i)
 \ \ge\ 16+16-13=19.
$$
The nine cross pairs have room for only 18. This proves the assertion for negatives, and negation gives the positive version.

Counting cross-sign edges from either side gives the common edge count $e$. Write $s$ for the total number of path components on the two sides and $Q$ for the sum of squared internal degrees on both sides. Then $Q=4e+2s$. The [exterior budget](../unpublished-neighbor-sieve/shared-norm-18/unit-neutral-positive-support.md#exterior-budget-for-any-two-sign-difference) at sign size 13 gives
$$
 0\le H_0=21-5e-s-\sum_{j\ge3}\binom{j-1}{2} H_j,
$$
where $H_j$ counts exterior sites seeing $j$ members of each sign. This proves the edge bounds.

## Population consequences

Write $B_1$ for the number of 337 fields having a zero common neighbor, and $B_2$ for the total number of marked triangles of values $1,0,0$ over all 337 fields. Let $U$ count oriented unit 026 fields. The two bijections and the shape theorem give
$$
 B_1\le U,\qquad B_2+2B_1\le \sum_u e(u)\le 4U.
$$
In fact $B_1+B_2$ bounds from above the number of 337 fields failing at least one of the two restrictions. The case of a 337 satisfying both restrictions and the existence of unit 026 fields remain open.
