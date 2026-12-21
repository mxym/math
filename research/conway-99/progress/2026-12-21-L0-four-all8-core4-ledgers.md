# Four all-eight native Hoffman cocliques with four common points have only three triangle ledgers

Zhang, Yongxian

Assume the original-zero-class extra \(339\) inventory \(L\) is empty, as in [the native Hoffman inventory note](2026-12-21-native339-empty-Hoffman-four-six/README.md). Suppose that \(C_1,\ldots,C_4\) are four actual native \(22\)-cocliques meeting pairwise in eight vertices and all four in the same four-site set \(I\). This is a different branch from a common-root intersection-one four-cycle. It is **not** excluded below. The result is a three-row finite necessary reduction, with no absence assumption on \(026\) or on negative triangles.

Put \(X=\sum_i1_{C_i}-\mathbf1\). It is native of charge one and squared norm \(107\). Since every triple intersection is already \(I\), it takes values \(3,1,0,-1\) on the four common sites, the 24 double-occupancy sites, the 24 single-occupancy sites, and the 47 exterior sites, respectively. Each pair-only block has four sites and each single-only block six. The independent four-set \(I\) gives
\[
g=D1_I-X,\qquad a(g)=3,\quad \|g\|^2=116+107-184=39 .
\]
Here \(X\cdot D1_I=7\cdot12+2\cdot4=92\). The common sites have \(g=0\); double sites have \(g=-1\), singleton sites zero, and exterior sites \(1-d_I\). Thus there is no positive double. Since \(L=0\), \(g\) must be the literal station \(D1_T\) of an actual triangle \(T\). Its positive sites are precisely the exterior vertices of \(I\)-height zero, which are consequently the three vertices of \(T\). Its values also force every exterior site off \(T\) to have \(I\)-height one or two. From \(\sum d_I=56\) and \(\sum\binom{d_I}{2}=12\), the counts of heights \(0,1,2\) are \(3,32,12\). The height-one sites miss \(T\), the twelve height-two sites each see one \(T\)-vertex, every double site sees one \(T\)-vertex and every singleton misses it. In particular \(I,T\) are anticomplete.

A vertex of \(T\) has two neighbors on \(T\). With each of the four core points it has exactly two common neighbors, because they are nonadjacent. These witnesses are only the height-two sites: no singleton or double site contacts the core, and a height-one exterior site misses \(T\). Each witnessed site uses two core labels, so each \(T\)-vertex has four height-two neighbors. At a given \(T\)-vertex the four two-element labels form a simple 2-regular graph on \(I\). Simplicity follows because two sites with the same pair label cannot also share their \(T\)-vertex (that would be three common neighbors). This is a 4-cycle. Across the three \(T\)-vertices, each edge of the labeled \(K_4\) on \(I\) is used twice, from its two ambient common neighbors. The three cycles are therefore distinct, each omitting a different perfect matching of this \(K_4\).

There are eight other exterior neighbors of each \(T\)-vertex, all double sites. For a fixed vertex \(v\in T\), label each of its eight double sites by the pair of cocliques it belongs to. The four coclique rows at \(v\) give degree four in this \(K_4\) multigraph: the other \(T\)-vertices, the height-two sites and all root \(I\)-sites supply no neighbors in any \(C_i\). In a degree-four multigraph on \(K_4\), opposite edge multiplicities equal (subtract the degree sums across each two-versus-two split). Thus at \(v\) there are \(m_{v,j}\) copies of each of the two complementary pair labels of axis \(j\), for \(j=1,2,3\). These give a nonnegative integer \(3\times3\) ledger with row and column sums four, as every one of the six pair-only blocks contains four sites. The \(T\)-vertices and the three \(K_4\) axes on the **coclique indices** can be relabeled independently: the latter are not the \(K_4\) axes of the four physical core sites used above.

For distinct vertices \(v,w\) of \(T\), their exterior wings each have twelve sites, and there is a perfect matching between the wings. Indeed each site of the first wing is nonadjacent to \(w\), already shares \(v\) with \(w\), and must have exactly one more common neighbor in the exterior wing of \(w\); the reverse also holds. Since each wing has eight double and four height-two sites, at least four cross-matching edges must join double sites. A double-to-double edge requires disjoint coclique labels, i.e. the same ledger axis and complementary pair labels. Therefore
\[
                  \sum_j\min(m_{v,j},m_{w,j})\ge2 .
\]
The following standard-library check lists the complete necessary ledgers up to independent row and column permutations:
\[
\begin{pmatrix}0&2&2\\2&0&2\\2&2&0\end{pmatrix},\qquad
\begin{pmatrix}0&2&2\\2&1&1\\2&1&1\end{pmatrix},\qquad
\begin{pmatrix}1&1&2\\1&2&1\\2&1&1\end{pmatrix}.
\]
```python
from itertools import product, permutations, combinations
rows = [r for r in product(range(5), repeat=3) if sum(r) == 4]
perm = list(permutations(range(3)))
kept = []
all_orbits = 0
for M in product(rows, repeat=3):
    if any(sum(M[i][j] for i in range(3)) != 4 for j in range(3)):
        continue
    if sum(M, ()) != min(tuple(M[i][j] for i in p for j in q)
                          for p in perm for q in perm):
        continue
    all_orbits += 1
    if all(sum(min(x, y) for x, y in zip(M[i], M[j])) >= 2
           for i, j in combinations(range(3), 2)):
        kept.append(M)
assert all_orbits == 9
assert kept == [((0,2,2),(2,0,2),(2,2,0)),
                ((0,2,2),(2,1,1),(2,1,1)),
                ((1,1,2),(1,2,1),(2,1,1))]
```

For any wing pair with row overlap exactly two, equality holds at both ends of the cross-matching bound: exactly four double-to-double edges occur, and no height-two-to-height-two edge is possible across those wings. For the first ledger this is true across every wing pair. These are necessary physical constraints only; no surviving ledger is claimed to extend to the full graph.

