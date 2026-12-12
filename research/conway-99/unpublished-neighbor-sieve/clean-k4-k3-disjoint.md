# No disjoint clean four-clique and three-clique at one root

Author: Zhang, Yongxian.

Let $G$ be a putative strongly regular graph with parameters $(99,14,1,2)$. Pick any vertex $o$ (the **root**). Its fourteen neighbours induce a perfect matching: each of them has exactly one common neighbour with $o$. Call the seven matched pairs **axes**. For axes $a,b$ let $C_{ab}$ denote the four vertices off the closed neighbourhood of $o$ whose two neighbours in $N(o)$ lie on $a,b$, respectively. There is one for each choice of signs on these two axes: a pair of signed parents on distinct axes has $o$ and precisely one further common neighbour; a matched pair has only $o$. Call $ab$ **clean** if the nine sites comprising $o$, the four parents and $C_{ab}$ induce a $3$-by-$3$ rook graph (two distinct positions adjacent if and only if they share a row or a column).

**Theorem.** There is no partition of the seven axes into $U,V$ of sizes $4,3$ such that every pair within $U$ and every pair within $V$ is clean. This is a subgraph exclusion in the clean graph on axes, not an exclusion of either clique individually. No cross pair is required to be clean. There is no automorphism, rank or wing-size hypothesis.

## The finite input

We use the labeled 51-site enumeration of [the earlier at-most-one-cross-edge result](clean-k4-k3-cross-edge.md), pinned at [commit 7671b200](https://github.com/mxym/math/blob/7671b200ab98a5958ecd2fa796da728338519a0e/research/conway-99/unpublished-neighbor-sieve/clean_k4_k3_cross_edge.py). Its 51 sites are $o$, all fourteen neighbours of $o$, and the $9\cdot4$ sites in the cells internal to $U$ or $V$. Write $Q$ for the induced graph on these sites. That enumeration, **before** any cross-edge requirement, covers every such $Q$ up to relabeling by 768 labeled charts. These are not graph isomorphism classes. We use the coverage and the charts, not the earlier bound on how many cross pairs can be clean.

For clarity, a clean nine-set is met exactly once by each outside site: all required common neighbours for any pair within the rook graph already lie inside it, and the number of external edges is $9(14-4)=90$. Thus a site of any other cell touching the clean axis pair already sees a parent there and has no neighbour among its four cell sites. A site of any cell disjoint in axes sees exactly one of its four sites. These statements apply to **unmarked** cells too, regardless of their own edges.

Recall briefly why the earlier enumeration applies. The 24 sites in the six $U$-cells have triples of neighbours in the three $V$-cells, using the perfect matchings between disjoint clean cells. Their triples are distinct, since two sites cannot have three common neighbours. For two distinct $V$-cells, each pair of sites already has a common parent if their signs on the shared axis agree. The other capacities are $1$ for equal signs, $2$ for opposite signs, totaling 24. They are saturated by the 24 triples. The earlier checker enumerates the resulting binary tensors (816, reduced to 34 under signed permutations of $V$), their partitions into six transversals (106 across those representatives), packet assignments, signed site labels and disjoint $U$-cell matchings subject to the common-neighbour limits. Its minority-sign test uses that each site of a $V$-cell must see two neighbours on each sign of a fixed $U$-axis among the cells incident to that axis. Three are already in its matched $U$-cells. The coverage and gauges are detailed in the linked proof.

## A second, necessary tensor on each face

Fix $i\in U$ and write $U\setminus\{i\}=\{a,b,c\}$. The face has three cells $X=C_{ab}, Y=C_{ac}, Z=C_{bc}$. For sites $x,y$ in two different face cells, they are nonadjacent, so their remaining common-neighbour requirement is exactly
$$
r(x,y)=2-|N_Q(x)\cap N_Q(y)|.
$$
Only sites in the twelve-element set $D_i=\bigcup_{d\in V}C_{id}$ can supply this requirement. Indeed the 48 sites outside $Q$ are exactly the cross cells $C_{jd}$ with $j\in U,d\in V$. For $j\ne i$, at least one of the two face cells contains axis $j$, excluding all its contacts with $C_{jd}$. Conversely each $w\in D_i$ has one neighbour in **each** of $X,Y,Z$ by the clean nine-set property.

Define $T(x,y,z)$ as the number of such $w$ with those three neighbours. This $4^3$ tensor is binary, since distinct $w$ with the same triple would have at least three common neighbours. By the preceding two directions its two-coordinate margins are exactly $r$, for example $\sum_z T(x,y,z)=r(x,y)$. In particular,
$$
r(x,y) \ \le\ \#\{z\in Z:r(x,z)>0,\ r(y,z)>0\}.
$$
This necessary inequality is tested in all three choices of paired cells. It is enough by itself: no search for the full tensor or for edges among the remaining 48 vertices is needed.

## Replay

Run `python3 clean_k4_k3_disjoint.py` from this directory. This standard-library checker pins the earlier source by SHA-256 (LF line endings), adds an observation after its old cross-edge test, and otherwise keeps the same enumeration, including the old assertions. In the stored numbering the six $U$-cells occupy consecutive four-point blocks $0,\ldots,23$ indexed by the lexicographic pairs of $0,\ldots,3$. Every one of the four omitted-axis choices is inspected at every chart.

| Eligible clean cross pairs under the older test | Faces violating the displayed inequality | Labeled charts |
|---:|---:|---:|
| 0 | 1 | 192 |
| 0 | 2 | 384 |
| 1 | 1 | 192 |

Thus at least one face fails in every chart, proving the exclusion. The argument does not assert that any other clean-axis pattern extends to a graph, or decide existence of the graph.

## Independent check

The [independent checker](clean_k4_k3_pre_cross.py) stops the pinned prior enumeration immediately after each 51-site chart is constructed, before any clean cross edge is tested. It rebuilds the adjacency sets and all four triples of face cells, then counts actual possible third sites with positive pair margins. The [recorded output](clean_k4_k3_pre_cross.txt) gives 768 distinct charts: 384 fail one face and 384 fail two. Consequently the older cross-edge eligibility check is not needed for the new result.
