# The eight common sites of two norm-16 fields cannot span eleven edges

Zhang, Yongxian · 20 December 2026

**Theorem.** Suppose $f,g$ are integral $-4$-eigenvectors of squared norm 16 in an SRG$(99,14,1,2)$ with $\langle f,g\rangle=8$. Their common support has eight sites. It spans either at most ten edges or an induced 3-cube. In particular **eleven edges are impossible**.

No rank, symmetry, short-vector exclusions or assumed lists of signed supports enter this theorem. The finite check uses only 18 induced graphs, the contact equations on the other 75 sites and necessary individual neighbourhood tests.

## 1. Three eight-site parts

The vector $f-g$ also has squared norm 16. By [the height and support theorem](../../unpublished-neighbor-sieve/n16-zero-star-forest.md), each of the three fields has two independent shores of eight unit entries inducing a 4-regular bipartite graph. Thus there are no opposite-sign overlaps. The common sites are eight in number and split four of each sign by [the overlap bound](../../unpublished-neighbor-sieve/norm16-packing.md#a-bound-on-the-overlap-of-two-norm-sixteen-vectors).

Write $z_0$ for the common part and $z_1,z_2$ for the **negatives** of the two private parts, all extended by zero. Each $z_i$ has four entries of each sign. Every difference $z_i-z_j$ is one of the three fields up to sign, so
* edges within a part join opposite signs, and edges between parts join equal signs,
* each vertex has degree four in its union with either other part,
* $(A+4I)z_i$ is independent of $i$.

If a part has $e$ internal edges, its positive sites send $16-e$ edges to the positives of either other part. Counting back shows that all three parts have the same $e$. No part can have more than 12 edges. A row or column of weight four in its internal $4\times4$ incidence forces the other three parallel rows or columns to have weight at most two each. Thus if $e=12$ all degrees are three and the part is the complement of a matching in $K_{4,4}$, a 3-cube.

Suppose $e=11$. The degrees on each shore are $2,3,3,3$. The two degree-two vertices cannot be adjacent. Otherwise the two degree-three rows missing the degree-two column coincide, giving three common neighbours. In the complement inside $K_{4,4}$ the degrees are now $2,1,1,1$ on each side, with the two degree-two vertices joined. This determines the part up to labels. In the checker its four rows have the following sets of column numbers, starting from zero.
$$
          \{1,2\},\quad\{0,1,3\},\quad\{0,2,3\},\quad\{1,2,3\}.
$$

For each pair of parts the positive and negative links are independent $4\times4$ binary matrices of margins $2,1,1,1$. There are 27 choices per matrix. Require $X_{ij}+(X^2)_{ij}\le2$ for distinct vertices of the current adjacency $X$. This leaves 28 choices for the two links together and 640 choices for all three pairs. [verify.py](verify.py) reduces them to **18** by permuting parts, reversing all signs together and, independently within each part, swapping positions 1 and 2 simultaneously on its two shores. These are literal relabellings. The program checks equality between the generated set and the union of the retained orbits.

## 2. All exterior contact multisets

Take $X$ to be one of the 24-site graphs. Every exterior vertex has a contact set $m$ in it. Its signed sums on the three parts are equal by the last equality in §1. Write
$$
              Q=12I+2J-X-X^2 .
$$
The full adjacency equation requires
$$
              \sum_m 1_m1_m^\top=Q
$$
over the multiset of 75 contact sets. In particular all pairs within a set, including the repeated pairs on the diagonal, require positive capacity. A mask meets every old closed neighbourhood at most twice. Two masks in a solution have intersection of size at most two. **Repetitions of small masks are allowed.**

[check.cpp](check.cpp) enumerates nonempty masks by increasing vertex numbers, testing the pair and closed-neighbourhood conditions at each insertion and the signed sums at each proposed mask. All initial diagonal demands are positive. Take an outstanding pair, including possibly a diagonal, with few available masks. Select a mask containing the pair, consume its demands, remove all masks using an exhausted demand or sharing more than two entries with the selection, and recurse. After the branch retire that mask for later branches of the same call. In a solution the earliest mask through the chosen pair supplies a branch, with another copy still available there if multiplicity permits. Fill the remaining places with empty masks once all demands have been paid. No search for a labelled ordering of the 75 sites is needed.

## 3. Testing the exterior adjacencies

A fixed multiset gives each of the 75 new sites an index $u$ and mask $m_u$. Its neighbours among those 75 must form a set $J_u$ with
$$
 |J_u|=14-|m_u|,\qquad
 \sum_{v\in J_u}1_{m_v}=2\mathbf1-(I+X)1_{m_u}.
$$
This is the mixed block of $A^2+A=12I+2J$. Initially permit an edge only between distinct sites sharing at most one old contact. Test the displayed conditions for each site separately. Choose an outstanding coordinate with few available rows, branch on a row containing it, subtract that row and remove it and any rows touching exhausted coordinates. As before retire earlier alternatives through the chosen coordinate. At zero demand, enough distinct empty rows must remain to reach the required degree.

For each still permitted ordered pair $u,v$, impose $v\in J_u$ and repeat the single-site test at $u$. Failure deletes the edge in both directions. Continue until some site is impossible or no more edges are deleted. Since an actual adjacency would always supply a solution at each endpoint, this cannot remove a real edge.

There are **580** complete contact multisets. All but ten fail an initial single-site test. The repeated edge deletions eliminate the last ten. This proves the theorem, including the cases in which no finite-field rank is known.

## 4. Two good fields force three matched cubes

Use the notation of [the four-cube obstruction](../2026-12-20-no-four-matched-cubes/README.md). At a rooted independent neighbour triple $(o,T)$ a good field puts the positive sign on $o$ and the three pair centres, and the negative sign on $T$. Any two different good fields have exactly those four positives and exactly four negatives in common. The three additional witnesses of the pairs of centres either coincide or are all distinct. In the latter case each field uses at least two of them as negatives, by the six-incidence argument of §1 of that note. The two fields must share one such witness. The common support then spans exactly eleven edges, nine to $T$ and two to this witness. That case has just been excluded.

Thus the witnesses coincide. The common sites form a 3-cube, and the two private parts are 3-cubes as well by §1 here. The links are sign-preserving matchings. Conversely, any three such cubes give a pair of good fields at each positive root on each cube, using its three internal neighbours.

### An exact correction to the rooted count

Let $N=N_{16}$ count oriented fields, $D_2$ the sum of their positive double-component counts and $W$ the sum of their [matched partition counts](../../unpublished-neighbor-sieve/shared-norm-18/n16-matched-partitions.md). For an oriented cube $z$ its shadow is $h=(A+4I)z$. Write $H_j$ for the number of distinct **oriented shadows** represented by exactly $j$ cubes. Equal-shadow cubes are disjoint and matched, and [four matched cubes are impossible](../2026-12-20-no-four-matched-cubes/README.md). Hence $j\le3$. Counting ordered pairs in each shadow, or taking either half first in each matched partition, gives $2H_2+6H_3=2W$.

The [rooted count](../../unpublished-neighbor-sieve/n16-zero-star-forest.md#a-refinement-of-rooted-triple-packing) gives $16N+4D_2$ incidences of good fields with rooted triples. At most two fields occur per triple. A double occurrence determines its common cube, both complementary cubes and their orientation, hence exactly one shadow counted by $H_3$. Conversely each such shadow gives $3\cdot4=12$ double occurrences by the choice of common cube and positive root. The number of distinct triples hit is therefore exactly
$$
             16N+4D_2-12H_3.
$$
It is at most $99\binom73 2^3=27\,720$. Substituting for $H_3$ gives
$$
                  4N+D_2-W+H_2\le6\,930.
$$

After the [four-double](../2026-12-20-rank-free-conflict-forest/README.md) and [4+2+2](../2026-12-20-rank-free-422/README.md) exclusions, write $N_8,N_{6+2},N_{4+4}$ for the remaining **norm-16** populations by deck. Their partition counts are $1,1,2$ and their double-component counts are $0,1,0$. Thus
$$
       3N_8+4N_{6+2}+2N_{4+4}+H_2\le6\,930 .
$$
For example, if the $4+4$ deck is absent then $N\le2\,310$. No absence of that deck or of shadow triples is deduced here.

## Replay

Use Python 3.10 or later and a C++17 compiler with 128-bit integers. From this directory run

```sh
python3 -B verify.py
```

[counts.txt](counts.txt) gives template index, nonempty masks, calls in the contact search, full multisets, initial single-site failures, subsequent failures and survivors. The checker has a fixed capacity of 384 distinct nonempty masks and aborts on overflow. The largest actual number is 220. The finite eleven-edge argument itself does not call any of the larger searches used in the corollaries.
