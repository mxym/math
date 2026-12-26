# Seven grids on thirty-six points

**Yongxian Zhang** · AI-assisted research draft · [中文摘要](README.md) · [Pair-by-pair check](verify.py)

For a simple graph $G$ on $N$ vertices, let $M(G)$ be the set of positive integers $m$ for which one can partition the edges of the complete multigraph $mK_N$ into copies of $G$. Write $L_2(q)$ for the $q$ by $q$ lattice graph, also called the rook graph. Two distinct cells are adjacent if they are in the same row or column. The graph is the line graph of $K_{q,q}$.

**Theorem.** One can arrange the same 36 points on seven $6$ by $6$ grids so that each pair of points shares a row or column in exactly two grids. Consequently
$$
 M(L_2(6))=2\mathbb Z_{>0},\qquad
 M(\overline{L_2(6)})=5\mathbb Z_{>0}.
$$

The first spectrum is the specific question posed by Cioabă and Cameron immediately after Proposition 5.3 in [*A Graph Partition Problem*](https://doi.org/10.4169/amer.math.monthly.122.10.972), p. 979 ([preprint, §5](https://arxiv.org/pdf/1408.0371#page=11)). The proof below concerns order six. It does not require a projective plane.

## 1. Why one example suffices

The degree of $L_2(6)$ is 10. A partition of $mK_{36}$ needs $35m/10=7m/2$ copies by counting at a vertex, so $m$ must be even. A construction for $m=2$ can be repeated to give every positive even $m$.

Taking the complements of all seven copies gives multiplicity $7-2=5$ on each pair. The degree of the complement is 25, so a partition using it needs $35m/25=7m/5$ copies. This proves the second spectrum once we give the grids.

## 2. From a difference matrix to paired partitions

Work over the residues $R=\mathbb Z/6\mathbb Z$. Let $D$ be a matrix with six rows indexed by $a=0,\ldots,5$ and twelve columns indexed by $j=0,\ldots,11$. Suppose it has the following two properties.

1. For every $a\ne b$, the twelve differences $D_{aj}-D_{bj}$ contain each residue twice.
2. There are five disjoint pairs of columns $(j,k)$ such that the six differences $D_{aj}-D_{ak}$ run over the residues once in each pair.

On the point set $R^2$ define thirteen functions to $R$ by
$$
 H(a,t)=a,\qquad F_j(a,t)=t+D_{aj}.
$$
Use the list of fourteen functions consisting of $H$ twice and each $F_j$ once. For two distinct points with the same first coordinate, precisely the two copies of $H$ agree. If their first coordinates $a,b$ differ, then
$$
 F_j(a,t)=F_j(b,u)\quad\Longleftrightarrow\quad D_{aj}-D_{bj}=u-t.
$$
By property 1 precisely two functions agree on these points as well.

Pair $F_j$ with $F_k$ as in property 2. Pair each of the two remaining functions $F_j$ with one copy of $H$. Every pair of functions gives a bijection $R^2\to R^2$. Indeed, from $(F_j,F_k)$ the difference recovers $a$ uniquely, and then $F_j$ recovers $t$. From $(H,F_j)$ recovery is immediate.

Use the two function values in each pair as the row and column of a grid. No two distinct points agree in both functions of a pair. Thus the two agreements counted above occur in two different grids. This proves the assertion from the two properties of $D$.

## 3. The certificate

The following matrix was found by searching directly for rows over $R$, imposing the row differences and retaining partial matrices with five disjoint column pairs whose differences were still distinct down the rows.

$$
D=\begin{pmatrix}
0&0&0&0&0&0&0&0&0&0&0&0\\
0&0&1&1&2&2&3&3&4&4&5&5\\
0&0&2&3&1&5&4&5&1&2&3&4\\
0&1&0&5&3&4&1&5&4&3&2&2\\
0&3&0&2&5&1&5&4&2&4&3&1\\
0&4&2&0&4&3&5&1&3&1&2&5
\end{pmatrix}.
$$

Here is a hand check of property 1. Read each string as the entries of row $a$ minus row $b$ modulo six. Each digit occurs twice in each string.

| $(a,b)$ | Differences | $(a,b)$ | Differences | $(a,b)$ | Differences |
|---|---|---|---|---|---|
| 0,1 | 005544332211 | 1,2 | 005413543221 | 2,4 | 032124515403 |
| 0,2 | 004351215432 | 1,3 | 051254240133 | 2,5 | 020332544115 |
| 0,3 | 050132512344 | 1,4 | 031531452024 | 3,4 | 040343212551 |
| 0,4 | 030415124235 | 1,5 | 025145421330 | 3,5 | 034551241203 |
| 0,5 | 024023153541 | 2,3 | 052441303512 | 4,5 | 054214035312 |

For property 2 take the following column pairs, subtracting the second column from the first.

| $(j,k)$ | Differences |
|---|---|
| 0,4 | 045312 |
| 1,2 | 054132 |
| 3,9 | 031245 |
| 5,6 | 051324 |
| 7,10 | 042315 |

The remaining columns are 8 and 11. Thus our last two grids are $(H,F_8)$ and $(H,F_{11})$. These tables complete the proof. $\square$

## 4. Relation to prior designs

Property 1 is the difference-matrix condition with index two. Taking the fibers of the fourteen functions gives a resolvable $2$-$(36,6,2)$ multidesign. This part of the method is classical. See D. Jungnickel, [*On the existence of small quasimultiples of affine and projective planes of arbitrary order*](https://doi.org/10.1016/0012-365X(90)90020-I), *Discrete Mathematics* **85** (1990), 177–189, especially Example 6.1(d). For the grid problem one also needs a pairing into orthogonal parallel classes. Property 2 gives that pairing explicitly.

There is a short distinction between this particular array and the projection method of Example 6.1(d). The displayed $D$ cannot be obtained by projecting a difference matrix of index one over a group of order 12 along a homomorphism onto $R$. Suppose there were such a lift. In the first three rows, both entries in columns 0 and 1 would belong to the kernel, which has order two. The quotients of the two entries in each of these three rows could take only two values. Two rows would therefore have equal quotients. Since the kernel is abelian, the quotient between those rows would agree in columns 0 and 1, contradicting index one. This is a statement about this array and projection, without any assertion about isomorphism classes of underlying designs.

The companion program checks the seven explicit grids on all 630 point pairs, independently of the difference-table proof. This research draft has not been independently peer reviewed or formally verified. No claim of priority is made.
