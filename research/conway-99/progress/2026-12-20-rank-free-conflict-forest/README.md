# No induced four-cube and no cyclic conflict component at any rank

Zhang, Yongxian · 20 December 2026

**Theorem.** Suppose $G$ is strongly regular with parameters $(99,14,1,2)$. Take any two disjoint independent eight-sets $P,N$ inducing a 4-regular bipartite graph. Let $H$ consist of the vertices outside $P\cup N$ with two neighbours in $P$. Join two members of $H$ in an auxiliary graph $K$ when they share exactly two neighbours in $P\cup N$. Then $K$ is a disjoint union of paths, allowing isolated vertices. In particular **$G$ has no induced $Q_4$**.

This removes the rank condition from the [four-cube](../../unpublished-neighbor-sieve/shared-norm-18/q4-excluded-r36.md) and [conflict-cycle](../../unpublished-neighbor-sieve/shared-norm-18/n16-r36-conflict-forest.md) conclusions. The hypothesis on the two shores covers every integral $-4$-eigenvector of squared norm 16 by the [height lemma](../../unpublished-neighbor-sieve/n16-zero-star-forest.md). No automorphism, rank assumption, prior rank-sensitive input list or external data file is used. Other norm-16 supports and the existence of $G$ remain open here.

## Why only an octagon needs checking

Let $B$ be the crossing adjacency, with rows indexed by $P$. Since $A^2=12I-A+2J$, the least eigenvalue of $A$ is $-4$. The difference of the two shore indicators attains this Rayleigh quotient. Thus every exterior site sees equally many points on both shores, say $x$. Three positive neighbours would each see four negative sites, with pairwise intersections of size at most one since the three already share the exterior site. Their union would have size at least nine. Hence $x\le2$. There are 80 exterior positive incidences and $2\binom82-8\binom42=8$ remaining positive pair incidences. The numbers of vertices of heights $2,1,0$ are $8,64,11$, denoted by $H,Y,Z$ respectively. Applying the identity for $A^2$ to $1_P$ gives
\[
 d_Z(h)=4+d_H(h),\quad d_H(z)=2+d_Z(z),\quad d_Z(y)=1+d_H(y)
 \qquad (h\in H,\ z\in Z,\ y\in Y).
\]

Write $W_h$ for the four shore neighbours of $h$. On $P$ put one edge between the two positive contacts of each $h$. This multigraph $D$ has adjacency $2I+2J-BB^\top$, by the pair quotas. Its row sums are two, and the same holds on the negative shore. Thus each signed vertex occurs twice among the words $W_h$. Each component of $D$ has even order, since the rows of $2B-J$ have Gram $4(2I-D)$ and sum to zero on that component.

A neighbour in $K$ consumes two of the four contacts of a word, so $\Delta(K)\le2$. Adjacent vertices in $K$ already have two common neighbours. They are nonadjacent in $G$ and their $Z$-neighbourhoods are disjoint. A cycle of length $r$ in $K$ uses all four contacts of each word on the cycle. Its $r$ positive sites are a union of components of $D$, hence $r$ is even. For $r=4$ at least 16 incidences into 11 zero sites would require at least five double hits. Only the two opposite pairs can contribute them, at most twice each. For $r=6$ all contacts of the other two words would have to be shared with each other, exceeding two. This leaves $K=C_8$. In an induced four-cube the two shore pairs in each word must be antipodal, as nonantipodal pairs have used both common neighbours. Both antipodal pairs reappear, necessarily in different words. Thus every vertex of $K$ would have degree two.

For $K=C_8$, $H$ is independent in $G$. Indeed if $ab$ is an edge, let $L,R$ be the zero neighbourhoods of $a,b$. Both have size at least five and $|L\cap R|\le1$, leaving at most two sites outside their union. No word can conflict with both $a,b$ since it needs at least four zero neighbours. Each of the four distinct conflict neighbours of $a,b$ must avoid one of $L,R$ and can use at most two vertices of the other. All four therefore see the same two remaining sites, a contradiction. This argument does not require a classification of edges on $H$.

## Direct enumeration in cyclic order

