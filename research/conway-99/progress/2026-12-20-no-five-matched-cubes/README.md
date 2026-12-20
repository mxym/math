# Five mutually matched cubes are impossible

Zhang, Yongxian · 20 December 2026

**Theorem.** An SRG$(99,14,1,2)$ cannot contain five disjoint induced 3-cubes with a choice of bipartition signs on each cube such that the edges between any two cubes form a sign-preserving perfect matching. This holds at every rank.

Consequently, for the graph-wide count $N_{16}$ of oriented integral $-4$-eigenfields of squared norm 16,
\[
             4N_{16}+D\le 20\,790,\qquad N_{16}\le 5\,196,
\]
where $D$ sums the numbers of double-edge components in the positive deficiency graphs of these fields. This removes the $N_{20}=0$ hypothesis from the [old count bound](../../unpublished-neighbor-sieve/shared-norm-18/norm16-four-good-bad.md). It strengthens the [six-cube obstruction](../../unpublished-neighbor-sieve/shared-norm-18/norm16-no-six-cubes.md). No short-vector absence or graph symmetry is assumed. Smaller families and the existence question remain open here.

## A local equality on one sign

Let $z_i$ be the sign vector of cube $i$, zero elsewhere. We have $A^2=12I-A+2J$, so $A+4I$ is positive semidefinite. Each $z_i-z_j$ attains the minimum Rayleigh quotient $-4$ by the matching condition. Thus
\[
       h=(A+4I)z_i
\]
is the same vector for all five cubes and $Ah=3h$. On a cube $h$ is its sign. Off that cube a vertex sees at most one member of each sign since two vertices of the same sign already have two common neighbours inside the cube. Thus $h$ takes values $0,\pm1$. It sums to zero and $\|h\|^2=7z_i^\top h=56$. There are 28 positive sites, consisting of five classes of four cube sites and **eight extras**. Each extra meets one positive and no negative in each cube. Each positive cube vertex $p$ sees exactly three negatives, all in its own cube, hence six positives. Four are in other cubes and two are extras.

**Exactly two triangles of the positive graph pass through each positive cube vertex.** To see this, let $p'$ be the opposite-sign antipode of $p$ in its own cube. The neighbours of $p$ induce a matching. Its three own-cube neighbours pair with three distinct exterior caps of height zero. Two more zero sites are the common neighbours of $p,p'$. They are distinct from the caps, and cannot be adjacent to one another since they share two neighbours. They must therefore pair with two of the six positives. The four remaining positives form two edges.

## Enumerate the positive graph

[verify.py](verify.py) uses zero-based classes and positions, with bit $i$ representing vertex $i$. For an induced adjacency $L$ the pair test is
\[
              L_{uv}+(L^2)_{uv}\le2\quad(u\ne v).
\]
A new site with old contacts $S$ cannot hit any pair at equality. Also $|S\cap N_L[v]|\le2$ for every old $v$, using **closed** neighbourhoods. Both tests follow from the two common-neighbour quotas.

1. Give the four vertices of class 0 arbitrary labels. Transfer them along the matchings to classes 1, 2 and 3. Enumerate the remaining three permutations up to simultaneous change of the four labels. The pair test leaves 219 prefixes.
2. A member of class 4 selects a transversal of the four classes. Try every such word passing the two tests above. Partition the sixteen sites into four of these words, labelling the four words by their class-0 contacts. This produces 43,183 labelled twenty-site graphs. Further isomorphisms are allowed.
3. An extra selects one site in each of the five classes. Try all $4^5$ words with the same pair and closed-neighbourhood checks. Write $t_p$ for the triangles through $p$ on the twenty cube sites. A word containing $p$ contributes one further triangle there if it contains a neighbour of $p$, and zero otherwise. Call this contribution $u_p$. We must have $1\le t_p+u_p\le2$. Indeed at most one further triangle can involve the other extra at $p$.
4. Use eight distinct words covering each cube site twice. Repeated words would share five neighbours. A pair of words shares at most two positions. If it shares two, that old pair must still have capacity two. At any shared $p$ the two contributions added to $t_p$ must give two, or give one with both contributions zero. In the latter case the extras must be joined and cannot share another position. These tests leave 192 covers. To make the search exhaustive, choose an unfilled position, branch on every subset of available words of the required cardinality there, and remove incompatible words and all words touching a filled position.
5. Insert all forced edges and test pair capacities throughout the 28 sites. Exactly 72 records remain. All are relabellings of the single template `REF` in the program, which has no forced edges. The check enumerates every ordering of the five classes and every labelling of the initial class, transferring labels along the matchings and sorting the extra words. The 720 distinct resulting records contain all 72. No relabelling is assumed to extend to $G$.

