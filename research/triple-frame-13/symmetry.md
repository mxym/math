# The automorphism groups at order thirteen

This is the proof of Theorem 2 in [the main note](proof.md). Throughout, a frame automorphism is a permutation of the thirteen symbols applied simultaneously to the two indices and to the entries. Transposition of the array is excluded. We allow repeated triples in the upper bound.

Every row contains four triples, as does every column. In a fixed row of an automorphism of prime order $p$, a moving cell lies in a cycle of $p$ cells. If the cell is occupied then its triple contains no fixed symbol, since such a symbol would be repeated along that row.

## 1. Odd prime orders

Suppose first that $p=5,7$ or $11$. There is a fixed index. All four occupied cells in that row must be fixed since $p>4$. No invariant triple can contain a moving symbol when $p>3$. This contradicts coverage of all moving symbols.

Suppose $p=3$. There are $f=1,4,7$ or $10$ fixed points. For $f=1$, the only fixed cell in the fixed row is on the diagonal, so the number of occupied cells must be divisible by three. For $f=4$, a fixed row has just three off-diagonal fixed cells available. It must use one of them and a cycle of three moving cells. The fixed cell would have to contain all the other fixed points, including its own column label. This is impossible. For $f\ge7$, a cycle of three occupied cells in a fixed row would need nine moving symbols. Hence all four occupied cells are fixed. Each orbit of three moving symbols must then itself form a triple in every fixed row. That repeats a pair more than twice.

At $p=13$ the permutation is a single cycle. Label the points by residues modulo thirteen so that the permutation adds one. Row zero partitions the twelve nonzero residues into four unordered triples. The total number of partitions is
$$
                       \frac{12!}{4!(3!)^4}=15400.
$$
In any one of the six unordered difference classes $\{\pm d\}$, a pair and its translates run through the thirteen pairs of that class exactly once. Thus the twelve pairs of the starting row must use each class twice. Exactly 69 partitions pass this test.

If a triple $T$ of this row starts in column $c$, then $c\ne0$ and $c\notin T$. It contributes $T-c$ to column zero. For each of the 69 partitions the finite check in [verify.py](verify.py) tries distinct columns from the indicated sets, rejecting overlapping translates. There are zero completions. To enumerate each partition exactly once the recursion always forms the next triple by joining the least unused residue to an unordered pair of the remaining residues. The column search then places every triple in turn. These two steps exhaust all possibilities for a translation-invariant frame.

By Cauchy's theorem the automorphism group is a 2-group.

## 2. Fixed points of involutions

Let an involution have $f$ fixed points and $k$ transpositions, so $f+2k=13$. In a fixed row, each pair of occupied moving cells uses exactly three whole transpositions of symbols, with one member of each transposition in each cell. Indeed, the triples are disjoint and exchanged. Any remaining transposed pair of symbols must occur together in a fixed cell. A fixed cell containing moving symbols contains precisely one transposed pair and one fixed symbol.

Let $d$ be the number of pairs of occupied moving cells in all fixed rows. The number of occupied fixed cells containing moving symbols is $fk-3d$. This count is unchanged if we switch the roles of rows and columns, so the corresponding number of pairs of moving cells in fixed columns is also $d$. We obtain two inequalities.
$$
               fk-3d\le 2k,\qquad fk+9d\le 2\binom{2k}{2}.
$$
For the first, each transposed pair can occur at most twice. For the second, count occurrences of unordered pairs of moving symbols in the union of the fixed rows and fixed columns. The fixed cells account for $fk-3d$. The $4d$ occupied moving cells each account for three more.

* If $k=1$ or 2, there are too few moving symbols for any exchanged pair of triples, so $d=0$. This contradicts the first inequality.
* If $k=3$, then $f=7$ and $d\ge5$. The second inequality fails.
* If $k=4$, then $f=5$ and the inequalities force $d=4$, with equality in the second. Thus no cell with both indices moving can contain two moving symbols. Exactly $4f-2d=12$ occupied cells have both indices fixed. Consequently $52-(8f-12)=24$ occupied cells have both indices moving. Each contains at least one pair of fixed symbols, exceeding the available $2\binom52=20$ occurrences.
* If $k=5$, then $f=3$. Each fixed row has only two available fixed cells. It uses one exchanged pair of occupied cells, since two such pairs would require twelve moving symbols. The two occupied fixed cells must then contain the other two fixed labels separately, along with one transposed pair each. The same applies to each fixed column.

In the last case there are six occupied fixed cells. For a transposed pair of symbols the number of occurrences outside the fixed cells is even, as these occurrences are exchanged. Thus exactly three transposed pairs occur twice each in the fixed cells, leaving two transposed pairs $P,Q$ absent there. In every fixed row both $P$ and $Q$ must be covered by the exchanged pair of triples. Each of these triples uses one element of $P$ and one of $Q$. The same holds in every fixed column. The twelve resulting cells are distinct, yet the four pairs between $P$ and $Q$ can occur only eight times. This excludes $k=5$.

We conclude that every involution fixes exactly one point. A nontrivial 2-group acting on thirteen points fixes a point in common, because the sizes of its nonsingleton orbits are even. The stabilizer of every other point is trivial, since otherwise that stabilizer would contain an involution fixing two points. Thus the group order divides twelve. As it is a power of two, it is at most four.

## 3. Realizing all four groups

The full array in [the main note](proof.md) has group $C_2$. The following two examples have groups $C_4$ and $C_2\times C_2$. Each token gives a row and column followed by a dot and the triple in that cell. Develop the thirteen tokens under four permutations applied simultaneously to all five symbols. In both examples fix $C$.

For $C_4$ take the powers of $(0\,1\,2\,3)(4\,5\,6\,7)(8\,9\,A\,B)$.

~~~text
C0.148 0C.149 08.5BC 05.267 01.38A 83.24C 40.67A
87.16B 84.09A 46.19C 4A.58B 89.357 4B.023
~~~

For $C_2\times C_2$ use the group generated by
$(0\,1)(2\,3)(4\,5)(6\,7)(8\,9)(A\,B)$ and
$(0\,2)(1\,3)(4\,6)(5\,7)(8\,A)(9\,B)$.

~~~text
C0.148 0C.15A 06.29C 09.68B 01.347 41.68C 81.2AB
45.39B 84.359 49.57A 89.14C 4B.012 85.067
~~~

Finally the following 52 cells, with no development, give an example with trivial group.

~~~text
01.39A 08.157 09.6BC 0B.248
12.3AB 14.059 15.78C 1A.246
23.08B 25.16A 26.49C 2B.357
30.189 36.27B 37.5AC 38.046
43.679 46.58A 47.012 48.3BC
50.47A 51.08C 57.69B 59.123
61.45B 65.023 69.78A 6B.19C
72.568 74.2AC 75.49B 76.013
81.267 82.14C 8A.359 8C.0AB
93.25C 9A.18B 9B.06A 9C.347
A0.36C A4.17B A9.045 AC.289
B7.348 B8.29A BA.07C BC.156
C0.25B C2.079 C3.14A C4.368
~~~

The companion program reads all four examples directly from the two notes and checks the frame axioms and the absence of repeated triples. To compute each automorphism group it extends an injective partial assignment of images to symbols in order. When two symbols have images, the corresponding cell and its image must agree on whether they are occupied, in both index orders. For every complete permutation surviving this test, the program compares all triple images. This discards no automorphism. The group sizes obtained in the order of this section are 2, 4, 4 and 1, and the indicated generators act in the first three cases. This completes the classification. $\square$
