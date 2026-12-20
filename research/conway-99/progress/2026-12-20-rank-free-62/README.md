# No norm-16 support with deficiency cycles of lengths six and two

Zhang, Yongxian · 20 December 2026

**Theorem.** No SRG$(99,14,1,2)$ contains disjoint independent eight-sets $P,N$ inducing a 4-regular bipartite graph whose deficiency multigraph on $P$ is $C_6$ and a doubled edge. Equivalently this excludes the $6+2$ deck of integral $-4$-eigenvectors of squared norm 16.

This is a computer-assisted exclusion at every rank. With [the four-double exclusion](../2026-12-20-rank-free-conflict-forest/README.md) and [the $4+2+2$ exclusion](../2026-12-20-rank-free-422/README.md), only $4+4$ and $8$ remain at this stage. There is no assumption of an automorphism or even of the existence of a norm-16 field.

The external point of comparison is Form 1 in §7.5 of [the public rank-36 manuscript coordinated by Ralph Beckmann, v1.0.1](https://github.com/ibenarb/conway99-research/blob/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/rank36.pdf). The census is regenerated from one matrix. The extension test here is independent of the proposed rank-36 proof.

## Covering the inputs

Two positive sites have deficiency $2-c$ if they have $c$ common neighbours in $N$. By the [classification](../../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md), up to row and column permutations the eight columns of the bipartite adjacency in this case are the masks
$$
85,\ 90,\ 102,\ 105,\ 141,\ 147,\ 170,\ 180 .
$$
Each exterior site sees equal numbers in the two shores, called its height. Let $H,Y,Z$ denote heights $2,1,0$, with sizes $8,64,11$. By [independence of $H$](../2026-12-20-independent-height-two/README.md), $H$ has no edge and $Z$ has five. Each $i\in H$ has four neighbours in $Z$ and each $z\in Z$ satisfies $d_Z(z)=d_H(z)-2$.

Use exactly the construction in [§1 of the $4+2+2$ calculation](../2026-12-20-rank-free-422/README.md#1-covering-all-the-35-site-graphs), changing the initial matrix. In [supports.py](supports.py) match the deficiency edges on the two shores including multiplicities. Each matched pair of edges is the set of four signed contacts of a site in $H$. Test the common-neighbour bounds and reduce by all twelve relabellings of the signed graph including shore exchange. This gives 82 families. Each family carries its own induced action on the eight sites of $H$.

[The same generator](../2026-12-20-rank-free-422/gen.hpp) constructs the incidence with $Z$ modulo column order and that action, then inserts every possible graph on $Z$ with the prescribed degrees and pair bounds. Every true graph has a representative in this enumeration. Different representatives may still be isomorphic.

## An extension test in two stages

Use [the 35-site proof](../2026-12-20-rank-free-480/README.md) with the [batched initial test](../2026-12-20-rank-free-422/README.md#2-a-necessary-extension-search). For every missing vertex the neighbours on the 35 sites are one site of each sign, $r$ in $H$ and $r+1$ in $Z$, with $0\le r\le5$. All such masks in a completion are distinct. The residual degree and pair matrix on a current adjacency $L$ is $12I+2J-L-L^2$, and every induced submatrix of $3I-A+J/9$ must be positive semidefinite.

In [fast.cpp](fast.cpp) we first generate only masks with $r\ge2$. For an unmet pair of distinct sites of $H$, **every** possible new common neighbour is represented in this shorter list. In [focus.hpp](focus.hpp), `special` chooses a pair with few choices, branches over its possible suppliers and retains all admissible adjacencies of each other candidate to that supplier. It applies the same common-neighbour bounds and two-vector Gram test as the full search. At every step the outstanding need at $i,j\in H$ is $2-|N_L(i)\cap N_L(j)|$ by independence of $H$.

A completion always gives a path in this search until all such pairs are supplied. A shortage of candidates in every branch proves impossibility. Satisfying these pairs, or reaching the threshold of 1,500 visits, sends the **original graph** to a fresh unrestricted extension test, with all six values of $r$ and all residual requirements. The threshold can never discard a graph. At audit positions a graph passing the initial Gram screen also receives the unrestricted test even if the short test rejects it.

Exact division is accelerated by guessing a quotient in unsigned arithmetic and checking the range and equality $qd=n$ by signed 128-bit multiplication. The `--simple` alternative uses ordinary checked division. Every arithmetic, order or capacity guard aborts on failure. A normal exit requires the search to close.

## Results

| Quantity | Count |
|---|---:|
| Incidence tables before the stabilizer | 13,132,179 |
| Tables kept | 9,112,728 |
| Labelled 35-site graphs | 482,672,259 |
| Initial Gram rejections | 384,568,295 |
| Entering the short test | 98,103,964 |
| Masks in the short test | 4,818,294,586 |
| Short-test visits | 814,496,692 |
| Sent on by the short test | 1,185,212 |
| Unrestricted initial masks, including audits | 2,559,315,395 |
| Unrestricted search visits, including audits | 221,317,751 |
| Largest order in the unrestricted test | 47 |
| Surviving graphs | **0** |

At positions $1+65536j$ in each family, 7,408 times in total, the program checks the initial result against successive bordering. On passing graphs it compares the scaled inverses, all initial masks with their lengths, and the unrestricted search counts and largest order. These comparisons check the implementation. Coverage uses every graph in every family.

## Replay

Run `python3 -B verify.py --jobs 2` with Python 3.10+ and a C++17 compiler with 128-bit integers. The replay is substantial. Each family can also be processed individually.

~~~sh
python3 -B supports.py > signed
c++ -O3 -std=c++17 -I ../2026-12-20-rank-free-422 fast.cpp -o check
./check 0 < signed > 0.log 2> 0.info
~~~

[verify.py](verify.py) checks [the signed input digest](signed.sha256), [summary.txt](summary.txt) and [digests.txt](digests.txt). The latter gives the index, number of blocks, maximum unrestricted order and SHA-256 of the complete block log per family. `--input DIR` checks existing logs and summaries for indices 0 through 81. It does not launch any extension searches.

A summary row contains the index, tables, tables kept, graphs, initial rejections, initial passes, unrestricted mask count and visits, comparisons, short mask count, short visits and short passes. A log row contains the index, cumulative graph count, block rejections, passes, unrestricted masks, visits, largest unrestricted order, cumulative comparisons, short masks, visits and passes. Blocks contain 65,536 graphs except for the final remainder.
