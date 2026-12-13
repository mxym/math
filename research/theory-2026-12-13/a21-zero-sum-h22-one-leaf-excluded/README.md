# Zero sum with 22 H-endpoints: excluding the one-leaf profile

**Theorem.** Let 44 even binary words of length 21 and minimum distance at least ten have exactly four unordered pairs at distance twenty. Delete those eight endpoints, leaving $Z$. Suppose its ordinary sign rows sum to zero and it has $E\le25$ unordered pairs at distance twelve. The following is impossible: **22 endpoints of pairs at distance eighteen, with the other fourteen rows having degrees $3^7,2^6,1^1$ in the graph of distance-sixteen pairs.**

This proof does not treat the profile $3^6,2^8$, exclude all cases with 22 such endpoints or improve the overall code-size bound. No fixed value of the column energy is required. The argument is analytic. The optional **sh replay.sh** checks its elementary arithmetic and the path partitions in Python 3.10+ with assertions enabled. It does not rerun prior theorems.

## 1. Local inputs

Within $Z$ call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. All unqualified degrees and neighbours refer to arms. Let $H$ comprise the H-endpoints. By the triangle perimeter bound 42, H-pairs are disjoint and no arm meets one. For a vertex $v$ write $q_v,p_v$ for the contact and mark degrees. By dotting with the zero sum we have
$$
 q_v=14-3\deg(v)-4[v\in H]-2p_v .
$$
Assume the indicated profile, with $T$ the seven cubics and $L$ the six degree-two rows (K-rows) and one leaf. Write $A,x,B$ for the sums of mark degrees on $H,T,L$. Summing the identity with total arm degree 34 gives
$$
 A+x+B=157-E=132+\Delta,\qquad\Delta=25-E\ge0.
$$

Use these previous results, in their local ranges:

* By 64cf6c2b33992927a8bc20a21bc3a3cef58dff4a, $A\le93$ for these assumptions. By 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa Section 4 and its inputs each H-pair has at most nine incident marks. For any set $D$ exterior to an H9 anchor (a nine-mark pair and its nine marked rows), $\sum_{v\in D}(q_v-2)-c(D)\le E-23\le2$, where $c(D)$ counts the contacts within $D$.
* Write $l_v$ for the number of neighbours of a cubic $v$ in $L$. Then $p_v\le l_v$. For $p_v\ge2$ this is Four108 Section 2 at d4bf565dc8279714fbfb5506d689b38e16950fa1. For $p_v=1$ use the full marked cubic test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec Sections 1–2, valid at $E\le30$ with four deleted pairs. These local bounds are also recalled in 382b022fe84438ca5c4f629f1bc367090321a2de Section 1.
* A TT4 is a K-row with four marks and both neighbours cubic. Call it regular if the two **other** neighbours at each of those cubics all have degree two or three. Put $r_v=l_v-p_v$, and
$$
 \kappa_v=
 \begin{cases}
 0 &r_v=0,\\
 1 &r_v=1,\ l_v\ge2,\\
 2 &\text{otherwise}.
 \end{cases}
$$
  For a regular TT4 its two cubic neighbours supply weights summing to at least two. This is the local implication of eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1: two zeros are forbidden by its Section 1 inputs, a zero and a one by the local theorem at 7eef29a (archive SHA-256 c9c1d5169c0eb74d5343d19ebca5745ad1dece8fdded3798c6f5eb07cf627a8b). That global weight count for **no leaves** is not applied here. As in 382b022f… Section 1, the two local restrictions require the four other neighbours to have the indicated degrees; we explicitly charge nothing on a root with the leaf among them. Distinctness also follows from no triangles or squares through a cubic: a triangle of arms violates the perimeter bound, and an arm square has diagonals of distance ten and zero sum of its four sign vectors, forcing total defect $(d-10)/2$ of just one from every outside vertex to the four.

## 2. The coarse inequality forces five H9

Write $l=\sum_T l_v$, $r=\sum_T r_v=l-x$, $R=\sum_T l_v\kappa_v$, and let $n_4$ count all TT4, regular or not. The number of exterior arm slots of $L$ available to cubics is at most $6\cdot2+1=13$, so $l\le13$. The mark capacities of a K-row and a leaf from Section 1 are four and five respectively. Hence $B\le29$ and
$$
 x\ge103+\Delta-A,\qquad r\le A-90-\Delta.
$$
At least $l-7$ of the K-rows have both neighbours cubic: otherwise each of seven rows could take one incidence plus an extra one only at these double neighbours, giving fewer than $l$ incidences. At most $29-B$ K-rows have fewer than four marks, because each such row loses a unit of the total mark capacity. Consequently
$$
 n_4\ge l-7-(29-B)=r+96+\Delta-A.
$$

Each cubic contributes to at most $l_v$ roots. A nonregular TT4 must be adjacent to the unique neighbour of the leaf, which must be cubic for such an exception. There are at most two such roots. Since $l_v\kappa_v\le3r_v$, we have
$$
 n_4\le R/2+2\le3r/2+2 .
$$
Combining gives $188+2\Delta-2A\le r\le A-90-\Delta$, i.e. $3A\ge278+3\Delta$. By $A\le93$ this forces $\Delta=0$ and $A=93$. Among eleven H-pairs there are at least **five H9**, since eleven eights total only 88 and no pair exceeds nine. Also $n_4\ge r+3$.

## 3. Paths and the leaf charge

A cubic has $q_v=5-2p_v$ so $p_v\le2$ and $p_v=0$ is impossible by the singleton exterior bound. Thus $l_v\ge1$: within $T$ the maximum degree is two. Every vertex of degree two within $T$ has $l_v=1$ and hence $p_v=1$. No three consecutive cubics on a path can all have one mark. Their total mark degree is three, so at least one of the five H9 anchors misses all three. They have no internal contacts since the outer rows are siblings at distance ten (incident arm agreement five-sets are disjoint). Thus the exterior inequality would give $3(3-2)\le2$.

This excludes cycles and leaves only paths with at most four vertices, including isolates. There are $(21-l)/2$ edges on $T$ and so $(l-7)/2\le3$ components. Two isolates would leave at least five vertices for at most one other path. Thus there is **at most one isolated cubic**, where isolation refers only to $T$.

On every nonisolated cubic, $l_v\le2$ and $l_v\kappa_v\le2r_v$. The sole possible isolate has $l_v=3$ and $p_v=1$ or 2, giving $l_v\kappa_v=6$ or 3 respectively, at most $2r_v+2$.

* If the leaf does not neighbour a cubic isolated in $T$, there is at most **one** nonregular TT4. Indeed, if its neighbour is cubic then that cubic has at least one cubic neighbour and has already used one incidence on the leaf itself. Thus $n_4\le R/2+1\le r+2$.
* If the leaf neighbours an isolated cubic, there are at most **two** nonregular TT4. In counting regular TT4, **omit every incidence of this isolated cubic**: each of its remaining two neighbours, if a TT4, has the leaf as a grandchild, and the leaf itself is not a K-row. The other cubics supply total weight at most $2r$ to regular TT4. Thus again $n_4\le r+2$.

Each alternative contradicts $n_4\ge r+3$, proving the theorem.

Reproduction archive: `binary-a21-zero-sum-22-one-leaf-20261213.zip`, SHA-256 `9653a1be10de30817afa0528cb3c488874fa49b79051cb807db091e11fe8c125`.
