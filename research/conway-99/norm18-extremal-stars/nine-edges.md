# Nine zero-star edges force a second field and an exact rank-18 section

Use the [018 notation](README.md). In a hypothetical SRG$(99,14,1,2)$ with a norm-18 field, write $T$ for its 18-site support, and $Z,O,H$ for exterior vertices of heights zero, one and two. The bounds on [zero-star subsets](../unpublished-neighbor-sieve/shared-norm-18/n18-zero-stars-switches.md) give $e(Z)\le9$.

**Theorem.** Suppose $e(Z)=9$. The real $(-4)$-eigenspace supported entirely on $T\cup O$ has dimension **exactly 18**. It contains a nonzero integral field supported entirely on the 54 sites $O$. Thus there is a second field disjoint from the first, with no imposed bound on its norm.

There are 99 possibilities up to isomorphism for the incidences between the nine zero-stars and the 18 height-two sites under the tests below. Including the matching on the height-two sites gives 445,502 possibilities. These are counts of partial graphs meeting specified necessary conditions. No completion is assumed.

## Recognizing the 27 sites without an eigenfield

There is no height-three site when $e(Z)=9$, since then $Z$ would have just eight sites. Put $D=3I-A$. The computation of $\|D(1_Z-1_T)-\mathbf1\|^2$ in [the eight-edge argument](README.md) gives $14(9-e(Z))=0$. Its entry formulas now show that $Z$ induces a 2-regular graph, $H$ induces a perfect matching and every member of $O$ has a single neighbor in $Z$. Every member of $H$ has three neighbors in $Z$ and every member of $Z$ has six in $H$. The possibilities for $Z$ are $3C_3,C_6+C_3,C_9$.

Conversely, suppose only that the graph contains disjoint sets $Z,H$ of sizes 9 and 18. Assume $Z$ induces one of these three graphs, $H$ induces a perfect matching, and each member of $Z$ has six neighbors in $H$ while each member of $H$ has three neighbors in $Z$.

Let $B=A[Z]$, $P=A[H]$, and $M=A[Z,H]$. For every distinct pair in $Z$, its required number of common neighbors outside $Z$ is the corresponding entry of $2J-B-B^2$. These entries sum to $72-9-9=54$ over unordered pairs. The columns of $M$ already use all 54 slots. Consequently no vertex outside $Z\cup H$ has two neighbors in $Z$, and
$$
 MM^\top=6I+2J-B-B^2.
$$
Write $O$ for the 54 outside vertices with one neighbor in $Z$, and $T$ for the other 18.

The matrix $G=3I-A+J/9$ is seven times orthogonal projection onto the $(-4)$-eigenspace. For $x=2\cdot1_Z+1_H$ we have $\|x\|^2=54$, $\sum x=36$ and $x^\top Ax=4\cdot18+4\cdot54+18=306$. Hence $x^\top Gx=0$ and $Gx=0$. In particular every site in $O$ sees two members of $H$, and every site in $T$ sees four. Using $A^2=12I-A+2J$ on $1_Z$ gives the remaining degrees.

| Vertex | In $Z$ | In $H$ | In $T$ | In $O$ |
|---|---:|---:|---:|---:|
| $Z$ | 2 | 6 | 0 | 6 |
| $H$ | 3 | 1 | 4 | 6 |
| $T$ | 0 | 4 | 4 | 6 |
| $O$ | 1 | 2 | 2 | 9 |

If $T$ is bipartite, it has two shores of size nine. Their signed difference is a $(-4)$-field, since the eigen-equation holds on $T$ and $A+4I$ is positive semidefinite. The table then gives exactly the 018 configuration with nine zero-star edges. We do not assume that bipartiteness follows from the 27 sites.

## Two relations and a residual field

The table gives $G(1_Z-1_T)=0$ in addition to $Gx=0$. These independent relations are both supported on the same 45 sites $Z\cup H\cup T$. Since $\operatorname{rank}G=44$, the columns at these 45 sites span at most 43 dimensions in the eigenspace. There is a nonzero $(-4)$-field orthogonal to those columns, so it vanishes on all 45 sites. It can be chosen integral by solving over the rationals and clearing denominators. This part of the conclusion already follows without enumeration or any assumption of bipartiteness.

## The incidence and matching counts