The twenty triangle counts on `REF` are already two. Any further edge between extras must therefore join disjoint words. Inserting such edges one at a time and testing pair capacity leaves only $(21,23)$ and $(24,27)$. Try all four subsets.

## The opposite sign closes the proof

For each class $i$, label its four negatives by their unique non-neighbours within the four positives of that cube. These negatives have no other positive neighbours among the 28. Between any two negative classes we must insert a perfect matching. On each induced adjacency $L$ use the necessary positivity of $27I-9L+J$, since on the full graph this is 63 times the projection to the $-4$-eigenspace.

For each of the choices with zero or one extra edge, adjoining just negative class 1 fails positivity. For the two-edge case, the numbers of positive semidefinite matchings among all 24 permutations on each pair of negative classes are

| Classes | 01 | 02 | 04 | 12 | 14 | 24 |
|---|---:|---:|---:|---:|---:|---:|
| Remaining | 12 | 2 | 1 | 6 | 14 | 2 |

Adjoin negative classes in the order $0,2,4,1$, trying every surviving choice on each newly present pair. The numbers of simultaneous choices after two, three and four classes are **2, 3, 0**. This uses at most 44 sites. The verifier uses symmetric fraction-free elimination, requiring exact division at every step. A negative pivot or a zero pivot with nonzero residual off-diagonal entry rejects the matrix.

Run with Python 3.10 or newer, standard library only.

```sh
python3 -B verify.py
```

A separate development check enumerated all six free class matchings together, reducing by relabelling the five classes and four positions. It found 437 twenty-site representatives after the pair quotas and the same unique positive template after covering. The replay above does not require that second enumeration.

## Consequences

At a rooted independent neighbour triple call a norm-16 field good when it puts the positive sign on the root and the three pair centres and the negative sign on the triple. By the [four-good construction](../../unpublished-neighbor-sieve/shared-norm-18/norm16-good-triple-cube.md#four-good-fields-force-a-cube) and the [cross-matching argument](../../unpublished-neighbor-sieve/shared-norm-18/norm16-no-six-cubes.md), four good fields yield exactly the forbidden five cubes. Those two implications are unconditional. There are $99\binom73 2^3=27\,720$ triples and now at most three good fields per triple.

A field with $d$ double components on its positive shore gives $16+4d$ good triples. Indeed [the local deficiency count](../../unpublished-neighbor-sieve/n16-zero-star-forest.md#a-refinement-of-rooted-triple-packing) gives four at each of the $2d$ positive sites in double components and two at every other positive site. Sum to obtain $16N_{16}+4D\le83\,160$. Both orientations are counted, so $N_{16}$ is even. This proves the bounds above.

There is also a [complementary lattice consequence](../../complementary-rank56/cube-shadow-budget.md). With $k_h$ and $W$ as there, $\sum_h k_h(k_h-1)=2W$. Equal-shadow cubes are disjoint and mutually matched, hence $k_h\le4$. Pairing $h$ with $-h$ gives at least $2\lceil W/12\rceil$ distinct oriented shadows, and in particular
\[
                   y_4\ge40\,592+2\lceil W/12\rceil .
\]
The earlier stronger rank-42 bound remains in force.
