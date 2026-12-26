# There are exactly two anti-prism Steiner triple systems of order 21

**Yongxian Zhang** · AI-assisted research draft · [中文摘要](README.md) · [Reproduction script](reproduce.py)

A Steiner triple system on $v$ points, written $\operatorname{STS}(v)$, is a family of triples called blocks in which each unordered pair of distinct points occurs once.

A **prism** consists of the following six blocks on nine distinct points.
$$
 \{x,y,a\},\quad \{y,z,b\},\quad \{z,x,c\},
 \qquad
 \{x',y',a\},\quad \{y',z',b\},\quad \{z',x',c\}.
$$
A system containing no prism is **anti-prism**. Other blocks on these nine points do not affect the definition.

**Theorem.** Up to isomorphism there are exactly two anti-prism $\operatorname{STS}(21)$s. Both are obtained from three Fano planes by including the triples having one point in each plane whose three coordinates sum to zero modulo seven. Their automorphism groups have orders 882 and 294.

[Erskine and Griggs, §4](https://oro.open.ac.uk/98860/1/STS21.pdf#page=8) found two such systems among those with nontrivial automorphisms. The theorem gives a negative answer to their [Question 7](https://oro.open.ac.uk/98860/1/STS21.pdf#page=12) in [Discrete Mathematics (2024)](https://doi.org/10.1016/j.disc.2024.114158). We establish directly the existence, prism avoidance, and automorphism counts for two models. An exhaustive computation with **no symmetry assumption** gives the upper bound by counting labeled systems. The question of avoiding a grid is separate.

## 1. A local description of the obstruction

A partial system is a collection of blocks in which each pair occurs at most once. Write $x*y$ for the third point in the block containing $x,y$ whenever it exists. A triangle consists of three distinct points $x,y,z$ for which all three products
$$
                        x*y,\quad y*z,\quad z*x
$$
exist and $\{x,y,z\}$ is not a block. Its **core** is $\{x,y,z\}$ and its **outer set** consists of the three products. The partial system property implies that all six points are distinct.

**Lemma.** A prism exists precisely when two triangles with disjoint cores have the same outer set.

*Proof.* The displayed prism has precisely such a pair of triangles. Conversely, in two such triangles the outer points can be matched by ordering the cores suitably, since every permutation of the three edges of a triangle is induced by a permutation of its vertices. The two cores and the common outer set are pairwise disjoint. Their six blocks give a prism. $\square$

## 2. Two explicit systems

Use the point set $\{0,1,2\}\times\mathbb Z_7$. In layer $i$, take all seven translates of
$$
                 \{0,\epsilon_i,3\epsilon_i\},
                 \qquad \epsilon_i\in\{1,-1\}.
$$
Include every cross-layer block $\{(0,x),(1,y),(2,z)\}$ with $x+y+z=0$. The six ordered differences within $\{0,1,3\}$ are all six nonzero residues. Thus the translates cover the pairs within each layer exactly once. The sum condition covers each pair between layers exactly once.

We use the sign lists $(1,1,1)$ and $(1,1,-1)$. Both give anti-prism systems. To see this, separate triangles according to the layers of their core points.

* If all three lie in one layer, so do their outer points. Two disjoint cores on the same outer set would require nine points in this layer.
* If all three lie in different layers, their outer points also occupy different layers. With core coordinates $x_i$ and $s=x_0+x_1+x_2$, the outer coordinate in layer $i$ is $x_i-s$. The sum of the outer coordinates is $-2s$, so the outer set determines $s$ and then every $x_i$.
* If two lie in layer $i$ and one in layer $j$, the outer set consists of one point in layer $i$ and two in the remaining layer $k$. This identifies $i,j,k$. Write $d$ for the coordinate of the outer point in layer $i$, and order the other two outer coordinates as $e,f$. Write the core coordinates in layer $i$ as $a,b$ in the corresponding order, and the one in layer $j$ as $c$. Then $e=-a-c$ and $f=-b-c$, so $b-a=e-f$. For a fixed nonzero difference $\delta$, the completion of the pair $a,a+\delta$ in the layer has coordinate $a+h_\delta$ for a constant $h_\delta$ by translation invariance. Thus $d$ determines $a$, then $b$ and $c$. Reversing $e,f$ merely exchanges $a,b$.

The three cases have different layer multiplicities in their outer sets. The lemma now excludes a prism.

## 3. The two automorphism orders

In either model the three layers are exactly its subsystems of order seven. In fact a subsystem meeting two layers must meet all three. Fixing one of its points in one layer gives, by taking products, a bijection between its intersections with the other two. Hence the three intersection sizes agree. Seven is not divisible by three.

An isomorphism between the models, or an automorphism of either, must permute the layers. After accounting for that permutation, let the three coordinate maps be $f_0,f_1,f_2$. Then
$$
                   f_0(x)+f_1(y)+f_2(-x-y)=0.
$$
The constants $u_i=f_i(0)$ add to zero. Subtract them and set $y=0$, then $x=0$. The first two normalized maps both equal $g(t)=-f_2(-t)+u_2$. The equation gives $g(x)+g(y)=g(x+y)$, so $g(t)=\lambda t$ for some nonzero $\lambda$ in $\mathbb Z_7$. All three coordinate maps therefore have the form $f_i(t)=\lambda t+u_i$.

Multipliers $1,2,4$ take $\{0,1,3\}$ to a translate of itself. The other three nonzero multipliers take it to a translate of $\{0,-1,-3\}$. The two translation orbits are disjoint, as is seen by listing the translates containing zero. Thus the three signs must be preserved together or reversed together. The two models cannot be isomorphic. For an automorphism of either one they must be preserved, since there are three layers. The first model admits all six layer permutations, and the second only the two preserving its distinguished layer. All allowed maps do give automorphisms. The orders are consequently
$$
                         6\cdot 3\cdot 7^2=882,\qquad
                         2\cdot 3\cdot 7^2=294.
$$

## 4. Rooted enumeration

Fix a block $A=\{18,19,20\}$ on the labeled point set $\{0,\ldots,20\}$. Each of its three points lies in nine further blocks. Omitting that point gives a perfect matching on the other eighteen points. These matchings are edge-disjoint. Their ordered triple is called a root. We identify roots under permutations of the eighteen points and global permutations of the three colors, corresponding to permutations of $A$.

For clarity, the root enumeration and its audit use the same source files as the [separate computation for 3-existential closure, §§3–4](https://github.com/mxym/math/blob/cd963509c93ab374f9e1eed86a46d2cc79c1170e/research/steiner-21-existential-closure/proof.md#3-enumerating-the-roots). Only the matching classification is shared. No condition on the block intersection graph is imposed here.

* [roots.cpp](../steiner-21-existential-closure/roots.cpp) lists every type of union of the first two matchings as alternating even cycles of length at least four, and generates every third matching avoiding their edges. After quotienting by the symmetries of the first two matchings, it uses colored breadth-first traversals of the connected components to identify the orbits under all six color permutations.
* [audit.cpp](../steiner-21-existential-closure/audit.cpp) checks validity and distinctness separately. For each color order it normalizes the first two matchings to cycles in order of increasing length, trying all orders of equal cycles and all starting points in each. Among these labelings it minimizes the list of lengths followed by the third matching. Equal minima characterize isomorphic roots. The number of labelings attaining the minimum is the stabilizer order $s_R$.
* For a cycle type $L$ with $e_k$ cycles of length $k$, put $b_L=\prod_k k^{e_k}e_k!$. There are $18!/b_L$ ordered labeled pairs of matchings of this type, since each cycle admits exactly $k$ choices of the starting point with the color order fixed. Independently count the possible third matchings $g_L$ by removing the least remaining point with each permitted partner in turn, counting one matching on the empty set. The audit checks the exact identity
$$
                  \sum_R\frac{6\cdot18!}{s_R}
                    = \sum_L\frac{18!}{b_L}g_L
                    = 8\,112\,729\,590\,064\,978\,278\,400.
$$

The left side counts all labeled triples in the disjoint orbits found, while the right side counts every labeled triple. Hence all orbits are covered. There are 219,104 representatives.

## 5. Counting all completions

The 28 fixed blocks of each root leave $153-27=126$ uncovered pairs. The program [search.cpp](search.cpp) inserts the fixed blocks, checking for prisms at each step. For each surviving root it takes the lexicographically first uncovered pair and tries every third point whose two incident pairs are still unused. A branch terminates if it creates a prism. At depth 42 all pairs have been used. Every valid completion specifies exactly one next block at each step, so it contributes exactly once.

When a block $\{x,y,z\}$ is inserted, every new triangle has an edge on that block. For the edge $x,y$ we try all points $w$ outside the block for which $w*x$ and $w*y$ were already defined. The new core is $\{x,y,w\}$ and the outer set is $\{z,w*x,w*y\}$. We also use the other two possible edges. Two methods check the lemma.

1. Maintain a list of earlier cores for each outer set and test these for disjointness. Undo the new entries on backtracking.
2. Look directly for an earlier triangle with the same outer set $\{a,b,c\}$. Try each possible common point $p$ of the two blocks carrying $a,b$ outside the new core and the outer set. Compute $q=p*a$, $r=p*b$ when defined. A disjoint triangle exists if $q,r$ lie outside the new core and $q*r=c$.

The second test uses only blocks present before the insertion. In a prism all six blocks are distinct, so the newly inserted block can occur in only one of its two triangles. This proves the sufficiency of the second test. Both tests give identical counts.

| Quantity | Count |
|---|---:|
| Roots before testing | 219,104 |
| Roots free of prisms in the 28 fixed blocks | 27,009 |
| Calls of the completion recursion | 73,804,391 |
| Roots admitting an anti-prism completion | 3 |
| Completions on the chosen labeled representatives | 24 |

The three successful roots are displayed below as three successive partner maps, with A through R denoting points 0 through 17.

| Partner maps | Completions $c_R$ | Stabilizer order $s_R$ |
|---|---:|---:|
| BADCFEHGJILKNMPORQFCBEDALIHKJGRONQPMDGMAQKBPLNFICJRHEO | 2 | 12 |
| BADCFEHGJILKNMPORQFCBEDALIHKJGRONQPMGMKOIQANERCPBHDLFJ | 6 | 108 |
| BADCFEHGJILKNMPORQDCBARGFIHKJMLONQPECDABJOLQNEPGRIFKHM | 16 | 168 |

For these three rows the reproduction script computes $s_R$ again by trying the six color permutations. After choosing an image for an unmapped point, the images of all its matching neighbors are forced. Propagate until the component is mapped or a conflict occurs, then repeat for any remaining components. This counts every stabilizing permutation just once.

## 6. Comparing labeled counts

Let $N$ count labeled anti-prism systems containing the fixed block $A$. Every such system specifies a unique labeled root. All labeled roots in one orbit have the same number of completions by relabeling, so
$$
   \frac{N}{6\cdot18!}
      =\sum_R\frac{c_R}{s_R}
      =\frac{2}{12}+\frac{6}{108}+\frac{16}{168}
      =\frac{20}{63}.
$$

An isomorphism class with automorphism group of order $h$ has $21!/h$ labelings. Each such system contains 70 blocks. By symmetry the number containing $A$ is $70(21!/h)/\binom{21}{3}$. Its contribution to the same normalized count is $70/h$. Our two nonisomorphic models therefore contribute
$$
                         70\left(\frac1{882}+\frac1{294}\right)
                           =\frac{20}{63}.
$$
They account for the entire count, and any further isomorphism class would contribute a strictly positive quantity. This proves the theorem. $\square$

## 7. Reproduction

Keep the two sibling directories together. The release archive includes the two shared C++ source files. From the directory containing this document, use Python 3.9 or later with a C++20 compiler on a 64-bit system with 32-bit unsigned integers.

~~~sh
python3 -I -B reproduce.py
~~~

The script checks the two explicit systems, generates the roots, audits their orbit count, runs both prism tests, checks the three stabilizers, and verifies the rational identity. The two tests share the branching code. They differ in their detection of a prism. No third-party data or libraries are needed.

This is an AI-assisted computational research draft. It has not undergone independent peer review or formal verification. No priority claim is made.
