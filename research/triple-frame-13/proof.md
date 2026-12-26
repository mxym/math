# A simple triple frame of order thirteen

**Yongxian Zhang** · AI-assisted research draft · [中文摘要](README.md) · [Reproducible checks](verify.py)

**Theorem 1.** For an integer $v>1$, a $(1,2;3,v,1)$-frame exists if and only if
$$
                 v\equiv 1\pmod 3\quad\text{and}\quad v\ge 10.
$$
At order 13, the 52 triples can all be distinct.

**Theorem 2.** At order 13 the possible automorphism groups, acting simultaneously on the points, rows and columns, are the trivial group, $C_2$, $C_4$ and $C_2\times C_2$. All four occur on simple frames. This classification includes two small finite checks in [verify.py](verify.py) and [the symmetry proof](symmetry.md).

The construction below covers the sole possible exception in Theorem 6.3(ii) of R. Julian R. Abel, E. R. Lamken and Jinhua Wang, [*A few more Kirkman squares and doubly near resolvable BIBDs with block size 3*](https://doi.org/10.1016/j.disc.2007.04.001), *Discrete Mathematics* **308** (2008), 1102–1123. We use that theorem for the other positive cases. The array of order 13 can be checked by hand. Its proof does not rely on the search or on the finite checks for Theorem 2.

## 1. The condition and the small orders

Let $V$ be a set of $v$ points. A $(1,2;3,v,1)$-frame is a square array with rows and columns indexed by $V$. Each cell is empty or contains a three-element subset of $V$. We require all of the following.

* Every diagonal cell is empty.
* The triples in row $i$ partition $V\setminus\{i\}$, and so do the triples in column $i$.
* Every unordered pair of distinct points occurs in exactly two triples, counting occurrences in the array.

Equivalently, this is a $(1,2;3)$-frame of type $1^v$. Its rows and columns give two orthogonal near resolutions of a twofold triple system. The diagonal stipulation matters. In a general doubly near resolvable design the row and column omitting the same point may share a block.

It follows from a row that $3\mid(v-1)$. At $v=4$ the only triple in row $i$ would omit precisely $i$, so its column would be $i$, which is forbidden.

At $v=7$ each row has two triples, giving 14 occurrences altogether. Each point occurs six times. Fix one occurrence of a triple $B$, and let $n_j$ count the other occurrences whose intersection with $B$ has size $j$. Counting occurrences, point incidences and pair incidences gives
$$
 \sum_{j=0}^3 n_j=13,\qquad
 \sum_{j=0}^3 j n_j=15,\qquad
 \sum_{j=0}^3 \binom j2 n_j=3.
$$
Thus $n_0=1-n_3\le 1$. Yet the other triple in the row of $B$ and the other triple in its column give two distinct occurrences disjoint from $B$. This excludes 7.

## 2. The array

Use the thirteen symbols $0,1,\ldots,9,A,B,C$. A word denotes a set of symbols. Dashes denote an empty cell.

~~~text
    0   1   2   3   4   5   6   7   8   9   A   B   C
0   --- --- 157 --- 289 36B --- --- --- 4AC --- --- ---
1   --- --- --- 246 --- 078 --- --- --- --- 5BC --- 39A
2   357 --- --- --- --- --- 0AB 149 --- --- --- 68C ---
3   --- 046 --- --- --- --- --- 25A 79C --- --- --- 18B
4   --- 2BC --- 58A --- --- --- --- --- 013 679 --- ---
5   69B --- 38C --- --- --- --- --- --- --- 012 47A ---
6   --- 78A --- 09C --- --- --- --- 45B --- --- 123 ---
7   1AC --- 49B --- --- --- --- --- 023 568 --- --- ---
8   --- --- --- --- 3AB 14C --- --- --- --- --- 059 267
9   --- --- 06A 17B --- --- 25C --- --- --- 348 --- ---
A   --- --- --- --- --- --- 189 36C --- 27B --- --- 045
B   248 359 --- --- 07C --- --- --- 16A --- --- --- ---
C   --- --- --- --- 156 29A 347 08B --- --- --- --- ---
~~~

The diagonal is empty. Each row and column contains the twelve symbols other than its own label, once each. For example, the triples in row 0 are $157,289,36B,4AC$ and those in column 0 are $357,69B,1AC,248$. For a shorter check, set
$$
 g=(0\,1\,2\,3)(4\,5\,6\,7)(8\,9\,A\,B),\qquad g(C)=C.
$$
Applying $g^2$ simultaneously to rows, columns and symbols preserves the array. Thus it suffices to check rows and columns with labels $0,1,4,5,8,9,C$.

## 3. Checking the pairs

The set of triples has more symmetry than the positioned array. It is the disjoint union of the thirteen length-four orbits under $g$ represented in the first column below. The other columns record the three pair orbits inside each representative triple. We denote each pair orbit by its lexicographically first member.

~~~text
012   01 01 02
045   04 05 45
046   04 06 46
059   05 09 48
06A   06 0A 48
078   07 08 49
07C   07 0C 4C
08B   08 0B 89
09C   09 0C 8C
0AB   0A 0B 89
45B   45 4A 4B
49B   49 4B 8A
4AC   4A 4C 8C
~~~

There are three orbits of length two on pairs, represented by $02,46,8A$. Their labels occur once each in the last three columns. The eighteen remaining pair orbits have length four and their labels occur twice each. Developing a seed pair by the four powers of $g$ puts it on each member of its orbit $4/|\mathrm{orbit}|$ times. Consequently each of the 78 pairs occurs twice. This verifies the simple frame of order 13. Together with the small-order argument and the cited existence theorem, this proves the theorem. $\square$

## 4. How the construction was found

First we searched for a set of triples invariant under $g$. Each candidate triple orbit contributes a vector of incidences on pair orbits. Selecting orbits whose contributions give multiplicity two leaves a twofold triple system. For each point $i$ we then listed the four-block partitions omitting $i$. We chose one partition for each row to cover the triple set exactly once. Finally we chose a second such cover for the columns, forbidding a common triple at equal indices and allowing at most one common triple at unequal indices. Each block then has a unique cell. This separates the symmetry of the block set from that of its two resolutions.

## 5. Scope and sources

Lamken's [1994 paper](https://doi.org/10.1002/jcd.3180020606) treated doubly near resolvable designs with block size three. Abel, Lamken and Wang's 2008 paper distinguishes the existence of such designs in Theorem 6.3(i) from the empty-diagonal frame requirement in part (ii). The latter is the question addressed here. The general subject of frames with groups of arbitrary sizes is also studied by Dong and Wang in [*Frames and Doubly Resolvable Group Divisible Designs with Block Size Three and Index Two*](https://doi.org/10.1007/s00373-023-02681-5) (2023). We checked the abstract and the [zbMATH review](https://zbmath.org/7761977) of that work, but could not verify its complete list of parameter exceptions. The theorem above follows directly from the 2008 theorem and the displayed array, independently of any later results. No claim of priority is made.

This AI-assisted research draft has not been independently peer reviewed or formally verified.
