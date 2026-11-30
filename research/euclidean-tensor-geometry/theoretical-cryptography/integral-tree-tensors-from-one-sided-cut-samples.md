# Integral tree tensors from one-sided cut samples

A short description of the column spaces along a given dimension tree suffices for exact weighted contraction of an integer tensor, even when no selected pivot is invertible over the integers. The issue is not finding a rational tree interpolation once both crosses are supplied. It is obtaining **integer cores of the same minimal bond sizes**, from only one side of the cuts, with a bit bound uniform in the height of the tree.

## 1. Input, promise, and result

Let $X_i$ be finite sets of sizes $d_i\ge1$ for $1\le i\le n$; their symbols are explicitly indexed. Let $T:\prod_i X_i\to\mathbb Z$ be accessible by exact entry evaluation, with $|T(x)|<2^B$. A rooted full binary tree has one labelled leaf for each $i$. For a node $v$, let $S_v$ be its leaf set, $X_{S_v}=\prod_{i\in S_v}X_i$, and $F_v$ the flattening of $T$ with rows indexed by $X_{S_v}$ and columns indexed by $X_{\overline S_v}$. All product-index re-orderings below are with respect to these labels.

For each nonroot $v$ the auxiliary input is a list $\mathcal J_v$ of $m_v$ **column labels only**. The promise is that their columns span $\operatorname{col}_{\mathbb Q}F_v$. They need not be independent, nested across nodes, or generators of an integral column lattice. Neither row labels, rational ranks, minors, nor local tensor entries are supplied. A list contributes only the encodings of its assignments outside $S_v$, at most $O(m_v\sum_{i\notin S_v}\log_2(d_i+1))$ bits apart from framing.

**Theorem.** From these inputs one can construct an exact tree representation of $T$ on the supplied tree with integer entries and, for each nonroot node $v$, bond size exactly $r_v=\operatorname{rank}_{\mathbb Q}F_v$ for $T\ne0$. The procedure uses at most
$$
 \sum_{\text{leaves }i}d_i m_i+
 \sum_{\substack{v\text{ internal}\\v\ne\mathrm{root}}} r_a r_b m_v
 +r_{a_0}r_{b_0}
 \tag{1}
$$
entry evaluations when $n\ge2$. Here $a,b$ are the children of $v$ and $a_0,b_0$ those of the root. It uses deterministic bit time and space polynomial in the auxiliary input length, $n+\sum_i d_i$, $B$, and the costs of these exact queries. Apart from the entry evaluations, all arithmetic has bit-polynomial cost in those explicit parameters. In particular, a polynomial-time evaluator and polynomial-size lists give a uniform polynomial-bit construction. For $T=0$ use a zero root and size-one bonds; for one leaf read its table.

The same cores allow exact sums
$$
  \sum_{x\in\prod_i X_i}T(x)\prod_{i=1}^n w_i(x_i)
$$
for any explicitly supplied integer leaf weights, including pins, with polynomial bit cost after compilation. The identities also base-change to any commutative coefficient ring. For instance an integer sum modulo a given modulus works even if that modulus is not coprime to any of the selected minors. Minimality of the integer bond sizes does not assert their minimality after reduction in characteristic $p$.

## 2. Recovering the other side of the crosses

Write $V_v=\operatorname{col}_{\mathbb Q}F_v$. At a leaf the candidate rows are all its physical labels. At an internal node with children $a,b$, assume that we already chose row sets $I_a,I_b$ such that the restriction maps $V_c\to\mathbb Q^{I_c}$ are isomorphisms for $c=a,b$. Use the candidate rows $I_a\times I_b$ of $F_v$.

Every column of $F_v$ belongs to $V_a\otimes V_b$. Indeed, after viewing the column as a two-part array, each fibre on the first part belongs to $V_a$ and each fibre on the second to $V_b$, by the definitions of the corresponding flattenings. This puts it in the intersection of $V_a\otimes\mathbb Q^{X_{S_b}}$ and $\mathbb Q^{X_{S_a}}\otimes V_b$, which equals $V_a\otimes V_b$ by any choices of complements. The restriction to $I_a\times I_b$ is injective on that product. The same fibre argument at the root puts the full tensor in $V_{a_0}\otimes V_{b_0}$.

