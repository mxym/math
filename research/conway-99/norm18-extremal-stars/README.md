# The zero-star graph of an arbitrary 018 field at eight edges

Suppose $A$ is the adjacency matrix of a hypothetical SRG$(99,14,1,2)$ and there is an integral $(-4)$-field of squared norm 18. This is family 018 in the [three-family cover](../progress/2026-12-20-three-family-cover/README.md). The [support lemma](../short-support-packing/README.md) gives two independent nine-sets $S,R$ with four edges per vertex across them. Put $T=S\cup R$.

**Theorem.** If the graph on the zero-stars of an 018 field has exactly eight edges, it is a nine-vertex path or the union of a six-vertex path and a triangle. The height-two sites induce a matching of size eight with two isolated vertices. There is a canonical norm-14 Fano field, disjoint from $T$ and orthogonal modulo seven to every integral $(-4)$-field. The positive Fano shore consists of the two endpoints, the two isolated height-two sites and three height-one sites. All seven negatives have height one. Exactly two sites of $S$ and two sites of $R$ miss the Fano support.

No modular rank, symmetry, Fano field or other field is assumed in this statement.

## A sum of nonnegative integers

Let $h$ be zero on $T$ and the common number of neighbors in each of $S,R$ elsewhere. Use $Z,O,H$ for the exterior sites of height zero, one, two. By the [height-three bound](../unpublished-neighbor-sieve/shared-norm-18/height-three.md), there are $m\in\{0,1\}$ sites of height three, and the three set sizes are $9-m,54+3m,18-3m$. If present, the height-three site $x$ sees five zero-stars, three sites of $O$ and no sites of $H$. Write $r=e(Z)$, and let $w_i$ be the number of neighbors of $i$ in $Z$.

The integer vector $d=A1_Z-h$ is zero on $T$. Since $Ah=18\mathbf1-4\cdot1_T-5h$,

$$
(A+I)d=12\cdot1_Z-2m\mathbf1+4\cdot1_T+4h.
$$

On $Z$ the entry $d_i$ is the internal degree. On $H$ it is also the internal degree, since the ten exterior neighbors of $i$ have height sum eight and cannot include a height-three site. On $O$ it is $w_i-1$. In particular the only possible negatives are $-1$ on $O$.

The following identities apply to both height profiles.
$$
e(H)=r-4m,\qquad
\sum_{i\in Z\cup O\cup H}\binom{d_i}{2}=18+m-r .
$$

Indeed a zero-star $z$ sees $4+d_z-2[z\sim x]$ sites of $H$, omitting the indicator if $m=0$. Counting $Z,H$ incidences gives $36+2r-14m=2|H|+2e(H)$. Now $A^2=12I-A+2J$ and $\|h\|^2=126$ give
$$
\|d\|^2=12|Z|-2r+2|Z|^2-36|Z|+126=72-2r-10m.
$$
Also $\sum d=14|Z|-90=36-14m$. Subtract $\binom{d_x}2=1$ when $m=1$.

## Eight edges force a new Fano field

The [zero-star pair bounds](../unpublished-neighbor-sieve/shared-norm-18/n18-zero-stars-switches.md) show that eight zero-stars induce at most seven edges. Thus if $r=8$ there are nine zero-stars and $m=0$. Consider
$$
b=(3I-A)(1_Z-1_T)-\mathbf1.
$$
Since the argument of $3I-A$ has sum $-9$, $(A+4I)b=0$. For every integral $(-4)$-field $f$, $b^\top f=7(1_Z-1_T)^\top f$. On $T$, $b$ is zero. Its other entries are
$$
 b_z=2-\deg_Z(z),\quad b_i=1-\deg_H(i)\quad(i\in H),\quad
 b_o=1-w_o\quad(o\in O).
$$
Using $(3I-A)^2=7(3I-A)+2J$, $Z$ anticomplete to $T$, and $e(T)=36$ shows $\|b\|^2=14(9-r)=14$. Therefore $b$ has the [Fano geometry](../progress/2026-12-20-rank-free-m9.md). Its two signed shores have size seven and degree four across. Pairs in the same shore have two common neighbors in the other shore, and all common neighbors are accounted for there. Thus a point outside the signed support sees either no signed sites or one of each sign.

Write $t$ for the number of degree-three vertices of $Z$ and $u$ for the number of degree-two vertices in $H$. The degrees lie in $[1,3]$ and $[0,2]$, respectively. Since both degree sums are 16, the positive and negative distributions of $b$ are as follows.

| Sign | $Z$ | $H$ | $O$ |
|---|---:|---:|---:|
| Positive | $t+2$ | $u+2$ | $3-t-u$ |
| Negative | $t$ | $u$ | $7-t-u$ |

A negative in $H$ misses all $u+2$ positives there, since these are isolated. It misses only three positives in total, so $u\le1$. If $u=1$, these three positive sites are the full set missed by the negative in $H$. Every other negative sees exactly two of the three, since its other two positive neighbors are precisely the two it shares with the negative in $H$.

Every positive in $Z$ sees five sites in $H$. Every positive in $O$ has $w=0$ and sees just one site in $H$, since its twelve exterior neighbors have height sum 13. Summing their incidences with $H$ gives $5(t+2)+3-t-u$. The $16-2u$ unsigned sites in $H$ have room for one positive each, and the $u$ negative sites have four. Hence
$$
 5(t+2)+3-t-u\le16-2u+4u,
 \qquad 4t\le3+3u.
$$
The options $(t,u)$ are $(0,0),(0,1),(1,1)$.

If $(t,u)=(0,1)$, the three positives in $H$ have two neighbors in $Z$ each. The two positive leaves of $Z$ have one each. All eight contacts are unsigned sites of $Z$, because there are no negatives in $Z$ and positives are independent. No such site can see two positives, but only seven sites are available.

If $(t,u)=(1,1)$, the sole negative in $Z$ has seven neighbors in $H$, two of them positive, none negative. Each of the five remaining neighbors is unsigned and must see a positive. It cannot see any positive in $H$, and the sole positive in $O$ uses its single $H$ contact at the negative in $H$. Consequently all five must see a positive leaf in $Z$. The negative in $Z$ is adjacent to exactly two of the three leaves, since it already sees two positives in $H$. Its common-neighbor capacities with the three leaves sum to $1+1+2=4$, a contradiction.

Therefore $(t,u)=(0,0)$. This proves the distributions and the matching assertion. The positive contacts with $S$ total $2\cdot2+3=7$, and all are at distinct sites. The same holds for $R$. Finally $Z$ consists of one path and possible cycles. Its endpoints are independent, and cannot have a common neighbor in $Z$ since there are no negatives there. The path has at least four vertices. The zero-star pair bounds allow only cycles of lengths three, six and nine, so the only possibilities are the two in the theorem.