The columns of $M$ are distinct triples, since any two vertices have at most two common neighbors. No column can contain the entire closed neighborhood of any site of $Z$ within $Z$. Otherwise the site and its adjacent column would have two common neighbors just within $Z$. Subject to these restrictions, enumerate all triples with pair multiplicities prescribed by $MM^\top$. The diagonal follows too, since each triple through a site contributes two pairs through that site.

On the resulting 18 columns, two distinct triples $s,t$ can be matched only if they meet in at most one site. Further, $t$ must avoid every $i$ in $Z$ whose closed neighborhood in $Z$ meets $s$ twice. Otherwise the site $i$ and the column $s$ exceed their common-neighbor capacity after the matching edge is added. Apply the same condition with $s,t$ exchanged.

| $Z$ | Triple systems with $Z$ fixed | Orbits | Matchings summed over representative systems | With all fixed-label systems | Orbits including matching |
|---|---:|---:|---:|---:|---:|
| $3C_3$ | 12 | 1 | 6,366,072 | 76,392,864 | 60,224 |
| $C_6+C_3$ | 432 | 12 | 526,522 | 18,982,056 | 264,936 |
| $C_9$ | 1,480 | 86 | 130,994 | 2,165,812 | 120,342 |

All group actions are graph automorphisms of $Z$ acting on the triples. The types of the vertices are retained. The [checker](nine_edges.py) fills all remaining slots of one pair at a time by unordered distinct triples. It takes the orbit of each resulting system and computes the stabilizer action on its columns. For each stabilizer element it counts invariant perfect matchings by choosing the mate of one uncovered column and taking the entire orbit of this edge. An overlap before the orbit closes rejects that choice. Averaging the counts gives the final column by Burnside's lemma.

## Exact rank

It suffices to show $\operatorname{rank}G[Z\cup H]=26$. Indeed the rank of the evaluation map on this set is the dimension of the span of its projected coordinate vectors, given by the rank of their Gram matrix. Its kernel then has dimension $44-26=18$.

On the two-dimensional space constant separately on $Z,H$, the restricted matrix acts by
$$
 \begin{pmatrix}2&-4\\-2&4\end{pmatrix},
$$
of rank one. On the orthogonal complement $J$ vanishes, and $3I-P$ is positive definite with inverse $(3I+P)/8$. The Schur complement on the $Z$ contrasts, multiplied by eight, is
$$
 8(3I-B)-3MM^\top-MPM^\top.
$$
It is enough to show that this is positive definite on the contrasts.

If all cycles have length three or six, then $B^2-B$ is positive semidefinite since the eigenvalues belong to $\{-2,-1,1,2\}$. Bounding $P$ above by $I$ shows the displayed form is at least $4(B^2-B)$ on the contrasts. Equality at a nonzero null vector $v$ would require $Bv=v$ and $PM^\top v=M^\top v$. The first condition is possible only on the six-cycle.

In that case each column contains one triangle site, as it cannot contain two and the triangle has 18 incidences. The pairs on the six-cycle in these columns are the six adjacent pairs once each, the six distance-two pairs once each, and the three opposite pairs twice each. The six entries of $v$ in cyclic order satisfy $v_{i-1}+v_{i+1}=v_i$ and $v_{i+3}=-v_i$. Hence the entries of $M^\top v$ are the six adjacent sums, the six individual values, and six zeros. They must occur with even multiplicities for $P$ to fix this vector.

Write the largest entry of $v$ as $b>0$ and its two neighbors as $a,c$. Then $a+c=b$ and $a,c\ge0$ by maximality. In order the values are $a,b,c,-a,-b,-c$. If $a\ne c$, the largest adjacent sum $b+\max(a,c)$ is strictly greater than $b$ and occurs only once. If $a=c=b/2$, the value $b$ occurs only once among the individual entries and is absent from the adjacent sums. This rules out the required even multiplicities.

For $C_9$ add $8J$ to the displayed Schur complement, which does not change it on the contrasts. The constant eigenvalue becomes $-64+72=8$. For each of the 86 representative triple systems the checker visits **every** allowed matching, 130,994 tests in total. It uses integer fraction-free elimination and checks that all leading principal minors are strictly positive. The number visited is compared with the independently accumulated count of invariant matchings for the identity permutation in each stabilizer. Every test passes. This proves the rank assertion.

Run the following command from this directory with Python 3.10 or later. No third-party modules are needed.

~~~sh
python3 -B nine_edges.py
~~~
