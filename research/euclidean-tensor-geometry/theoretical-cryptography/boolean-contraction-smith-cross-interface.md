# Smith crosses versus point access for Boolean tensor contraction

This is an input-format audit of [Theorem D.1 in the 25 October 2026 manuscript *The Exponential Time Hypothesis Is False*](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex). It gives an exact algebraic comparison of two ways to supply a local tensor. It does not alter the contraction recursion, presume that the theorem applies to a succinctly represented graph, or use any application to integer factorization.

## 1. Which input is measured?

In D.1 the graph is bipartite, has at most \(Cs\) Boolean wires, maximum degree at most \(\lceil s^{9/10}\rceil\), and a polynomial number of vertices. The coefficient ring is
\[
R=(\mathbb Z/2^P\mathbb Z)[V]/(V^\ell),\qquad 1\le P,\ell\le Cs.
\]
The graph plus tensor descriptions have total length \(\mathcal L\). Uniformly at **every** vertex and Boolean port index, the local entry must be evaluable in \((s+\mathcal L)^b2^{A s^{9/10}}\) time and \((s+\mathcal L)^b\) space, for fixed constants. Thus local tables need not be expanded: a vertex of degree \(d\) has \(2^d\) index strings but an access query specifies only \(d\) bits, and an entry is \(P\ell\) coefficient bits in the natural dense encoding. By contrast the proof reads a graph of individually available vertices and wires; the statement is not scaled in the bitlength of a circuit that outputs pieces of an exponentially larger graph. The [proof's arithmetic and child descriptions](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex) retain a fixed creation-precision representation for a previously created local tensor, and never build up a nested entry evaluator by composing recursive calls. This explains why the proof charges entry workspace separately. Its conclusion is a deterministic bit bound of \((s+\mathcal L)^{O(1)}2^{O(s/\sqrt{\log s})}\) and polynomial working space under those uniform hypotheses.

In particular, replacing the degree hypothesis by “the local tensor is given by a compact point evaluator and has small tensor-train ranks” requires an additional input condition. Here is an exact sufficient condition at full ring precision and an unconditional distinction in the point-access model. The bounded-degree conversion in §4 is an application of the **stated** D.1 theorem, conditional on its validity; §§2–3 are independent of it.

## 2. Exact scalar Smith crosses

Write \(C_0=\mathbb Z/2^P\mathbb Z\); the scalar argument also applies to a finite chain ring by replacing 2 by a uniformizer. For a matrix \(A\) over \(C_0\), put \(\mu(A)\) equal to the number of nonzero Smith diagonal factors, including nonunits. If \(2^{e_i}\), \(0\le e_i<P\), are those factors, then
\[
|\operatorname{row}A|=|\operatorname{col}A|
   =2^{\sum_i(P-e_i)},\qquad
\mu(A)=\dim_{\mathbb F_2}
       \bigl(\operatorname{row}A/2\operatorname{row}A\bigr).
\tag{1}
\]
Here the quotient is the abstract reduction of the row module, not the row image of the matrix reduced entrywise modulo 2. For example \(2^{P-1}I_h\), \(P\ge2\), has \(\mu=h\), entrywise residual rank zero, and every minor of order at least two vanishes. Formulas (1) follow by invertible row and column transformations to Smith form. For the finite chain-ring matrix background, see [Feng–Nóbrega–Kschischang–Silva, §III](https://arxiv.org/pdf/1304.2523).

Call a cross \(B=A[I,J]\) **full** if \(|\operatorname{row}B|=|\operatorname{row}A|\). It suffices to match the full nonzero Smith exponents, and matching just their number is not sufficient. For every full cross:

1. The selected rows span \(\operatorname{row}A\).
2. Restriction of \(\operatorname{row}A\) to coordinates \(J\) is injective.
3. If \(a\) is any row of \(A\), **any** solution of \(uB=a[J]\) gives the entire row \(a=uA[I,:]\).

Indeed the restriction map from the span of the selected rows onto \(\operatorname{row}B\) is surjective. The domain sits inside \(\operatorname{row}A\), so equality of cardinalities implies both that it is the entire row module and that this restriction is an isomorphism to \(\operatorname{row}B\). This also shows that equality of cardinalities and equality of Smith types are equivalent in this setting of a submatrix. A full square cross of size \(\mu(A)\) always exists: choose that many generating original rows by taking a basis among their images in \(\operatorname{row}A/2\operatorname{row}A\) and applying Nakayama's lemma. For the resulting row submatrix the column module still has \(\mu(A)\) generators, by (1). Choose that many original columns spanning its column module. A linear combination of the selected rows that vanishes on those columns then vanishes on every column, so the resulting square cross is full. The empty cross describes the identically zero matrix.

This is the module counterpart of the matrix identity with an invertible or pseudoinvertible cross in [Oseledets–Tyrtyshnikov, §3.1](https://doi.org/10.1016/j.laa.2009.07.024) and [Qin et al., Theorem 1](https://arxiv.org/pdf/2207.04327). Here solving a consistent modular system suffices; no inverse of a nonunit is asserted. As a counterexample to comparing just \(\mu\), take \(A=\begin{pmatrix}1&2\\2&0\end{pmatrix}\) over \(\mathbb Z/4\mathbb Z\) and the \(1\times1\) cross containing the upper-right entry 2. Both counts \(\mu\) are one, yet restriction to the second coordinate kills the nonzero row \((2,0)\).

## 3. Tensor witnesses and precision

Let \(T:\{0,1\}^d\to C_0\) be a nonzero tensor with \(d\ge2\). At cut \(k\), the matrix \(A_k(x,y)=T(xy)\) has rows indexed by \(k\)-bit prefixes \(x\) and columns by \((d-k)\)-bit suffixes \(y\). If the full square crosses \(B_k=A_k[I_k,J_k]\) of sizes \(r_k=\mu(A_k)\) are **supplied by their indices**, they give a tensor train with those bond sizes using
\[
\sum_{k=1}^{d-1}r_k^2+2\sum_{k=1}^d r_{k-1}r_k
\tag{2}
\]
or fewer point queries, where \(r_0=r_d=1\). No nesting is needed. For \(k<d\), each row of the core at bit \(b\) is obtained by representing \(T(xb\,\cdot)\) on the generators indexed by \(I_k\), for \(x\in I_{k-1}\) (take \(I_0\) to contain the empty string). Query this row only at \(J_k\) and solve against \(B_k\); the full-cross property proves equality on all suffixes. The last core is obtained by taking the two final values on each row of \(I_{d-1}\). Restricting a row function to a prescribed next bit is linear, so composing these identities yields \(T(x_1\cdots x_d)\) exactly. This adapts the field-rank representation theorem of [Oseledets, Theorem 2.1](https://users.math.msu.edu/users/iwenmark/Teaching/CMSE890/TENSOR_oseledets2011.pdf) and the given-cross reconstruction of [Oseledets–Tyrtyshnikov, Theorem 3.1](https://doi.org/10.1016/j.laa.2009.07.024), using finite module sizes in place of field rank.

No train over \(C_0\) can use a smaller bond at cut \(k\): writing a train at that cut factors the matrix through \(C_0^w\) for its bond size \(w\). The row module is a submodule of an image of \(C_0^w\); its preimage in \(C_0^w\) is generated by at most \(w\) elements, by Smith form, and its quotient is too. This gives \(r_k\le w\). Routine linear algebra in the prescribed precision is enough for each small system. Pick a nonzero pivot of smallest 2-valuation, normalize its odd factor by a unit inverse, and clear its row and column using multiples whose residues solve the pivot divisibility equation. The resulting diagonal congruences are solved in the same modulus. The number of operations and their bit costs are polynomial in \(P\) and the dimensions of the supplied crosses. The query time is additional, and one needs only the workspace of one query at a time plus the polynomial-size cores, crosses and index strings. The global fullness of the supplied crosses is a promise or must be justified separately; matching tags on a small queried block does not certify a global matrix from a point evaluator.

### The actual truncated coefficient ring

For \(T:\{0,1\}^d\to R=C_0[V]/(V^\ell)\), expand each column at cut \(k\) into its \(\ell\) scalar coefficient columns, with indices \((y,j)\), \(0\le j<\ell\). Write \(\rho_k\) for the count of nonzero Smith factors of this expanded \(C_0\)-matrix. The same reconstruction works from full scalar crosses at these cuts. Querying the tensor at \(xy\) returns enough to answer any column query \((y,j)\). The prefix cores take values in \(C_0\), and the final core in \(R\); the count (2) still bounds the number of full entry calls. Only the supplied scalar systems, not the exponentially large expanded matrices, are constructed. This proves a simultaneous train with \(\rho_k\) as its bond sizes.

For any other \(R\)-valued train, with a bond of size \(w_k\) at that cut,
\[
\rho_k\le \ell w_k.
\tag{3}
\]
Indeed the products of the first \(k\) cores take values in \(R^{w_k}\); multiplying by each suffix vector and taking its coefficients is a \(C_0\)-linear map. Its domain is \(C_0^{\ell w_k}\), and the same submodule bound gives (3). Both directions can have equality: exact constant coefficients reduce to the scalar theorem, while at a cut with at least \(\ell\) prefixes, let \(T(xy)=V^{j(x)}\), independent of \(y\), with \(j(x)\) the integer value of \(x\) on the first \(\log_2\ell\) bits and \(\ell\) a power of two. There is an \(R\)-train of width one: on each such bit in position \(i\), multiply by \(V^{2^i}\) when the bit is 1, and by 1 when it is 0. The expanded cut has \(\rho_k=\ell\). The factor \(\ell\) in (3) is therefore necessary. One cannot simply use the row-module generator number over \(R\) itself as a lower bound: already for \(R=(\mathbb Z/4\mathbb Z)[V]/(V^2)\) the outer product \((2,V)^{\mathsf T}(1,1)\) has width one, but its row module is isomorphic to the ideal \((2,V)\), which needs two generators since the quotient by its square has dimension two over the residue field.

## 4. Consequence for the D.1 wire measure, and the converse access limit

For a chosen train of a local degree-\(d\) tensor, let \(b_k=\lceil\log_2 r_k\rceil\) for each positive bond size. Place each core on the original vertex's side of the bipartite graph. Each encoded bond bit has two wires joined by an equality tensor on the other side, and the \(k\)-th core has degree \(1+b_{k-1}+b_k\) with \(b_0=b_d=0\). Unused binary states have zero entries. This adds exactly \(2\sum_k b_k\) wires, leaves the original port incidences available, and preserves the contraction by summing first over the new bond bits. Degree-zero, degree-one, and identically zero tensors can be handled directly; the full network contraction is zero if it has an identically zero local tensor. Thus supplied uniformly bounded-width full crosses give only linear total wires and bounded degree, even for local tensors of unbounded original degree. After separately charging (2) evaluations per tensor and the polynomial-size materialization of the cores, D.1 is applicable when the resulting network, size parameter, and coefficient precision meet its literal hypotheses. If all ranks are polynomially bounded the added wire count is only guaranteed to be \(O(M\log s)\) for \(M=O(s)\) original wires, not \(O(M)\). The scale in D.1 is the transformed wire budget, not the short evaluator's description length. This is a format distinction, not a general claim turning implicit high-degree tensors into bounded-degree ones without overhead.

On the other hand, in the point-oracle model no subexponential query bound follows even if the **entire Smith type at every cut is known**. Over \(\mathbb Z/4\mathbb Z\), the functions
\[
T_{a,c}(x)=c\,{\bf 1}_{x=a},\qquad
a\in\{0,1\}^d,\quad c\in\{1,3\},
\]
all have bond size one and the same single unit Smith factor at each cut. Their point routines can be specified by \(O(d)\) bits and compare strings in \(O(d)\) time. Connect the \(d\) ports to constant-one unary tensors; the network's contraction is \(c\), on an explicit star of \(d\) wires. On the all-zero transcript an exact deterministic oracle procedure must query all \(2^d\) points: omitting \(a\) leaves answers 1 and 3 consistent with the same replies. Under uniform \(a\) and independent uniform \(c\), any fixed-randomness procedure with at most \(q\) queries succeeds with probability at most \(1/2+q/(2\cdot2^d)\). Averaging over coins gives the same bound; error at most \(1/3\) in the worst case requires \(q\ge2^d/3\). These are access lower bounds only. If an evaluator's code exposes \(a\) and \(c\) directly, different information is available, so this is not a lower bound for white-box circuits. Nor does it contradict D.1: the star's central degree is \(d\), not \(O(d^{9/10})\) at the original size scale.

In short, easily indexed tensor entries, full-precision small ranks, and **given usable cross indices** are distinct hypotheses. Only the last plus the rank guarantee justifies the bounded-degree replacement proved here. No claim is made that the rank witnesses arise uniformly in another counting problem.

As a finite check, the cross identities were verified using explicit row-module enumeration on 2,304 small matrices modulo 4 (including every \(2\times2\) matrix) and 512 seeded three-bit tensors. For the tested tensor cores, the identity was checked with every possible solution of each local coordinate system, not just with one canonical choice.
