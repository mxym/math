# Constructing a tree aggregation for the Clifford-winding bins

The [mixed winding normal form](FactorCliffordWinding.md) has polynomial-time access to any supplied character, but there can be exponentially many characters and [point queries alone cannot always retrieve the desired value](FactorWindingPhysicalQueryBound.md). After the [Gaussian label marginal](FactorWindingTrellis.md), the coefficients can instead be aggregated exactly on a **computed tree of cuts**, not a supplied order. This gives a deterministic simulation criterion at the original decision normalization.

## 1. Input and guarantee

Let \(A=a_0+V\subseteq\mathbb F_2^M\) be the explicit nonempty affine support of the Gaussian label marginal, and let \(Q\) be its explicit mod-four Clifford quadratic: arbitrary linear coefficients and even cross coefficients in affine binary coordinates on \(A\). Write \(F(z)=1_A(z)i^{Q(z)}\). The winding bins have the form
\[
 B_s=\gamma\sum_{z\in\mathbb F_2^M:\,\sum_j b_j z_j=s\bmod8} F(z),
               \qquad s\in\mathbb Z_8 ,                         \tag{1}
\]
with explicit integers \(b_j\bmod8\), and explicit exact scalar \(\gamma\) in a fixed cyclotomic field. For the paired quantum path reduction \(\gamma=2^{-h}\kappa\); here it is retained exactly. An empty \(A\) gives zero. The same algebra applies if one imposes an affine accepting-outcome condition in the paired path before computing the marginal instead of inserting a Pauli readout sign.

For a set of label positions \(S\), let \(f(S)\) be the base-two logarithm of the complex matrix rank of \(F\) with rows indexed by \(z_S\) and columns by \(z_{\bar S}\). A branch decomposition is a subcubic tree with a leaf for each label position, of width \(\max_e f(S_e)\) for its induced cut sets. Let \(k\) be the minimum such width. Then all eight bins in (1) are computed **exactly** in deterministic \(2^{O(k)}\operatorname{poly}(L)\) bit time, where \(L\) is the explicit input length. No tree, ordering, or value of \(k\) must be supplied. The \(M\le1\) case is immediate. There is no dependence on inverse \(|\gamma|\), on the number of physical characters, or on the normalization cost of an absolute-error product-phase estimator.

In particular the original circuit decision is in deterministic polynomial time on any explicit family with \(k=O(\log L)\) for this marginal. This is not a claim that a suitable compiler is known for all circuits. Below is a family with such logarithmic minimum tree width but with no logarithmic linear ordering as in the preceding trellis criterion.

## 2. The connectivity function and representatives

For any cut \(S,\bar S\), let \(V_S\) and \(V_{\bar S}\) be the directions of \(V\) supported on just their named side. Let \(w=\dim V-\dim V_S-\dim V_{\bar S}\), and let \(c\) be the rank of \(B_Q|_{V_S\times V_{\bar S}}\), where \(2B_Q\) is the polarization of \(Q\). By the same coset calculation as for a prefix, \(f(S)=w+c\), computed by binary elimination. The joint affine space is partitioned into \(2^w\) disjoint row-and-column blocks, with a representative \(a\) in each. In such a block \(F(a+u+v)\), \(u\in V_S,v\in V_{\bar S}\), is a nonzero row phase times a nonzero column phase times \((-1)^{B_Q(u,v)}\).

This also proves two additional needed facts.

* **Flat Schmidt spectrum.** In each block the \(2^c\) distinct row characters are orthogonal and repeated equally often. Thus the \(2^{w+c}\) nonzero squared singular values of \(2^{-\dim V/2}F\) are all \(2^{-(w+c)}\). The entropy of the normalized pure amplitude tensor on cut \(S\) is exactly \(f(S)\). Strong subadditivity therefore implies \(f(S)+f(T)\ge f(S\cup T)+f(S\cap T)\), and purity gives symmetry. Also \(f(\varnothing)=0\) and every singleton value is at most one.
* **Accessible row and column bases.** For each block, choose a complement to the kernel of the map \(u\mapsto B_Q(u,\cdot)\) on \(V_S\), and a complement for the analogous map on the other side. Representatives of those complements give \(2^c\) rows and \(2^c\) columns spanning the respective spaces in the block. No search through all assignments is needed: compute the complements and the coset representatives by binary elimination, then enumerate only the \(2^{w+c}\) chosen rows and columns. The matrix on these rows and columns is invertible.