Consequently the sampled rectangle consisting of the candidate rows and $\mathcal J_v$ has rank exactly $r_v$. Select a nonsingular $r_v$-by-$r_v$ submatrix by rational elimination, naming its rows $I_v$, columns $J_v$, and the submatrix $P_v=F_v[I_v,J_v]$. This also proves inductively that $I_v$ gives the required isomorphism. If a sampled rectangle has rank zero, under the promise $T$ is identically zero. The algorithm may return the all-zero network without further queries in that case. Otherwise the query counts are exactly bounded by the rectangles in (1). Row selection has not used any full column.

For the proof define the conceptual matrix
$$
 U_v=F_v[:,J_v]P_v^{-1} .
$$
Its columns form a basis of $V_v$, and $U_v[I_v,:]$ is the identity. The large matrix $U_v$ is **not** constructed at internal nodes. Instead at a nonroot internal node compute the small rational matrix
$$
 C_v=F_v[I_a\times I_b,J_v]P_v^{-1}.
$$
The column-space inclusion and the injective restriction give the conceptual identity $U_v=(U_a\otimes U_b)C_v$. At the root the corresponding rational coordinate column is $c_0=T[I_{a_0}\times I_{b_0}]$. These are standard cross-type identities, derived here to specify precisely what about the supply of pivots is needed.

## 3. Making the cores integral without increasing ranks

For each nonroot node define the full-rank lattice
$$
 \Lambda_v=\{z\in\mathbb Z^{r_v}:U_vz\in\mathbb Z^{X_{S_v}}\}.
$$
Let $H_v$ denote its column Hermite basis, with positive diagonal and the usual reductions. The restriction to $I_v$ is the identity on the coordinates, so $B_v:=U_vH_v$ has columns forming a basis of the **saturated** lattice $V_v\cap\mathbb Z^{X_{S_v}}$. Its quotient in the ambient free lattice is torsion-free (if a nonzero multiple of an integer vector lies in a rational subspace, so does the vector). The quotient is finitely generated and thus free. In particular $B_v$ has an integer left inverse, which is used only for the proof.

At a leaf compute $H_v$ from $U_vz\in\mathbb Z^{d_i}$, using the already evaluated sample rectangle. At an internal node use the known child Hermite matrices to form the small rational matrix
$$
 Q_v=(H_a^{-1}\otimes H_b^{-1})C_v .
$$
Then
$$
 \Lambda_v=\{z\in\mathbb Z^{r_v}: Q_v z\text{ is integral}\}. \tag{2}
$$
In fact $U_v=(B_a\otimes B_b)Q_v$, and $B_a\otimes B_b$ is integral with an integer left inverse (tensor the two left inverses). So integrality of either side implies integrality of the other. Thus the node core $Q_vH_v$ is integral, and the leaf core $U_vH_v$ is integral. The same left-inverse argument says the root core $(H_{a_0}^{-1}\otimes H_{b_0}^{-1})c_0$ is integral because the full tensor is integral. Induction using the displayed identities shows that these cores contract exactly to $T$.

A bond at $v$ of size $s$ in any competing integer representation on this tree would express $F_v$ as a sum of at most $s$ outer products after that edge is cut. The rational rank then forces $s\ge r_v$. Hence the stated integer sizes are simultaneously minimal on the tree. Signed entries are allowed; no assertion for nonnegative factorizations is intended.

## 4. Bit bound and the limit of the interface

