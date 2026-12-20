# The norm-16 deficiency deck 4+2+2 is impossible at every rank

Zhang, Yongxian · 20 December 2026

**Theorem.** In an SRG$(99,14,1,2)$ no integral $-4$-eigenvector of squared norm 16 has shore deficiency components of orders $4,2,2$.

This computer-assisted exclusion uses no hypothesis about symmetries, ranks over finite fields or the absence of other short vectors. With the [four-double exclusion](../2026-12-20-rank-free-conflict-forest/README.md), the only decks left by these two results are $8$, $6+2$ and $4+4$. This does not rule out all norm-16 vectors or settle the graph problem.

The starting point was Form 3 in §§7.5–7.6 of the [public rank-36 project, version 1.0.1](https://github.com/ibenarb/conway99-research/blob/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/rank36.pdf), coordinated by Ralph Beckmann. We generate the inputs here from the signed incidence matrix, then use a different terminal test. Neither archived search data nor the claimed rank-36 conclusion is needed.

## 1. Covering all the 35-site graphs

Use the [height and deficiency theorem](../../unpublished-neighbor-sieve/n16-zero-star-forest.md). The two independent shores $P,N$ have order eight and a 4-regular bipartite adjacency. An exterior site has the same number of contacts on both shores, called its height. Let $H,Y,Z$ be the sites of heights $2,1,0$, of sizes $8,64,11$ respectively. On each shore put $2-c$ deficiency edges between two distinct sites having $c$ common neighbours in the opposite shore. These missing common neighbours are exactly the sites of $H$ contacting both. By the [signed classification](../../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md), the assumed deck has just one signed adjacency, with $P$-masks of the $N$ sites
$$
                 86,\ 89,\ 101,\ 106,\ 149,\ 154,\ 163,\ 172.
$$
By the [no-edge lemma for this deck](../../unpublished-neighbor-sieve/shared-norm-18/n16-422-no-edge.md), $H$ is independent. Each of its vertices sees four members of $Z$, and $d_Z(z)=d_H(z)-2$ lies between zero and three for each $z\in Z$. In particular $Z$ spans five edges.

[supports.py](supports.py) pairs the eight deficiency edges on one shore with those on the other in all possible ways. Each resulting four-site word of $H$ selects a $2\times2$ partial matching in the signed adjacency. Indeed any selected site already adjacent to the word may share at most one neighbour with it. Two words have at most two common contacts. A cross-shore pair $p,n$ occurs in at most $2-[p\sim n]$ words. Take representatives under the 32 literal relabellings of the signed graph including shore exchange. The code enumerates all permutations of the first shore and checks how the eight distinct columns must transform. This leaves **22** families. Exchanging the shores is allowed since either orientation of the field suffices.

In [gen.hpp](gen.hpp), let $C_i$ be the set of four $Z$ contacts of word $i$ and let $X_z=\{i:z\in C_i\}$. Choose successive rows $C_i$ among the $\binom{11}{4}$ possibilities.

* Within groups of still indistinguishable columns put ones first. Any table can be column-sorted this way. Two rows have intersection at most two minus the intersection of their signed words. Any pair of columns occurs together at most twice.
* Enforce $2\le |X_z|\le5$. Check that the remaining rows can supply all deficits to two, in total and in each column.
* Compare the sorted multiset of $X_z$ with its images under the stabilizer of the words induced by signed relabellings. Keep a minimum. This uses only changes of labels of the partial graph.
* Enumerate every simple graph of degrees $|X_z|-2$ on the labelled columns. Take the first unfinished vertex and choose its remaining neighbours in increasing order. For distinct $z,w$ enforce
$$
 |X_z\cap X_w|+|N_Z(z)\cap N_Z(w)|+[z\sim w]\le2.
$$
Also require $|C_i\cap N_Z(z)|+[i\in X_z]\le2$.

This produces **573,634** tables before the stabilizer test, **314,870** after it, and **17,840,012** labelled 35-site graphs after adding the edges. There is no assumption that all final graphs are inequivalent.

## 2. A necessary extension search

We use [the 35-site extension argument, §§1–3](../2026-12-20-rank-free-480/README.md). It applies separately to every graph here. Each missing site has one contact in $P$, one in $N$, $r$ in $H$ and $r+1$ in $Z$, with $0\le r\le5$. Each contact mask has at least three sites, so two missing vertices cannot use the same mask. For the current induced adjacency $L$, missing degrees and common-neighbour counts are
$$
                 D=12I+2J-L-L^2.
$$
A mask uses one unit of demand at every pair of its sites, including repeated pairs, and meets each closed neighbourhood at most twice. The matrix $M=3I-A+J/9$ of the full graph must be positive semidefinite by $A^2=12I-A+2J$.

At order 35, [run.cpp](run.cpp) implements the following two shortcuts to the cited algorithm.

**Gram calculation.** Factor the first 24 sites once per family. For the selected positive definite principal block $K$ use $d_0=9\det K$ and $B_0=d_0K^{-1}$, padded by zeros at skipped sites. Write $V$ for the columns of $M$ from these sites to $Z$ and $U=B_0V$. These data depend on each $X_z$ separately. Initialize
$$
       b=V^\top U-d_0M[Z],\qquad d=d_0.
$$
At pivot $k$ put $a=-b_{kk}$. A negative $a$ is impossible. At zero, an unprocessed nonzero off-diagonal in that row is impossible, and otherwise we fall back to successive bordering. At a positive pivot make the simultaneous changes
$$
 b'_{ij}=(a b_{ij}+b_{ik}b_{kj})/d\quad(i,j\ne k),\qquad
 b'_{ik}=-b_{ik}\ (i\ne k),\qquad b'_{kk}=d,\qquad d'=a,
$$
keeping symmetry. This is block inversion by one coordinate. Before each pivot the processed block is its inverse scaled by $d$, the unprocessed block is minus its scaled Schur complement, and the rectangular block is the scaled product of that inverse with the original cross block. Thus at the end $b$ is the scaled inverse of the initial Schur complement. The padded inverse of the enlarged block, scaled by the final $d$, is
$$
 B=\begin{pmatrix}
 (dB_0-C^\top U^\top)/d_0&C^\top\\
 C&b
 \end{pmatrix},\qquad C=-bU^\top/d_0.
$$

**Batched masks.** Choose contacts on $H$ and $Z$ in increasing order within each group. A set of 64 bits records the possible pairs $p,n$. The initial bits test the pairs among $p,n$ and the chosen $H$ sites against existing contacts in the first 24 sites, as well as closed neighbourhoods of signed sites. The $H,H$, $H,Z$ and $Z,Z$ tests use the full 35-site graph. A selected $z$ removes choices whose signed site already has two common $H$ contacts with $z$. Count closed-neighbourhood hits on $H\cup Z$ by the unsigned contacts. Reject three hits. At a twice-hit $H$ site neither signed contact may be adjacent, and at a once-hit site at most one may be adjacent. Sites of $Z$ see no signed site. Every partial rejection is monotone under adding contacts.

For a mask $m$ put $s=B\mathbf1/9$. Its scaled residual length from the cited bordering argument is
$$
 3d+(d-\mathbf1^\top s)/9+
 \sum_{i\in m}(2s_i-B_{ii})-2\sum_{\{i,j\}\subset m}B_{ij}.
$$
Keep nonnegative lengths. The arithmetic checks exact divisions and uses the bounds of the cited implementation. The extra products for the block inverse sum at most twelve products of entries bounded by $2^{50}$ or projected entries bounded by $21\cdot2^{50}$, well within signed 128 bits.

From here the unchanged [extension search](../2026-12-20-rank-free-480/search.cpp) chooses a positive demand with few available masks, branches over every way to supply a vertex for it, and allows both adjacency values to that vertex for each other surviving proposal. The pair tests and two-vector Gram test are necessary. A real completion survives along at least one branch. A failed arithmetic or storage guard aborts the program.

## 3. Results and reproducibility

| Quantity | Count |
|---|---:|
| Graphs failing the initial Gram calculation | 11,584,602 |
| Graphs entering the extension search | 6,255,410 |
| Initial masks entering that search | 9,467,248,794 |
| Recursive calls including roots | 77,910,619 |
| Largest order reached | 45 |
| Surviving graphs | **0** |

At positions $1+4096j$ within each family, a total of **4,364** comparisons use the original successive bordering and mask generation. When the initial calculation succeeds, the program checks the scale, padded inverse, all sorted masks and lengths, number of search calls and largest order. The comparisons check the implementation and play no role in the coverage argument.

Use Python 3.10 or later and a C++17 compiler with 128-bit integers. Run from this directory.

```sh
python3 -B verify.py --jobs 4
```

[verify.py](verify.py) checks the source digest of the earlier extension code, compiles the new driver, regenerates the signed input and checks both transcripts. The full replay is CPU-intensive. The optional `--receipts` checks accounting alone. The `--input DIR` mode takes saved pairs of standard output (`*.log`) and standard error (`*.info`) from successful jobs.

[summary.txt](summary.txt) records family, tables, kept tables, graphs, initial rejections, searches, masks, calls and comparisons. [blocks.txt](blocks.txt) records family, cumulative graph index, block rejections, searches, masks, calls, largest order, and cumulative comparison count. Blocks end every 16,384 graphs and at the end of each family.
