# Nine triangular graphs on 28 points and small multiplicities on 21 points

**Yongxian Zhang** · AI-assisted research draft · [Chinese summary](README.md) · [Independent finite check](verify.py)

The graphs in this note are undirected. A decomposition of $mK_N$ into copies of a simple spanning graph requires every unordered vertex pair to occur in exactly $m$ copies, counted with multiplicity. The triangular graph $T(v)$ is the line graph of $K_v$. Its vertices are the two-element subsets of $v$ symbols. Two distinct vertices are adjacent exactly when their labels intersect. Put $N=\binom v2$ and let $M(T(v))$ consist of the positive integers $m$ allowing such a decomposition.

Cioabă and Cameron study this spectrum problem in [*A Graph Partition Problem*](https://doi.org/10.4169/amer.math.monthly.122.10.972). See [§6 of the preprint](https://arxiv.org/pdf/1408.0371#page=12) for triangular graphs. They give the spectrum for $T(6)$, exclude multiplicities 1 and 2 for $T(7)$, and give an example at multiplicity 1440 for $T(7)$. Their general conjecture in this section concerns the eventual modulus. The distinction matters at small multiplicities. Integer linear combinations of relabelled matrices, studied for instance by [del Valle and Dukes](https://arxiv.org/abs/2201.00897), allow negative coefficients. Below every displayed copy has coefficient one.

## 1. Statements

**Theorem 1.** Nine distinct copies of $T(8)$ decompose $4K_{28}$. Consequently
$$
                        M(T(8))=4\mathbb Z_{>0}.
$$

**Theorem 2.** For $T(7)$,
$$
 \{4,5,6,\ldots\}\ \subseteq\ M(T(7))\ \subseteq\ \{3,4,5,\ldots\}.
$$
Thus the only outstanding multiplicity here is 3. Any decomposition at 3 would have automorphism group of odd order.

These are statements about the two specified graphs. We make no claim of priority or independent peer review.

Each copy is $2(v-2)$-regular. Thus the required number of copies is
$$
         \frac{m(N-1)}{2(v-2)}=\frac{m(v+1)}4 .
$$
For $v=8$ this forces $4\mid m$, and repeating the construction for 4 suffices. For $v=7$ the number of copies is $2m$. It suffices for the lower inclusion to construct the four consecutive multiplicities $4,5,6,7$, since one can always add a decomposition at 4.

## 2. A construction using translation modulo seven

Use symbols $0,1,\ldots,6$ as residues modulo seven. For $v=8$ use a further symbol $7$ fixed by the residue operations. The common vertex set consists of pairs $(h,i)$ with $i\in\mathbb Z/7$ and $h=0,1,2$, also allowing $h=3$ for $v=8$. A copy is specified by a bijection from these points to the unordered pairs of symbols.

An invariant copy with parameters $a,b$ labels a point for $h=0,1,2$ by
$$
          \{ai+b2^h,\ ai+(b+1)2^h\}.
$$
When $v=8$, a third parameter $d$ labels $(3,i)$ by $\{di,7\}$. All $a$ and $d$ used are nonzero. This gives a bijection since the three differences $1,2,4$ represent all nonzero residues up to sign. A parameter string such as 313 means $a=3,b=1,d=3$.

Next take one seed labelling $F$. A two-digit string denotes its two symbols. The seven entries for row zero occur in order $i=0,\ldots,6$. Fill the next two rows by
$$
                   F(h,2^h i)=2^h F(0,i),\qquad h=1,2,
$$
acting on both symbols and keeping symbol 7 fixed. For $v=8$ use the additional row
$$
             (F(3,i))_{i=0}^6=(07,12,24,56,14,36,35)
$$
where the strings in this tuple stand for pairs. The seven translated copies use the labels $F(h,i+t)$ as $t$ runs through the seven residues.

| $v$ | $m$ | Parameters of invariant copies | Seed labels in row zero |
|---|---|---|---|
| 8 | 4 | `101 313` | `04 46 27 26 05 25 67` |
| 7 | 4 | `66` | `13 35 34 02 23 06 24` |
| 7 | 5 | `66 61 56` | `45 03 12 34 23 35 04` |
| 7 | 6 | `66 61 60 54 43` | `02 34 35 26 03 12 23` |
| 7 | 7 | `66 62 60 56 51 50 40` | `45 56 14 05 02 15 25` |

For $v=7$ the seven pairs in row zero of each seed are representatives of the seven orbits of pairs under doubling. For $v=8$ they represent seven of the nine orbits of length three. Row three uses the remaining two orbits and the fixed pair 07. These assertions can be checked by doubling each listed pair twice.

## 3. Pair counts

A simultaneous translation of all second coordinates preserves every invariant copy and permutes the seven translated copies. Also use the permutation
$$
 (h,i)\longmapsto (h+1\bmod 3,2i)\quad(h<3),\qquad
 (3,i)\longmapsto (3,2i).
$$
In each invariant labelling this just doubles the finite symbols. In the translated family it changes the parameter by a factor of two and doubles finite symbols. Thus it preserves each family's pair counts. For row three the identity $F(3,2i)=2F(3,i)$ follows directly from the seven entries.

It follows that the following pairs suffice, in the order displayed.

1. $(0,0)$ with $(0,j)$ for $j=1,2,3$.
2. $(0,0)$ with $(1,j)$ for $j=0,\ldots,6$.
3. For $v=8$ also $(0,0)$ with $(3,j)$ for $j=0,\ldots,6$, then $(3,0)$ with $(3,1)$.

Indeed the first three rows are cycled among themselves and every pair of different rows among them can be put in order $0,1$. Within row three doubling and changing sign run through every nonzero difference.

The next table gives one digit per representative. In the first count column add one for each invariant labelling with intersecting labels at the pair. For a pair $((h,0),(k,j))$ the last column uses
$$
                  \sum_{t=0}^6 [F(h,t)\cap F(k,j+t)\ne\varnothing].
$$

| $v$ | $m$ | Invariant count | Translated count |
|---|---|---|---|
| 8 | 4 | `110211011211010102` | `334233433233434342` |
| 7 | 4 | `1001100011` | `3443344433` |
| 7 | 5 | `2013212112` | `3542343443` |
| 7 | 6 | `3113433124` | `3553233542` |
| 7 | 7 | `3136534433` | `4641243344` |

For instance, in the first row of this table the first representative is adjacent in the copy 101 and nonadjacent in 313. In the seed, the cyclically consecutive intersecting pairs of labels in row zero are $(04,46),(27,26),(05,25)$, giving the count three. In every row the two counts add entry by entry to $m$. This proves Theorem 1 and the lower inclusion of Theorem 2. The accompanying [checker](verify.py) verifies bijectivity, distinctness within each displayed construction and the literal count at all 378 or 210 pairs before checking the shorter table.

## 4. The remaining case on 21 points

For a copy of $T(7)$ let $B$ be its $21\times7$ edge versus symbol incidence matrix, with ones at the two symbols of each label. Thus $BB^T$ is the adjacency matrix plus $2I$ and $B^TB=5I+J$ where $J$ is all ones. On the 20-dimensional space orthogonal to the constants, $BB^T$ is five times an orthogonal projection of rank six. At multiplicity $m$ the $2m$ copies satisfy
$$
                  \sum_j B_jB_j^T=3mI+mJ.
$$
For $m=1$ the restricted ranks sum to only 12. At $m=2$, removing one summand leaves a positive definite matrix on the 20-dimensional space, but the remaining three ranks sum to 18. This recovers the two known exclusions. At $m=3$ repeated copies are impossible because two equal summands would already give eigenvalue 10 on their common range in that space, exceeding 9.

We next prove the automorphism restriction. An automorphism permutes the 21 points and preserves the collection of six copies, allowing it to permute them. Suppose it has order two. At least one copy is fixed, since otherwise a transposed point pair would occur in an even number of copies. The number of fixed copies is even.

On any fixed copy the involution comes from an involution of its seven symbols. Indeed the six-point cliques are exactly the seven stars. A pairwise intersecting family of edges without a common endpoint has at most three members, and each point is the intersection of two stars. If the involution of the symbols has $r=1,2,3$ transpositions, the number of fixed points is respectively $11,5,3$, counting symbol pairs fixed as sets. Hence $r$ is common to all fixed copies.

* For 11 fixed points, the total number of edges to cover on them, with multiplicities, is $3\binom{11}{2}$, odd. In each fixed copy they induce $T(5)$ and an isolated vertex, giving 30 edges. Swapped copies contribute an even total.
* For three fixed points, each fixed copy induces an independent triple on them. Each of the three pairs would receive an even count.
* For five fixed points, each fixed copy induces a triangle and two isolates. Every pair of fixed points must be covered an odd number of times by the fixed copies. Two fixed copies contribute too few edges. Six fixed copies contribute only 18 out of 30 and leave no other copies. With four fixed copies their 12 edges must cover a single pair three times and all remaining nine pairs once. Each of the two swapped copies would therefore induce $K_5$ less one edge. This cannot occur in $T(7)$. Four mutually adjacent points belong to a star, and a point outside the star meets at most two of them, whereas a further point of the star meets all four.

These contradictions exclude involutions. By the elementary pairing of nonidentity elements with their inverses the group has odd order. This necessary condition leaves the existence question at multiplicity 3 unresolved.
