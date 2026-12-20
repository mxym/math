# An inner product of eight forces three matched cubes

Zhang, Yongxian · 20 December 2026

**Theorem.** Let $f,g$ be integral $-4$-eigenvectors of squared norm 16 in an SRG$(99,14,1,2)$. If their inner product is eight, their common support and the two private supports are three disjoint induced 3-cubes. Give the common part its field signs and each private part the negatives of its field signs. All links between the cubes are sign-preserving perfect matchings. Conversely, three such cubes yield a pair with inner product eight.

The new step is a counting proof of the lower bound **eleven internal edges**. It uses just two quadratic identities and parity. The [eleven-edge exclusion](../2026-12-20-eleven-edge-overlap/README.md) then gives the theorem. No symmetry or rank hypothesis is used.

## Contact counts and parity

Use the [three-part reduction](../2026-12-20-eleven-edge-overlap/README.md#1-three-eight-site-parts). In brief, $f,g,f-g$ are all unit-entry fields on two independent shores of size eight with crossing degree four. The common support has four sites of each sign. Write $f=z_0-z_1$ and $g=z_0-z_2$ for the signed indicators just described. Each $z_i$ is zero off its own eight-site part. All three parts have the same number $e$ of internal edges.

Let $U$ be the union of the 24 sites. For $x\in U$ with degree $d_x$ inside its own part put $t_x=4-d_x$. This is its degree into **each** other part, since every two parts together induce degree four. All these cross contacts have its own sign. Set
$$
 s=\sum_{x\in U}t_x=3(32-2e),\qquad q=\sum_{x\in U}t_x^2.
$$
The degree inside $U$ is $4+t_x$.

Write $k_y=|N(y)\cap U|$ for every vertex, and $h=(A+4I)z_i$, which is independent of $i$. On $U$ the absolute value of $h$ is $t_x$. Since $A^2=12I-A+2J$ and $z_i$ has sum zero,
$$
 \|h\|^2=7z_i^\top(A+4I)z_i=7(32-2e)=7s/3 .
$$
Hence $\sum_{y\notin U}h_y^2=7s/3-q$. For $y\notin U$ the signed contact sum to each of the three parts equals $h_y$, so $k_y\equiv3h_y\equiv h_y\pmod 2$.

On all 99 sites we have $\sum_y k_y=14\cdot24$ and
$$
 \sum_y k_y^2=12\cdot24+2\cdot24^2-\sum_{x\in U}(4+t_x).
$$
Subtract the contributions on $U$ to get
$$
 \sum_{y\notin U} k_y=240-s,\qquad
 \sum_{y\notin U} k_y^2=960-9s-q .
$$

Now $(k_y-2)(k_y-4)+h_y^2\ge0$ on the 75 exterior sites. The only integer that makes the product negative is three, and then $h_y$ is odd. Summing,
$$
 0\le 120-\tfrac23 s-2q .
$$
For integer $t$ the inequality $(t-1)(t-2)\ge0$ gives $q\ge3s-48$. Thus $0\le216-20s/3$, or $s\le32.4$. As $s=96-6e$ this forces $e\ge11$.

## Equality and the overlap count

Eleven edges are impossible by the [18-template check](../2026-12-20-eleven-edge-overlap/README.md#3-testing-the-exterior-adjacencies). A degree-four vertex in a part would limit each of the other three rows on its shore to at most two contacts by the common-neighbour bound, giving at most ten edges. Therefore $e=12$ and every internal degree is three, on both shores. Each part is $K_{4,4}$ minus a matching and every $t_x$ is one. This proves the forward statement.

Conversely, if three such signed cubes are given, two-cube differences have Rayleigh quotient $-4$, the least eigenvalue. They are norm-16 fields and any two differences with the same first cube and different second cubes have dot product eight.

Write $H_j$ for the number of oriented cube shadows represented by exactly $j$ cubes, as in [the rooted count](../2026-12-20-eleven-edge-overlap/README.md#4-two-good-fields-force-three-matched-cubes). Since [four matched cubes are impossible](../2026-12-20-no-four-matched-cubes/README.md), the number of **ordered** field pairs with dot product eight is exactly $6H_3$. Indeed the first cube is recovered as the common part, then each private part is recovered in order. Each shadow triple gives all six orders.

In particular, a given oriented field has at most two partners with dot product eight for each [matched partition](../../unpublished-neighbor-sieve/shared-norm-18/n16-matched-partitions.md) of its support. Choose which half is common, after which the third cube is unique if present. This gives at most two partners on decks $8,6+2$ and at most four on deck $4+4$.

## Optional independent check at ten edges

[verify.py](verify.py) is a second check of the boundary case $e=10$. The inequality above already excludes this case. The program enumerates all $4\times4$ internal matrices with ten ones, minimum degree two and the pair bounds. The degree floor follows from $t_x\le2$ by viewing $x$ as exterior to the other two parts. Vertices of internal degree two lie in the height-two set of the opposite field, which [spans at most one edge](../../unpublished-neighbor-sieve/n16-zero-star-forest.md). Of six shapes up to independent row and column permutations, two pass. The program runs through every link matrix with margins $4-d_x$, putting the parts in type order. There are 4,112 labelled results after all pair tests. None admits the required exterior contact multiset in the earlier checker.

Run `python3 -B verify.py` with Python 3.10 or later and a C++17 compiler with 128-bit integers. To check the computational input to the main theorem, run the [eleven-edge replay](../2026-12-20-eleven-edge-overlap/verify.py) instead.
