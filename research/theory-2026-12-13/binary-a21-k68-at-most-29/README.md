# An even contact graph cannot realize thirty edges in the all-H case

**Graphical obstruction.** Suppose $Z$ consists of 36 even binary words of length 21, with all distances between distinct words in $\{10,12,14,18\}$. If its distance-twelve graph has only even degrees, it cannot have exactly 30 edges.

**Application.** For a 44-word even binary code of length 21 and minimum distance at least ten, suppose there are exactly four pairs at distance twenty and the column energy is $68$. Remove those eight endpoints. Then the number $E$ of unordered pairs at distance twelve among the remaining 36 rows is **at most 29**. This is only an upper restriction in this branch, not an exclusion of the branch or of a 44-word code.

## 1. The binary labels

Write $G$ for the graph in the obstruction, and suppose it has 30 edges. Put $M=I+\operatorname{Adj}(G)$ over $\mathbf F_2$. On $\mathbf F_2^2$ plus the space of even binary vectors of length 21, set
$$
 \lambda_x=(1,|x|/2\bmod2,x),\quad
 B((b,c,x),(b',c',x'))=bb'+bc'+cb'+x\cdot x',\quad
 Q(b,c,x)=bc+|x|/2\bmod2 .
$$
Here $|x|$ denotes Hamming weight. The forms $B$ and $B'=B+bb'$ are nondegenerate: the two-coordinate blocks are nonsingular and the even subspace is nondegenerate since 21 is odd. The second is the polarization of $Q$, and each label has $Q=0$. On labels $B$ equals $1+d(x,y)/2$ modulo two, hence has Gram matrix $M$.

Let $D$ be the span of all differences of labels corresponding to identical rows of $M$, and $d=\dim D$. Each generating difference has first coordinate zero, and is perpendicular to the label span under both forms. It is singular for $Q$ since two equal rows of $M$ have mutual entry one. Hence $D$ is totally singular. Its projection onto the last 21 coordinates is injective since $(0,1,0)$ is not perpendicular to any label. The label span lies in $D^\perp$ and its radical contains $D$, giving
$$
 \rho=\operatorname{rank}_{\mathbf F_2} M\le22-2d.
$$

## 2. Even components and the gap

For any component of $G$ with $n$ vertices and $m$ edges put $\nu=\operatorname{nullity}(I+\operatorname{Adj})$ on that component and call $m-2\nu$ its gap. The sum of gaps is
$$
 30-2(36-\rho)\le2-4d.
$$
An isolate has gap zero. On a simple cycle the kernel coordinates satisfy the recurrence $w_{i+1}=w_i+w_{i-1}$, of period three. The nullity is two on a multiple of three and zero otherwise. Thus except for a triangle all cycles have positive gap, and the only such cycle of gap at most two is a six-cycle.

Now consider a component which is neither isolate nor cycle. Let $c>0$ be its number of vertices of degree at least four. All others have degree two. Suppress these to give $g$ paths between the high vertices (loops and parallel paths are allowed). Here $g\ge2c$, $n=m-g+c$. Call a path zero if its **edge length** is divisible by three, let $z$ count these, and let $b$ count components of the zero-path graph on the $c$ vertices including isolated ones.

The same recurrence gives
$$
 \nu\le c+z-2(c-b).
$$
Indeed, on a nonzero path the two boundary values determine the interior uniquely. Along a zero path the two boundary values must agree and there is one free parameter, the first neighbour value; the last neighbour value equals that parameter plus the common boundary value. These rules also hold for loops, using the same value at both ends. Thus after interior elimination the system, on boundary values and free parameters, has block form
$$
 \begin{pmatrix}L&C\\ C^\top&0\end{pmatrix}
$$
with $C$ the binary incidence matrix of the zero paths (zero columns for loops). The block $C^\top$ imposes endpoint equalities; $\operatorname{rank} C=c-b$. The rank is at least twice this, since the image of the first group of columns projects onto the image of $C^\top$ in the lower rows, and the second group supplies $\operatorname{rank} C$ independent columns with zero lower projection.

As $m\ge g+2z$, the component has gap at least $g+2c-4b\ge4(c-b)\ge0$. This argument is a parity-specific use of the chain elimination at 8f1456975433c5e978f6df768f03bfa2b45e3a86, here applied to the **contact graph**, independently of any arm graph.

If $d=1$, there are no triangle components (three equal rows give two independent differences). Thus all gaps are nonnegative, contradicting the total $\le-2$.

If $d=0$, again there are no triangle components and every gap is at most two. For a component with $c>0$ this forces $b=c$, so all zero paths are loops. A loop of length three would give identical rows for its two internal vertices. Thus any zero loop has length at least six, upgrading $m\ge g+2z$ by at least three if $z>0$. This would give gap at least three. Hence $z=0$, $\nu\le c$ and $m\le2c+2$. The block rank is
$$
 r=n-\nu\le n-m/2+1=m/2+c-g+1\le2.
$$
There cannot be more than three distinct nonzero binary rows at rank at most two, contrary to a simple graph with a vertex of degree at least four. Only isolates and six-cycles remain, at most one six-cycle by the gap sum. They cannot account for 30 edges.

## 3. The independent-set equality and the three-bit projection

Thus $d\ge2$. The following short sign argument includes the independent-set constraints needed here. If there are 16 independent vertices, the polar matrix of their labels is $I+J$ of order sixteen ($J$ all ones), nonsingular. The signed sum of $(-1)^Q$ on this span is
$$
 \sum_j\binom{16}j(-1)^{\binom j2}=2^8,
$$
since all distinct pairs give polar product one. The ambient signed sum is $2\operatorname{Re}(1+\mathrm i)^{21}=-2^{11}$. By orthogonal decomposition the six-dimensional polar complement has signed sum $-2^3$. It cannot contain a totally singular three-space: that space would be its own perpendicular in the complement, so summing over its cosets would leave just a positive eight. Since $D$ lies there, $d\le2$. A seventeenth independent vertex would give an extra singular vector there perpendicular to $D$, namely the sum of the seventeen labels ($\binom{17}2$ is even). Its first coordinate one makes it independent of $D$, a contradiction. Thus $\alpha(G)\le16$, with equality requiring $d=2$.

An even simple graph decomposes into edge-disjoint simple cycles, by repeatedly removing a cycle from a nonempty even graph. Each length $L$ has a vertex cover of size $\lceil L/2\rceil\le 2L/3$, strictly smaller for $L>3$. The whole graph therefore has a vertex cover of size at most 20 and $\alpha(G)\ge16$. Equality requires every cycle to be a triangle and these triangles to be vertex-disjoint: if two share a vertex their two covers can both use it, saving one. Thus $d=2$ and there are ten disjoint triangles and six isolates.

The 21-bit projection $D'$ of $D$ is now a plane. Every triangle consists of three distinct words in a coset of $D'$ because its rows of $M$ coincide. Its three pair differences exhaust the three nonzero masks of $D'$, all of weight twelve. Each position in their union occurs twice, so this union has size eighteen. Consequently a triangle carries a common three-bit projection on the other positions.

Two triangles cannot have the same projection. Otherwise the cross differences contain a whole coset of $D'$: two three-element subsets in a group of order four intersect after every translation. The four masks in this coset vanish on the three positions, and on each other position exactly two of them have a one. Their average weight is nine, contradicting distance at least ten. Only eight projections are possible for ten triangles. This proves the graphical obstruction.

## 4. Application at column energy 68

Use the previous at-most-30 result at 46d3de6aa99d1935c9b3f5cc36b3f8fd0f5925e6, and its inputs, in particular the corrected arithmetic of eb388120fbd971635f21e202c0d01dfcb9a9fbec. Here $U$ adjoins a column of ones to the 44 sign rows and $U^\top U=44I+2P$, $K=\sum_{i<j}P_{ij}^2=68$. Assume $E=30$. Let $Z$ be the remaining 36 rows. Distances twelve, fourteen, sixteen and eighteen are contacts, marks, arms and H-pairs. H-endpoints have no arms. Let $T$ be the cubic vertices in the arm graph, $l$ the total number of incidences from these to lower degrees and $x$ their mark degree sum. Let $a$ be half the sum of the 36 ordinary sign rows, $e=\|a\|^2$.

In test.py use the unchanged prior.py, SHA-256 680292438dc0ec4231bd0aaf7a76a999c35c6a22fa09654c36a687ca821074ab. It gives 22,813 initial arithmetic lines. At $E=30$ there is **no** marked full cubic by the full84 test of 552d3c6ecdeea26eacda5a246d8b43137ed912ec, Sections 1–2, without thinning. Impose $x\le l$ (45 lines), the original H10 gate and the same three deficiency inequalities with the actual number of marked full cubics zero, i.e. deficit $l-x$. All three remaining lines have $e=0$. The fixed output lists them in the original order $(h,i,j,k,t,f,e,q,l,A,y,x,u,B,R)$.

In two lines there are 24 H-endpoints, eight cubics and four degree-two vertices, $l=8$. The ordinary sign sums $S$ of the cubics and $J$ of the degree-two rows satisfy
$$
 \|S\|^2\le 8\cdot28-24\cdot8=32,\qquad
 \|J\|^2\le4\cdot24=96,\qquad S\cdot J\le32-12\cdot8=-64 .
$$
Indeed each distinct pair has product at most one and each arm lowers this bound by twelve, with $(3\cdot8-8)/2=8$ internal cubic arms. This violates Cauchy since $64^2>32\cdot96$.

In the third line all 36 vertices are H-endpoints. Hence there are no arms and the only possible distances in $Z$ are ten, twelve, fourteen and eighteen. Each sign row satisfies $0=v\cdot a=20-4p_v-2q_v$ for its mark and contact degrees, so the contact graph is even. The graphical obstruction applies. This finishes the conditional bound.

Run **sh replay.sh** with Python 3.10+, assertions enabled, sha256sum and cmp. This checks the new integer screen, not the old local searches. The graphical obstruction is analytic and separate from those inputs.
