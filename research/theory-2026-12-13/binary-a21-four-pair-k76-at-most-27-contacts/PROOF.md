# Exactly four distance-20 pairs and column energy 76: at most 27 contacts

**Conditional theorem.** Consider 44 even binary words of length 21 and minimum distance at least ten, with exactly four unordered pairs at distance twenty and column energy $K=76$. Remove those eight endpoints, leaving $Z$. At most **27 unordered** pairs in $Z$ have distance twelve. This does not exclude 44 words, or even this energy.

## 1. The joint norm test

Use the notation and results of **No two incident edges between full marked cubic vertices** Sections 4–5 (commit 83d293ff427f01b02d1cec1b6611e707c1ade5b9, README SHA-256 7629f9d858ae4cd187483f6fe108edfac4583c45d2cd1addf225c2eb2ae6d8cc). Thus $K=\sum_{j<l}P_{jl}^2$ where $U^\top U=44I+2P$ for the full sign rows with a positive constant column adjoined. Between distinct ordinary sign rows $D=(d-10)/2$ is the defect; defects one through four give contacts, marks, arms and H-pairs. Let $E$ be the number of contact edges in $Z$, and $q=2E$. We already have $E\le30$ by that paper, so test $E=28,29,30$.

The script takes exactly the same initial count and class-norm screen as there, with this change: at $E\le30$ there is no marked full cubic vertex, by the four-pair local full-root test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec (the contact criterion is independent of the old energy). Therefore the cubic mark degree sum $x$ is at most $l$, the number of arms from cubic to noncubic vertices, by Four108 Section 2. Use this in place of the previous matching and adjacency bounds. Keep the physical cap of ten marks per H-pair.

Off the $h$ H-endpoints, let $T$ comprise the $t$ cubic vertices, and $B_0$ the other $n=36-h-t$ vertices. The screen already includes upper bounds TT and BB on the squared norms of their respective sums of ordinary sign rows. The dot product of the two sums is at most
$$
\mathrm{TB}=tn-12l
$$
since each arm contributes $-11$ instead of the baseline one, and all other products are at most one. If TB is negative, Cauchy requires $\mathrm{TB}^2\le\mathrm{TT}\cdot\mathrm{BB}$. The original counts at $E=30,29,28$ are $0,0,14$. Of the fourteen, thirteen fail the joint test; the only remaining line has $h=36$, $E=28$ and $e=\|\frac12\sum_{v\in Z}v\|^2=0$.

## 2. The binary rank obstruction

Suppose this line occurs. Each row in $Z$ has an H-mate and hence no arm. The row product with $\frac12\sum_Z v=0$ is $20-4p_v-2q_v$, where $p_v,q_v$ are mark and contact degrees in $Z$, so **all contact degrees are even**.

Let $G$ be the simple contact graph on these 36 words. In this section all ranks are **binary**, not ranks of ordinary sign Gram matrices. The ambient label space is $\mathbf F_2^2$ plus the even-weight subspace of $\mathbf F_2^{21}$, of total dimension 22. Use
$$
 \lambda_x=(1,|x|/2\bmod2,x),\quad
 B((b,c,x),(b',c',x'))=bb'+bc'+cb'+x\cdot x'.
$$
The form is nondegenerate: the two-dimensional block is nonsingular and the all-one vector perpendicular to the even-weight space is not itself even. Between labels it gives $1+d(x,y)/2$ modulo two. As the only distances are ten, twelve, fourteen and eighteen, the binary Gram matrix is $M=I+\operatorname{Adj}(G)$. Put $\rho=\operatorname{rank}M$, let $L$ be the label span and $d_0=\dim(L\cap L^\perp)$. Then
$$
 \rho=\dim L-d_0\le22-2d_0.
$$
Equal rows give a nonzero difference of distinct labels in the radical; three equal rows give at least two independent such differences.

**Component rank.** A connected component of order $n$, size $m$ and binary block rank $r$ satisfies $r\ge n-m/2$ except for isolated edges and triangles (Four100 Section 5.1). To recall the proof, this is automatic for $m\ge2n-2$. Otherwise remove at most one endpoint of every edge outside a spanning tree and trim to an induced forest of exactly $n-(m-n+1)=2n-m-1$ vertices. A bipartition shore gives an identity submatrix. Failure thus requires a forest on $2r$ vertices with shores of size $r,r$. The first shore gives a basis of Gram columns, so all entries of the block are the dot products of the corresponding columns restricted to that shore, by the Schur complement. Across the forest, the $r$ opposite columns have odd weights and pairwise even intersections; no two of them meet twice because the forest has no square. Thus they are the $r$ distinct unit vectors. Each unit vector occurs twice in the forest. Join the $r$ units to the $\beta=m-n+1$ remaining vertices according to their supports in this representation. The incidence graph is connected because any edge between two remaining vertices needs a common unit. Hence there are at least $r+\beta-1$ incidences, each giving two original edges. Counting also the forest edges gives $2r+2\beta-1=m\ge r+2(r+\beta-1)$, forcing $r\le1$. A connected block of rank one is complete, and only the edge and triangle violate the bound.

**Equality.** If $r=n-m/2$ and $r\ge2$, the same forest has $2r-1$ vertices. Its shores must have sizes $r,r-1$, as no shore is larger than the rank. The $r-1$ opposite columns have odd weights and disjoint supports inside $r$ positions; all are unit vectors (an upgrade adds at least two). Each therefore gives two identical rows of the **entire component**, by the same Gram representation. At rank one equality permits only an isolate or $K_4$, the latter also having identical rows.

There is no isolated edge since all degrees are even. If there are no triangle components, $\rho\ge36-28/2=22$. Equality everywhere is necessary, but any nontrivial component then gives repeated rows, so $d_0\ge1$ and $\rho\le20$, a contradiction.

If there are $z>0$ triangle components, then $d_0\ge2$, so $22-z/2\le\rho\le18$ and $z\ge8$. Nine triangles leave one edge, impossible with all degrees even; ten exceed the budget. Eight leave four edges. Every finite simple even graph decomposes into edge-disjoint simple cycles by successively removing a cycle from any nonempty component. Each uses at least three edges, so the only four-edge possibility is one four-cycle and isolates. The four-cycle block has rank four: $M=J+P$ for all-ones $J$ and the permutation $P$ interchanging opposite vertices; $M^2=I$ over $\mathbf F_2$. It strictly exceeds the component lower bound of two. This contradicts $\rho\le18$ and proves the theorem.

## Reproduction

Run **sh replay.sh** with Python 3.10+, assertions enabled, sha256sum and cmp. All fourteen rows before the new test and their three norm bounds are included.
