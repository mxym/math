# No Steiner triple system of order 21 has a 3-existentially closed block intersection graph

**Yongxian Zhang** · AI-assisted research draft · [中文摘要](README.md) · [Reproduction script](reproduce.py)

A Steiner triple system of order $v$, written $\operatorname{STS}(v)$, consists of $v$ points and a set of triples called blocks, each unordered pair of distinct points belonging to exactly one block. Its **block intersection graph** has the blocks for vertices, with two distinct blocks adjacent when they meet. A graph is **3-existentially closed** if, given three distinct vertices, each of the eight adjacency patterns to these vertices is realized by some vertex outside the three.

**Theorem.** No $\operatorname{STS}(21)$ has a 3-existentially closed block intersection graph.

The proof is a finite exhaustion with a self-contained C++20 search. No hypothesis on the automorphism group of the system is made. The theorem gives a negative answer to [Erskine and Griggs, Question 8](https://arxiv.org/pdf/2401.13356#page=10). Their [2024 paper](https://doi.org/10.1016/j.disc.2024.114158) excluded systems of order 21 having a nonidentity automorphism.

**Corollary, using earlier results.** Among Steiner triple systems of order at least seven, exactly two isomorphism classes have 3-existentially closed block intersection graphs. Both have order 19.

Indeed [Forbes, Grannell and Griggs (2005), §§4–5](https://doi.org/10.37236/1939) restricted the possible orders to 19 and 21 and exhibited two examples at order 19. [Colbourn et al. (2010), Theorem 8](https://doi.org/10.37236/370) established that there are exactly two at order 19. We use these results only for the corollary.

## 1. Fixing a block

Every point of an $\operatorname{STS}(21)$ lies in ten blocks, and there are 70 blocks. Fix one block $A=\{a_0,a_1,a_2\}$ and write $X$ for the other eighteen points. For each $i$ the nine further blocks through $a_i$ have the form $\{a_i,x,M_i(x)\}$, where $M_i$ is a perfect matching on $X$, viewed also as a fixed-point-free involution. The matchings are edge-disjoint since a pair in $X$ cannot occur twice.

Let $H$ be the cubic graph formed by the three matchings. The 42 blocks disjoint from $A$ are triangles of $K_X-H$ and must use each of its $153-27=126$ edges once. We call the matching triple the **root**. We retain the colors $0,1,2$ of matching edges to distinguish the three points of $A$, allowing a global permutation of the colors.

The proof uses the following necessary condition of 3-existential closure.

> Any three pairwise disjoint blocks have a transversal, meaning a block meeting each of the three.

This follows by requesting adjacency to all three. The transversal has exactly one point in each, since it has size three.

We can also exclude a component of order four in $H$. It would be a $K_4$, and its four points with $A$ would form a Steiner triple subsystem on seven points. In that subsystem choose the three blocks through a point $x$. No other block can meet the first two and miss the third. Such a block would have to use a point different from $x$ in each of the first two. Their pair is completed inside the subsystem, and its third point must belong to the third block. This contradicts the prescribed adjacency pattern.

## 2. The two local tests

A **candidate** is a three-element subset of $X$ containing no edge of $H$. We search for a collection of candidates covering the 126 edges of $K_X-H$ exactly once.

**Test I.** If two selected candidates $T,U$ are disjoint, some edge of $H$ must join them.

In fact $A,T,U$ must have a transversal. The transversal belongs to one of the three matchings with the corresponding point of $A$ adjoined. Conversely such an edge supplies the required transversal.

**Test II.** Consider two disjoint matching blocks
$$
     B=\{a_i,p,q\},\qquad C=\{a_j,r,s\},
$$
with $i\ne j$, and a selected candidate $T$ disjoint from both. A transversal of $B,C,T$ that meets $A$ exists precisely when
$$
      T\cap\{M_i(r),M_i(s),M_j(p),M_j(q)\}\ne\varnothing.
$$
For example, a transversal through $a_i$ uses $r$ or $s$, so its third point is determined by $M_i$. The point $a_k$ of $A$ outside $B\cup C$ cannot belong to a transversal, which already needs a point from each of the three disjoint blocks.

When the displayed intersection is empty, the selected candidates must include at least one member of
$$
 \mathcal W(B,C,T)=
 \bigl\{\{u,w,z\}:u\in\{p,q\},\ w\in\{r,s\},\ z\in T,\
                   \{u,w,z\}\text{ contains no edge of } H\bigr\}.
$$
There are at most twelve members. These conditional requirements are small enough to use during the search. The key is that the two matching blocks are known before any candidate is chosen, so we can prepare all requirements once per root.

## 3. Enumerating the roots

The union of two edge-disjoint perfect matchings is a disjoint union of alternating even cycles, each of length at least four. For the first two matchings take each possible list of cycle lengths on 18 points in turn and label the cycles consecutively, starting with the first color. This is exhaustive up to relabeling the points. For the third matching, repeatedly pair the least unmatched point with each remaining point to which it has no edge of the first two colors.

The program [roots.cpp](roots.cpp) makes two reductions.

1. For the fixed first two colors, reorder the cycles of equal size and choose a starting point on each cycle. Walking in the prescribed alternating order then gives every relabeling preserving both colors. Retain the lexicographically least third partner map under these relabelings.
2. For each of the six color orders, traverse each component in breadth-first order from each possible initial point, visiting neighbors in the given color order. Record the three partner labels of every point in traversal order, numbering from zero within each component. Take the least component code over starting points, sort these component codes, concatenate them and minimize over color orders. Equal keys imply isomorphism. The labels in each component encode all three maps, and the component ends exactly when its traversal has exhausted all labels seen so far.

These operations identify isomorphic **roots** only. The search imposes no corresponding symmetry on the completion.

| Cycle lengths | Third matchings | Orbits fixing the first two colors | New roots after color permutations |
|---|---:|---:|---:|
| 4,4,4,6 | 11,589,764 | 5,873 | 3,064 |
| 4,4,10 | 11,589,469 | 38,803 | 18,953 |
| 4,6,8 | 11,589,180 | 62,674 | 27,954 |
| 4,14 | 11,589,177 | 212,441 | 74,569 |
| 6,6,6 | 11,588,896 | 9,590 | 2,945 |
| 6,12 | 11,588,888 | 163,582 | 39,005 |
| 8,10 | 11,588,883 | 147,525 | 23,873 |
| 18 | 11,588,884 | 649,298 | 28,741 |

The last column totals **219,104**. Each line of the generated file records the three partner maps in sequence. Each map uses the letters A through R for the eighteen points.

## 4. A separate count verifying completeness

The program [audit.cpp](audit.cpp) reads that file, checks the matching axioms, and independently normalizes each representative by trying all six color orders and all standard labelings of the first two matchings as alternating cycles. Minimizing the cycle-length list followed by the third matching yields 219,104 distinct keys. The number of labelings attaining the minimum for a representative $R$ is the order $s_R$ of its stabilizer under point and color permutations, since any two such labelings differ by an automorphism.

For cycle type $L$ with $e_k$ cycles of length $k$, put
$$
               b_L=\prod_k k^{e_k}e_k!.
$$
This counts the permutations preserving the first two matchings separately. Write $g_L$ for the number of third matchings avoiding both colors, the second column of the table. The audit recomputes $g_L$ by a subset recurrence, pairing the least unused point with each permitted partner and summing the counts for the smaller subsets, with empty-set count one. Counting the ordered labeled matching triples in two ways gives the check
$$
       \sum_R \frac{6\cdot18!}{s_R}
         =18!\sum_L \frac{g_L}{b_L}
         =8\,112\,729\,590\,064\,978\,278\,400.
$$
The program cancels $18!$ before using integer arithmetic. Both sides after cancellation are $5517854687568/4354560$. Since representatives are valid and pairwise inequivalent, equality proves coverage of every orbit.

## 5. Exhausting the completions

For each root [search.cpp](search.cpp) first rejects the four-vertex component obstruction of §1. Otherwise it builds the candidate list, the set of candidates covering each required edge, and the sets in Test II. There are at most 438 candidates. Indeed from the 816 triples on $X$, inclusion-exclusion subtracts $27\cdot16$ incidences with edges of $H$, adds $18\binom32$ incidences with two such edges, and subtracts the number of triangles of $H$.

The search maintains a selected family $S$ and a pool $P$ containing $S$. Two distinct candidates conflict if they share an edge, or if they are disjoint with no joining edge in $H$. Whenever a candidate is selected, its conflicts are removed from $P$.

A requirement is either a set of candidates covering a particular edge or a set $\mathcal W(B,C,T)$ activated by a selected $T$. A requirement already meeting $S$ is satisfied. For an unsatisfied one $Q$, every completion must contain an element of $Q\cap P$. If this intersection is empty the branch fails. Otherwise the search branches on the candidates in the intersection, deleting earlier alternatives from later branches. This retains any completion in the branch corresponding to its first chosen alternative. Small intersections are preferred, and the scan may stop at the first singleton. There is always an uncovered edge before 42 candidates have been selected because distinct selections overlap in at most one point.

At 42 candidates the edges are covered exactly once. The program checks the transversal condition directly on every triple of disjoint blocks of the resulting system, reporting any survivor for further analysis. No branch can discard a system with the required property. The finite totals are reported in §6.

## 6. Finite totals and conclusion

The calculation generated 219,104 roots, rejected 1,195 by the four-vertex component test and searched the remaining 217,909. No branch reached 42 candidates. In particular the two local tests already suffice after the four-vertex component exclusion.

The following log splits the file by zero-based line number modulo three. The node count includes each invocation of the completion recursion, including the empty initial choice for each root submitted to the search.

| Remainder | Roots | Four-vertex component | Search nodes | Depth 42 | Survivors |
|---|---:|---:|---:|---:|---:|
| 0 | 73,035 | 399 | 1,303,507,328 | 0 | 0 |
| 1 | 73,035 | 399 | 1,307,945,071 | 0 | 0 |
| 2 | 73,034 | 397 | 1,303,792,108 | 0 | 0 |
| **Total** | **219,104** | **1,195** | **3,915,244,507** | **0** | **0** |

Any system satisfying 3-existential closure, upon choosing any one of its blocks, would supply a root from §3 up to relabeling. Its remaining blocks would give a completion satisfying both local tests, and the argument in §5 guarantees that this completion survives along at least one branch. The zero count contradicts that consequence. This proves the theorem. $\square$

## 7. Checks and reproduction

A separate implementation, [crosscheck.cpp](crosscheck.cpp), constructs support sets by direct block intersections. It puts the base block together with all 27 matching blocks into one list. For any two disjoint blocks on that list it forms the union of their points and all fixed blocks meeting both. A candidate disjoint from that union requires a transversal from the optional blocks. Intersecting the three lists of optional blocks meeting the respective blocks produces the required support set. This version uses separate available and selected sets, reverses the candidate order, and checks unsatisfied requirements at the leaves.

As a positive control it reconstructs the known cyclic system A3 at order 19 from the three generating triples in [Forbes, Grannell and Griggs, §5](https://doi.org/10.37236/1939). It checks all eight adjacency patterns for every three blocks. For each of the 57 possible base blocks it then restricts the optional candidates to the actual remaining 32 triples and tests that the implementation accepts the known completion.

For order 21 this implementation processed all 219,104 roots and reported no completion. The call counts for the same three parts as in §6 were 1,306,789,723, 1,311,887,716 and 1,306,746,714, totaling **3,925,424,153**.

Run either full calculation from this directory with Python 3.9 or later and a C++20 compiler on a 64-bit system with 32-bit unsigned integers. No third-party libraries or downloaded data are required. The first command runs the proof of §6. The second runs the separate search. Each generates and audits the root list before partitioning it among the requested number of workers.

```sh
python3 -I -B reproduce.py --jobs 3
python3 -I -B reproduce.py --crosscheck --jobs 3
```

A shorter test runs only the root enumeration, the orbit audit and the order 19 positive control.

```sh
python3 -I -B reproduce.py --audit-only
```

The SHA-256 of the generated list with LF line endings is `3db99d3791d7361c855d6bbad9e1349eaf2afefe4d63bc0b7d4f8f55a4495cb5`. The script compares the digest, parses the search totals and treats any survivor or failed check as an error. The two implementations share the generated and audited list, so the root audit is part of both calculations.

The proofs and programs are provided as an AI-assisted research draft. They have not undergone independent peer review or formal verification. We make no priority claim.