For any of the local rational matrices $Q$ in (2), or the leaf analogue $U_v$, take a positive common denominator $D$ and write $A=DQ$. The integrality condition is the small, explicit congruence $Az=0\bmod D$. From a Smith form $UAV=\operatorname{diag}(s_i)$ (with possible rectangular zero rows and columns) the solutions are $z=Vy$ with coordinate $y_i$ a multiple of $D/\gcd(D,s_i)$ for a nonzero diagonal $s_i$, and unrestricted otherwise. Column Hermite form gives the desired lattice basis. This uses the deterministic bit-polynomial normal form algorithms of [Kannan and Bachem](https://doi.org/10.1137/0208040), not normalization of exponentially many rows.

In particular there is no indefinite multiplication of coefficient heights along a branch. The integer columns of $P_v$ lie in $\Lambda_v$ because $U_vP_v=F_v[:,J_v]$ is integral. Therefore
$$
 P_v\mathbb Z^{r_v}\subseteq\Lambda_v\subseteq\mathbb Z^{r_v},
 \qquad |\det H_v|\ \mid\ |\det P_v|.
 \tag{3}
$$
Hadamard bounds the latter determinant by $(\sqrt{r_v}\,2^B)^{r_v}$. Every entry of a column Hermite basis of a full-rank lattice is bounded in absolute value by its index: each positive diagonal divides the product of all diagonals, and the reduced off-diagonals are smaller than a corresponding positive diagonal. Thus $\log_2(1+\|H_v\|_\infty)=O(1+r_v(B+\log(r_v+1)))$ at every depth, directly from the original sampled entries. Inversion and local matrix products use matrices of polynomial dimensions; for $Q_v$ one may take the product of the two child Hermite determinants and the pivot determinant in absolute value as a common denominator. Cofactor bounds and exact elimination on the sampled rectangles give polynomial bit sizes for all small matrices used before each normal form. Weighted sums use an ordinary upward contraction. Even when the weights and cores are signed, each message is bounded in magnitude by the number of internal assignments times the product of the absolute entry bounds of the participating factors and weights; its bit length is polynomial.

Even rank one can need this distinction from unit-pivot interpolation. Take binary modes and $T(x)=\prod_i(2+x_i)$. Every entry exceeds $1$ for $n\ge1$, so no rank-one pivot is a unit over $\mathbb Z$. With the all-zero row and column pivots at each node, $P_v=(2^n)$ and $\Lambda_v=2^{|S_v|}\mathbb Z$: the normalized column products have denominator $2^{|S_v|}$ already at the all-one row. The integral construction still gives the exact sum $5^n$; it can be reduced modulo $2$ even though every chosen pivot would vanish if reduced before interpolation.

Only the **lower** rank witnessed by a nonzero sampled minor is locally certified without the span promise. Generating the supplied column labels or proving that no unobserved column extends their span is not part of this theorem. The lists can be reused for arbitrary weights, since they refer to the original tensor and not to a requested scalar contraction. Neither a small local circuit nor a small output-support bound in an unrelated presentation supplies these lists.

## 5. Relation to earlier results and finite controls

Field-valued reconstruction from nonsingular crosses is classical: see [Oseledets and Tyrtyshnikov](https://doi.org/10.1016/j.laa.2009.07.024), [Dolgov and Savostyanov, Theorem 2](https://arxiv.org/pdf/1903.11554) on exact reconstruction with nonnested crosses on trains, and [Tindall, Stoudenmire and Levy, §3](https://arxiv.org/html/2410.03572v5) on cross interpolation on general trees. Determining a row pivot from a supplied side is also familiar in field cross sweeps. Separately, [Aristote and Petrişan, FoSSaCS 2026, Proposition 5 and Theorem 8](https://link.springer.com/chapter/10.1007/978-3-032-22730-0_2) give PID-weighted tree-automaton minimization and an active-learning interface using equivalence queries, for functions of trees. The finite dimension-tree result here is the saturated **integer** construction using only the supplied spanning column labels, with the per-node determinant index bound (3) giving a depth-uniform bit guarantee. It is not an active-learning result or a claim of new rational cross interpolation.

Exact finite controls used 80 signed or nonnegative integer tensors, with 2 to 6 binary modes and a mix of skew and randomly split trees. They comprised rank-one products, small signed sums of products, and full synthetic tables. Spanning lists for the controls were generated independently from full small flattenings and sometimes intentionally overfilled. For each node we compared the small recursion against the lattice calculated using its full exact $U_v$, checked (3), and tested saturation by the gcd of maximal minors where the matrices were at most $8$ by $4$. All 480 nonroot nodes passed, including 196 with index above one and 327 with redundant list columns. All 1,984 tensor entries and 400 signed weighted sums agreed with direct evaluation. These tests are not needed for the proof.

The entire interface concerns pure exact tensor representations. It does not provide the auxiliary input for any application to an unrelated succinct circuit, or a worst-case contraction bound without it.