Apply [Oum and Seymour's branch-decomposition approximation, Corollary 5.4 and its proof](https://web.math.princeton.edu/~pds/papers/rankwidth/paper.pdf) to this explicit integer connectivity function. For a tested width \(b\) the algorithm either certifies \(k>b\) or returns a tree of width at most \(3b+1\). The fixed-parameter statement can be made uniform here: the proof searches all partitions of sets of size at most \(3b+1\), with polynomial-time submodular minimization for each partition and polynomially many extensions. Counting these partitions gives \(2^{O(b)}\operatorname{poly}(L)\) bit time (the function values here are at most \(M\)). The function evaluation is local binary linear algebra, not access to an external oracle. Try \(b=0,1,2,\ldots\) until a tree is returned. It must be returned by \(b=k\), so the total search time is \(2^{O(k)}\operatorname{poly}(L)\).

## 3. Exact aggregation on the found tree

Root the tree at a subdivided edge so every internal node has two children. For the set \(S\) of leaves below a node, choose the representative row assignments \(R_S\) and column assignments \(C_S\) of Section 2, and put
\[
   U_S(x_S,j)=F(x_S,C_S[j]),\qquad D_S=F(R_S,C_S).
\]
Here \(U_S\) is conceptual; only its representative data and requested entries will be formed. The matrix \(D_S\) is square and invertible of size \(2^{f(S)}\).

For a node with children \(P,Q_0\) and a given \(j\), regard \(F(x_P,x_{Q_0},C_S[j])\) as a matrix in \(x_P,x_{Q_0}\). Each column is in the column space of \(U_P\), and each row is in the transpose of the column space of \(U_{Q_0}\), because fixing the complementary positions gives a column of the corresponding flattening. Consequently it has an expansion
\[
 F(x_P,x_{Q_0},C_S[j])=
       \sum_{a,b} E_j(a,b)U_P(x_P,a)U_{Q_0}(x_{Q_0},b).
\]
The coefficients are exactly
\[
                  E_j=D_P^{-1}F(R_P,R_{Q_0},C_S[j])D_{Q_0}^{-\mathsf T}.
\]
This follows by restricting the expansion to the sampled rows. It constructs the required tree tensors without knowing the full matrices \(U_S\), and uses only exact samples of the affine support and phase.

To evaluate any of the eight Fourier sums \(\widehat B_\ell=\sum_s\zeta^{\ell s}B_s\), \(\zeta=e^{i\pi/4}\), attach the two-entry weight \(z_j\mapsto\zeta^{\ell b_j z_j}\) at each leaf. A node message for \(j\) is the corresponding partial sum of \(U_S(\cdot,j)\) against the product weights. The displayed expansion computes it by contracting its two child messages with \(E_j\); at the root there is only one column (empty complement), so multiply by \(\gamma\) to get \(\widehat B_\ell\). The fixed eight-point inverse gives (1). We use the general tree/Schmidt-width principle of [Van den Nest, Dür, Vidal and Briegel](https://arxiv.org/abs/quant-ph/0608060); the sampling formulas above execute it directly on the affine-quadratic winding marginal, retaining the phase and scalar.

All explicit dimensions are \(2^{O(k)}\). The matrices inverted before the product weights have entries \(0,1,-1,\pm i\). Their determinants and inverse numerators have bit length \(O(D\log(D+1))\) for size \(D\) by Hadamard's bound, in Gaussian rational coordinates. One may use one rational common denominator per inverse (the squared modulus of its determinant suffices). Each child inverse is used at one parent, so the product of the denominators across the tree still has \(2^{O(k)}\operatorname{poly}(L)\) bit length. In the expanded product-sum the number of terms has logarithm \(O(M(k+1))\), and each term is a product of only \(O(M)\) local sampled phases and bounded-bit inverse entries. Thus exact arithmetic in the fixed cyclotomic field, including the known \(\gamma\), obeys the same bit bound. There is no precision cost proportional to a path normalization factor.

## 4. A separation from every linear layout

For a full-support quadratic graph phase \((-1)^{\sum_{ij\in E(G)}z_i z_j}\), the cut function \(f(S)\) is exactly the binary rank of the crossing adjacency matrix. Let \(T_h\) be the complete ternary tree of height \(h\), and let \(b=\lceil\sqrt h\rceil^2\). Replace every tree vertex by a block of \(b\) vertices of a simple constant-degree edge-expander, and every tree edge by the coordinate-wise matching between its two blocks. One can take the simple graph obtained by deleting loops and replacing parallel edges by single edges of the \(b\)-vertex Margulis–Gabber–Galil expander, preserving a constant edge expansion since degrees and multiplicities are bounded. This uses the classical [Gabber–Galil expander construction](https://doi.org/10.1016/0022-0000(81)90040-4). Write \(N=b|T_h|\).

A branch tree follows the base tree: at each tree vertex put a small subcubic tree of leaves for its \(b\) vertices and connection ports to the neighboring parts, and splice corresponding connection ports. Across any edge of this tree, either the only crossing graph edges are one matched block-to-block set, or all crossing graph edges touch one block. In the latter case the crossing adjacency matrix is supported on the rows and columns belonging to that block, with their **total** number at most \(b\). Thus the tree width is at most \(b=O(\log N)\).

For the lower bound, first note that every vertex ordering of \(T_h\) has a prefix with at least \(h\) crossing tree edges. For \(h=1\) this follows from connectivity. For \(h>1\), inherit the order on each of the three height-\(h-1\) subtrees, and mark a time in the original order when its internal prefix has at least \(h-1\) crossing edges, with vertices on both sides. Choose the cut immediately after the last processed vertex of that internal prefix so the three marked times are distinct. At the median marked time, one of the other subtrees has a processed vertex and the third an unprocessed vertex. Their connecting path avoids the median subtree and contains a crossing edge, producing \(h\) in total.

Now fix any ordering of the \(N\) graph vertices, and order the base blocks by the time they first reach \(\lceil b/2\rceil\) processed vertices. Use the global cut at the block prefix just obtained. For each crossing base edge whose endpoints both have processed proportions outside \([1/4,3/4]\), its matching has at least \(b/2\) crossing edges. Otherwise one endpoint block has processed proportion in \([1/4,3/4]\), and expansion gives \(\Omega(b)\) crossing internal edges in it. At most four base edges charge one such block. Hence the graph has \(\Omega(bh)\) crossing edges at this cut. The maximum degree \(\Delta\) is constant. Greedily taking a crossing edge and discarding all edges incident to either endpoint's neighbors costs at most \(2\Delta^2\) edges per choice and leaves an induced matching in the crossing bipartite graph. Its rows and columns give an identity submatrix of size \(\Omega(bh)\). Thus every linear order has width at least \(\Omega(bh)=\Omega(\log^2 N)\).

For a physical appearance of this marginal, start on zero, apply all \(H\)'s, one positive \(T\) per wire and the graph \(CZ\)'s, then all \(H\)'s, and ask for the probability of the all-zero event. The matched terminal labels are fixed to zero; the ket and bra marked bits \(x,y\) remain independent, with marginal \((-1)^{q_G(x)+q_G(y)}\), winding \(|x|-|y|\), and scalar \(2^{-2N}\). Each copy has the above width, and their disjoint union has logarithmic branch width and superlogarithmic minimum linear width (restrict any ordering to one copy). This example concerns exact aggregation of an ordinary accepting-event probability; the all-zero event is not promised to have constant probability on these examples.

## Scope and replay

The algorithm supplies a positive answer to the **aggregation and layout retrieval** questions when a specific output-dependent cut-connectivity parameter is small. There is no proven bound on the minimum such parameter across rewrites of a general BQP circuit. Finding a uniformly gap-preserving rewrite with such a bound, or an aggregation method not requiring it, remains unresolved.

Run the companion verifier in normal mode for exact affine-quadratic representative, tree-sum and small width-witness checks.