Label $H$ cyclically. The blocks $D_i=W_i\cap W_{i+1}$ partition the 16 signed sites into eight pairs. If $x_i=|D_i\cap P|$ then $x_{i-1}+x_i=2$. There are two cases. We first choose the coordinate system on $H$ using only the zero sites, then keep all relative positions of the signed blocks.

* **Mixed pairs.** Write $D_i=\{p_i,n_i\}$. The diagonal of $B$ vanishes since $p_i,n_i$ share two members of $H$. Consecutive rows of $B$ have dot product one, other distinct rows two, and likewise for columns. Enumerating all weight-four rows with these conditions gives eight matrices, forming four transpose pairs. Transposition simply exchanges the shores at fixed $H$.
* **Pure pairs.** By sign exchange take the even blocks positive. The two members of a block have disjoint opposite neighbourhoods. Each $2\times2$ crossing block is a permutation matrix, encoded by a sign. Distinct positive pairs have sign rows agreeing in exactly two places. Swapping within the pairs normalizes the first row and column to positive. Each remaining row has exactly one further positive, in different positions. All six permutations are retained. This is the four-cube case.

Each $h$ has four zero neighbours. The eleven sets $X_z=N(z)\cap H$ are independent subsets of the conflict octagon of sizes $2+d_Z(z)$. There are 20, 16 and 2 available words of sizes 2, 3 and 4. Words of size at least three cannot repeat. If $t$ words have size four then the numbers of sizes 2 and 3 are $1+t$ and $10-2t$, since the total size is 32. Thus $0\le t\le2$. The zero graph has five edges and maximum degree two. It is a union of paths since a cycle would need at least three vertices of degree two.

[catalogue.py](catalogue.py) selects all such word multisets, requiring degree four at each $h$ and at most two joint appearances of any pair. Keep the lexicographic minimum under the sixteen dihedral maps. For each degree-two site choose its two leaves, then match the remaining leaves. Also try the path joining the two degree-two sites when both exist. Enforce all common-neighbour upper bounds on $H\cup Z$. To quotient by the stabilizer of the multiset it suffices to minimize the list of edge endpoints expressed as pairs of words. Every nonisolated word is unique. Repeated words belong to isolates. These are changes of labels before inserting the signed part.

| $t$ | Word multisets | Edge placements before the stabilizer |
|---:|---:|---:|
| 0 | 11 | 2,693 |
| 1 | 33 | 785 |
| 2 | 19 | 43 |

After the stabilizer step there are 2,433 placements. Their product with the ten signed choices covers every case. The 24,330 labelled inputs need not be pairwise inequivalent.

## Extension check

Run the [exact 35-site checker](../2026-12-20-rank-free-480/search.cpp) on the new inputs. The [proof of that checker](../2026-12-20-rank-free-480/README.md) uses only the displayed shore conditions and the prescribed 35-site adjacency. Every outside vertex has one contact per shore and one more contact in $Z$ than in $H$. In particular its initial contact set has size at least three and cannot occur twice. At each step one still deficient degree or common-neighbour count must be paid by a new vertex. Branch on every possible contact set paying it. Test both possible adjacencies of each remaining set to the added vertex, using the exact pair capacities and the positive semidefinite principal blocks of $3I-A+J/9$. All computations use integer arithmetic with checked divisions and bounds. Exhausting the array size or encountering an arithmetic failure aborts the run.

From this directory, with Python 3.10+ and a C++17 compiler supporting signed 128-bit integers, run

```sh
python3 -B verify.py
```

[verify.py](verify.py) compiles the sibling source, runs each of the ten families to completion, then compares the [transcript](summary.txt). Its columns are the family, input count, initial negative pivots, total initial masks, search nodes, maximum order, SHA-256 of the input and SHA-256 of the output. The hashes record the computation. The complete replay derives the rejection independently of the hashes.

Of the 24,330 inputs, 8,313 have a negative pivot already on the 35 vertices. Across the others there are 38,562,435 initial contact sets and 1,389,516 search nodes. The largest order reached is 44. No branch extends. As a separate check on the catalogue, the six cube families give the same 14,278 isomorphism classes as the earlier cube input generator, with the two shores together, $H$ and $Z$ as three colour classes. The mixed families starting with 86 and 106 likewise match the 4,866 remaining noncube inputs of the old conflict calculation. This isomorphism comparison is not needed by the proof.
