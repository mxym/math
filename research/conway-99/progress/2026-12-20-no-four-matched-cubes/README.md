# No four mutually matched 3-cubes

Zhang, Yongxian · 20 December 2026

**Theorem.** An SRG$(99,14,1,2)$ cannot contain four disjoint induced 3-cubes with bipartition signs such that the edges between any two cubes are exactly a sign-preserving perfect matching.

**Corollary.** If $N_{16}$ counts oriented integral $-4$-eigenvectors of squared norm 16 and $D_2$ sums the numbers of double components in their positive deficiency graphs, then
$$
          4N_{16}+D_2\le13\,860,\qquad N_{16}\le3\,464.
$$
The result is independent of finite-field rank, symmetry and the absence of other short vectors. Three matched cubes and the full graph question are left open by this proof.

## 1. Why three good fields already suffice

This part is a short argument independent of the search. Use [the overlap theorem](../../unpublished-neighbor-sieve/norm16-packing.md) and [the height theorem](../../unpublished-neighbor-sieve/n16-zero-star-forest.md). Each such field has independent eight-site shores $P,N$, inducing a 4-regular bipartite graph. Off the support the two contact counts agree and are at most two.

At a root $o$ take three independent neighbours $T$. Each of the three pairs of $T$ has a second common neighbour besides $o$, giving distinct centres $a,b,c$. A field is **good** here if it has $F=\{o,a,b,c\}$ positive and $T$ negative. By the [rooted overlap argument](../../unpublished-neighbor-sieve/shared-norm-18/norm16-good-triple-cube.md#triple-geometry), any two different good fields have no opposite-sign overlaps, exactly four common positives and exactly four common negatives. This part of that argument needs no restriction on norm 20.

**Claim.** Three different good fields force a common signed 3-cube.

Each centre sees its two parents in $T$. It cannot see any other negative neighbour of $o$, as two common neighbours are already used. Each pair of centres shares one parent in $T$ and has exactly one more common neighbour. The three additional witnesses either coincide or are all distinct. Within any good field, the centres send six more incidences to the four negative sites outside the neighbourhood of $o$. These use at least two pair coincidences, since $\binom j2\ge j-1$ for each occupancy $j$.

Suppose the three witnesses are distinct. Each field then contains at least two of them as negatives. Two fields can share at most one negative off $T$. So the three fields use precisely the three different two-element subsets. Consequently the witnesses are mutually nonadjacent, and none sees any member of $T$.

In one field let $u$ be the omitted witness. It sees two centres, so cannot be positive. As an exterior point it must therefore see two negatives. They must lie among the three negatives left after deleting $T$ and the two selected witnesses. Each of those three remaining negatives sees at most one member of $F$. Indeed a common neighbour of $o$ and a centre must belong to $T$, and one of two centres off $T$ must be their witness. Each of the two negatives seen by $u$ consequently has at least three neighbours in $P\setminus F$, a set of size four. They share at least two such neighbours **and** $u$, a contradiction.

Thus all three extra witnesses coincide, and every good field must include that common negative. With $F$ and $T$ this gives the claimed cube. Each of its eight vertices has exactly one further neighbour in the support of a given field. On each side a pair in the cube already shares two neighbours there, so these additional contacts form a perfect matching onto the eight remaining sites. The latter induce a 3-regular bipartite graph on four plus four sites, another 3-cube. These complementary cubes are disjoint between fields by the overlap counts.

Take the given signs on the common cube and **reverse** those of each complement. If $z_i$ is a cube sign vector extended by zero and the common cube has index 0, then $z_0-z_i$ is the original field. Hence all $(A+4I)z_i$ coincide. On cube $j$ this common value is its sign. A site outside cube $i$ meets at most one of each of its signs, so on cube $j\ne i$ it must meet exactly the same sign in $i$. This proves the matching condition for all four cubes.

## 2. What four matched cubes would force

Conversely, given the matching condition, $z_i-z_j$ has Rayleigh quotient $-4$, since each cube has internal degree three and there is a perfect matching. Thus $h=(A+4I)z_i$ is independent of $i$. By $A^2=12I-A+2J$ we have $Ah=3h$. The vector has values $0,\pm1$, sum zero and squared norm $7z_i^\top h=56$.

There are 28 positives, comprising the four cube classes of size four and **12 extras**. Each positive extra sees one positive and no negative in every cube. Each positive cube site sees its three own-cube negatives and no other negatives, hence six positives, three of them extras. It belongs to **exactly two triangles of the positive graph**. Indeed its neighbours induce a matching. Its five zero neighbours are three caps of its own-cube edges and two common neighbours with its antipode. These last two cannot be adjacent since they share two neighbours. They must pair with two positives, leaving four positives paired to one another. This is the same equality used in the [five-cube argument](../2026-12-20-no-five-matched-cubes/README.md).

A positive extra with $a$ neighbours among the positive extras sees $4+a$ positives and hence $1+a$ negatives, all negative extras. In particular $a\le4$. All these counts apply with the signs exchanged.

## 3. Enumerating the positive graph

Use zero-based vertices. Throughout, an induced adjacency $L$ must satisfy
$$
         L_{ij}+(L^2)_{ij}\le2\qquad(i\ne j).
$$

* On $0,\ldots,15$ normalize the three matchings from the first class to the identity, then try all permutations on the other three pairs. Use [the earlier prefix routine](../2026-12-20-no-five-matched-cubes/verify.py) to reduce simultaneous relabellings and apply the pair test. Of 219 prefixes, [verify.py](verify.py) takes 28 representatives by also permuting classes. The ordering of the first class fixes the order of the others via the normalized matchings. The same procedure gives the stabilizer of each representative. These are changes of names within a template.
* In [partial.hpp](partial.hpp), an extra gives a word with one contact in each class. Of the $4^4$ words, retain those using no saturated pair and meeting each closed neighbourhood at most twice. Two words share at most two sites, and a shared pair must have both slots free in the base. In particular words cannot repeat. Cover each base site exactly three times. Branch on an unfilled site with few spare words, discarding previous alternatives at that site after each branch.
* Count triangles through a site $p$ from the base and the chosen words. Each word through $p$ containing a neighbour of $p$ contributes one. Among the three words through $p$ at most one further edge can be added since the neighbourhood is a matching. Thus the partial count must be two, or one with an available edge. A proposed edge needs at most one common contact, and cannot add a hit at a closed neighbourhood already hit twice by the opposite word.
* In [hull.hpp](hull.hpp), install the twelve words as vertices 16 through 27. Pay each outstanding triangle demand with one edge. An edge can pay at most one such demand. Then branch on all subsets of the possible edges between disjoint words. At each addition enforce the pair test and the extra degree bound. [uniform.hpp](uniform.hpp) minimizes first the set of words under the prefix stabilizer and then the extra graph under the stabilizer of the word set.

There are 23,149 covers, 39,874 ways to finish the required triangles and 6,580,946 positive graphs before minimization. **818,804** enter the next step.

## 4. Principal blocks and the square test

Use $M=3I-A+J/9$ and $D=9M$. Then $D=63\Pi$, with $\Pi$ the rational orthogonal projection onto the 44-dimensional $-4$ eigenspace. In particular $M$ is positive semidefinite and its rank over the reals is 44.

We recall the [rational discriminant argument](../2026-12-20-fano-projector-early-discriminants.md). If $E$ is the intersection of that eigenspace with $\mathbb Z^{99}$, then $\Pi\mathbb Z^{99}=E^*$ since $E$ is primitive, so every integer functional on $E$ extends to the integer coordinate lattice. Reduction of $D\mathbb Z^{99}$ modulo 63 identifies the image with $E^*/E$. Indeed $63\Pi v$ reduces to zero precisely when $\Pi v$ is integral. Modulo nine the image is generated by the all-ones vector, and modulo seven it has order $7^r$ for some $r$. Thus $\det E=9\cdot7^r$. The lattice is even because its vectors have sum zero. A nonsingular even Gram matrix of order 44 and odd determinant has determinant $1\bmod 4$. To see this, split off pairs with odd mutual product by elimination modulo four. Each two-site block has determinant $-1\bmod4$ and the residual form stays even. There are 22 pairs. Thus $r$ is even. Every nonsingular principal block of $D$ of order 44 accordingly has square determinant, by rational basis change and the square factor $63^{44}$. Equivalently $9\det M[I,I]$ must be a square for $|I|=44$, since the scaling differs by $9^{43}$. This is integral by multilinearity in the rank-one term.

In [determinant.hpp](determinant.hpp), label each negative cube site by the positive it misses in its own class. Its contacts with the 28 positives are now fixed. The unknown entries among negative cube sites are six matchings. Eliminate the first 28 sites once. At each step the current residual matrix is scaled by $d=9\det M[I,I]$, where $I$ contains the accepted positive pivots. Initially $d=9$. For pivot $a$ and pivot column $u$, replace the remaining scaled block $R$ by $(aR-uu^\top)/d$ and set $d'=a$. A negative pivot, negative residual diagonal or a zero pivot with a nonzero residual column fails. Skip an all-zero pivot column. On the remaining negative block, the omitted matching entries simply subtract $d$ where there is an edge.

Test each single class, then all 24 possibilities per pair of classes. Choose a triple minimizing the product of the three remaining domain sizes. Try every assignment to it passing the 40-site test, and extend with the three remaining matchings. Test each of the other triples as soon as it becomes available, caching by its own three matchings. Test the resulting 44-site block, including the square test if nonsingular.

| Stage | Count |
|---|---:|
| Positive graphs passing at 28 | 108,759 |
| Passing all single classes at 32 | 59,903 |
| Nonempty domains on every class pair at 36 | 27,556 |
| Distinct 40-site tests within the searches | 151,943,831 |
| Passing 40-site tests | 10,820,106 |
| Full choices tested at 44 | 339,839,672 |
| Positive semidefinite at 44 | 4,438,627 |
| Of these, full rank | 4,427,272 |
| Full rank with square determinant | 1,850 |
| Lower rank | 11,355 |

## 5. The twelve missing negative extras

Of the 13,205 graphs now left, six fail the pair test. For each other graph, [terminal.hpp](terminal.hpp) reconstructs the block on the chosen pivot set $I$ by [successive bordering](../2026-12-20-rank-free-480/README.md#3-a-fraction-free-gram-test). With zero padding, retain $B=dM[I,I]^{-1}$.

A negative extra must meet one site of every negative class and one to five positive extras. It has no other contacts within the 44 sites. Generate all such masks in that order. Require every pair in a mask to be unsaturated, and every closed neighbourhood to have at most two hits. Distinct extras cannot have identical masks. For a mask $m$ let $v_m=\mathbf1/9-1_m$. Its scaled residual length is
$$
      a_m=28d/9-v_m^\top Bv_m.
$$
For a skipped site $j$ the scaled residual product $d(v_m)_j-M[j,:]Bv_m$ must vanish, as the skipped vector has zero residual length. Require $a_m\ge0$, with equality at rank 44 and square value at rank 43. For positive length the new determinant scaled by nine is $a_m$.

Each negative cube site must appear in three masks. A positive extra with $a$ positive-extra neighbours must appear in $1+a$. These quotas eliminate 13,085 graphs individually. There are **114** remaining graphs, of real ranks 41, 42 and 43 in counts 2, 108 and 4.

[cover.cpp](cover.cpp) checks whether any two masks could coexist. They may share at most two sites. Two shared sites must have had both common-neighbour slots free. Allow nonadjacency and, where the pair test permits it, adjacency. Specifically, adjacency needs at most one shared site and neither mask can contain a site whose closed neighbourhood was already hit twice by the other mask. With adjacency bit $e$ put
$$
      w=d(1/9-e)-v_m^\top Bv_n,\qquad
      t=a_ma_n-w^2.
$$
Require $t\ge0$. It must vanish at rank at least 43. At rank 42 the value $t/d$ must be square, since if positive it equals nine times a nonsingular order-44 principal determinant of $M$.

Each of the twelve desired masks must have at least eleven possible partners. Discard all masks failing this and recheck the quotas. This leaves only the two rank-41 graphs. For these, branch on a remaining quota with few available masks. Keep only compatible partners, remove masks meeting a newly exhausted quota and retire earlier alternatives through the chosen site. This covers every simultaneous choice. The searches end after four and six recursive calls respectively. Neither admits the required twelve masks. This proves the theorem.

## 6. Counting consequences

By §1 at most two good fields can occur at any rooted independent triple of neighbours. There are $99\binom73 2^3=27\,720$ triples. Each field contributes $16+4b$ good triples when its positive deficiency graph has $b$ double components, by [the local count](../../unpublished-neighbor-sieve/n16-zero-star-forest.md#a-refinement-of-rooted-triple-packing). Hence $16N_{16}+4D_2\le55\,440$. Both orientations are counted, so $N_{16}$ is even. This proves the corollary.

In the notation of [the complementary lattice bound](../../complementary-rank56/cube-shadow-budget.md), equal-shadow cubes are disjoint and matched. Therefore $k_h\le3$. Since $\sum_h k_h(k_h-1)=2W$ and shadows occur with their negatives, the number of oriented shadows is at least $2\lceil W/6\rceil$, giving $y_4\ge40\,592+2\lceil W/6\rceil$. The earlier stronger rank-42 inequality still applies.

## 7. Reproduction

Use Python 3.10 or later and GCC or Clang with 128-bit integers. From this directory the first command checks only the 114 terminal graphs. The second regenerates all stages.

```sh
python3 -B verify.py --terminal
python3 -B verify.py --jobs 4
```

Add `--simple` for ordinary integer division. By default the determinant code obtains a quotient candidate using unsigned arithmetic. Both versions check the quotient by exact signed multiplication and require magnitude below $2^{52}$. Products use signed 128-bit arithmetic. Length and pair tests check the larger retained values below $2^{60}$. In the padded inverse, a row sum has at most 44 terms, its divided sum has magnitude below $5\cdot2^{52}$, and a projection subtracts at most 14 further terms per coordinate. Thus even a sum of 44 projection entries fits signed 64 bits. The square-root estimate is corrected using integer comparisons. A failed guard raises an error.

[counts.txt](counts.txt) records per class the index, word count, covers, forced triangle assignments, positive graphs before and after minimization, the first ten counts of §4 in order, remaining graphs for the pair-of-masks check, pair-test failures, individual quota failures, initial masks and accepted masks. [terminal.txt](terminal.txt) records class, rank, scale, 28 positive adjacency masks, six zero-based permutation indices in lexicographic pair and permutation order, accepted mask count, count with eleven partners, maximum number of partners, and simultaneous cover calls. The first C++ stage uses exit code 1 to request the second stage when it has saved such cases. The wrapper checks both the exit status and all counts.

For a separate check ([audit.py](audit.py), optional, requires NumPy and python-flint and enabled assertions), all 114 terminal matrices were reconstructed and their principal blocks inverted over the rationals with FLINT. A different enumeration of the 659,104 masks passing the combinatorial tests gave the same 8,094 accepted masks by count per graph, the same pair statistics and no simultaneous solution. The first two classes were also checked with ordinary division and undefined-behaviour sanitization.
