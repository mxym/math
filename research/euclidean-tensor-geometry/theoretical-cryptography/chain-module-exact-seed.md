# Exact seed compression for module-valued matrix hashing over finite chain rings

Uniform independent matrix entries are more randomness than is needed to reproduce the output law of a matrix on each specified input difference. For cyclic modules over fields the familiar extension-field construction gives a saving. Over a finite chain ring, modules can have a mixture of different lengths, and the correct amount of seed is the sum of the separate residue-layer costs. This note proves that exact amount, with a matching lower bound even for nonuniform matrix ensembles. No simultaneous uniformity across different supplied inputs is asserted.

## 1. Statement

Let \(R\) be a finite commutative chain ring, with maximal ideal \((\pi)\), residue field \(\mathbb F_q\), and \(\pi^e=0\) with minimal \(e\) (for a field take \(e=1,\pi=0\)). Let \(C\) be a fixed finite nonzero \(R\)-module, with invariant lengths \(e_1\ge\cdots\ge e_r\ge1\), so
$$
C\simeq\bigoplus_{i=1}^rR/(\pi^{e_i}),\qquad
r_j=\#\{i:e_i\ge j\}\quad(1\le j\le e).
$$
For \(v\in C^n\), let \(J(v)=\sum_i Rv_i\). Fix \(n,k\ge1\). Call a random \(k\times n\) coefficient matrix \(A\) **exact for \(C\)** if for every specified \(v\) its output \(Av\) is uniform on \(J(v)^k\). This is the one-vector output law of completely random independent coefficients, since each row is then a uniform image on \(J(v)\). The condition is stronger than exact zero-collision probabilities alone.

**Theorem.** Among all such ensembles the minimum support cardinality is \(q^D\), and the minimum Shannon entropy in nats is \(D\log q\), with
$$
 D=\max(n,k)\sum_{j=1}^e\min\{r_j,n,k\}
  =\max(n,k)\sum_{i=1}^{\min\{r,n,k\}}e_i.
\tag{1}
$$
A single uniform ensemble attains both optima. Its entries have independent *residue-code digits*, not independent matrix coordinates. For any product of finite commutative chain rings with a module over that product, the optimal log support and entropy are the sums of the corresponding local values \(D_\nu\log q_\nu\).

For example, over \(R=\mathbb Z/4\mathbb Z\), with \(C=R\oplus\mathbb F_2\) and \(n=k=2\), full matrices use eight binary seed coordinates, but (1) uses six and is optimal. The lower bound is for the stated exact full-output condition; it need not hold for an ensemble required to match only \(\Pr[Av=0]\).

## 2. Residue matrices that are exact on small row spans

For every \(0\le t\le\min(n,k)\) there is a linear subspace \(D_t\subset\mathbb F_q^{k\times n}\) of dimension \(t\max(n,k)\) such that a uniform element \(A_t\) gives a uniform \(A_tV\) in \(\mathbb F_q^{k\times s}\) for every specified \(n\times s\) full-rank \(V\) with \(s\le t\). In addition \(D_{\min(n,k)}\) is the entire matrix space. This is a classical rank-metric construction; here is a proof of the exact projection property needed below.

For \(k\ge n\) choose \(n\) independent \(g_1,\ldots,g_n\) in \(K=\mathbb F_{q^k}\). Take the columns of \(A_t\), using a field basis, to be
$$
  \left(\sum_{u=0}^{t-1}a_u g_j^{q^u}\right)_{j=1}^n,
          \qquad a_u\in K .
$$
A nonzero \(q\)-linearized polynomial of degree at most \(q^{t-1}\) cannot vanish on \(t\) independent points, so this is an injective linear encoding of dimension \(tk\). For \(t=0\) use the zero matrix. Consider a matrix in its ordinary entrywise trace-dual space over \(\mathbb F_q\), of rank \(s\le t\); identify its columns via the **dual** field basis with \(z_j\in K\). Orthogonality to all choices of the \(a_u\) and nondegeneracy of the field trace give \(\sum_j z_j g_j^{q^u}=0\) for \(0\le u<t\). Write \(z_j=\sum_{i=1}^s b_{ij}w_i\) with \(w_i\) independent and \(b\) of row rank \(s\). The \(h_i=\sum_j b_{ij}g_j\) are independent; the first \(s\) equations are the transpose of the invertible \(s\times s\) Moore matrix at the \(h_i\). Invertibility follows from the same root count. Thus such a nonzero dual word does not exist. If \(n>k\) transpose this construction, preserving the exclusion of dual ranks through \(t\).

For \(V\) of column rank \(s\le t\), a nonzero linear functional on \(\mathbb F_q^{k\times s}\) would pull back under \(A\mapsto AV\) to a nonzero dual test matrix \(L V^T\) of rank at most \(s\): it is nonzero because \(V\) has full column rank. Hence no such functional annihilates the image, which is all of \(\mathbb F_q^{k\times s}\). Uniform input gives uniform image. For \(t=\min(n,k)\) the dimension \(nk\) makes the code full; it then has the uniform image property for **any** \(s\le n\), even when \(s>k\).

## 3. Exact promotion through the mixed-length layers

Choose a fixed representative in \(R\) of every residue, including zero. Independently in every layer choose \(B_j\) uniformly from \(D_{t_j}\), where \(t_j=\min(r_j,n,k)\), and let
$$
A=\sum_{j=1}^e \pi^{j-1}\operatorname{lift}(B_j),
\tag{2}
$$
with entrywise lifts. Such a digit representation is injective: if the first difference occurs at digit \(j\), multiplication by \(\pi^{j-1}\) takes its nonzero residue to a nonzero class in \(\pi^{j-1}R/\pi^jR\). Higher digits cannot cancel it. The seed entropy and the log of the matrix support cardinality are exactly \(D\log q\).

Fix any \(v\) and put \(J=J(v)\). Its residue layer \(L_j=\pi^{j-1}J/\pi^j J\) is generated by the projected \(\pi^{j-1}v_i\). Its dimension is at most \(n\), and is also at most \(r_j\): for finite chain-ring modules the dimension of the quotient by \(\pi\) equals the dimension of the socle (the elements killed by \(\pi\)), since both count nonzero cyclic factors. Apply this to \(\pi^{j-1}J\subseteq\pi^{j-1}C\), where socles inject, and use the invariant lengths of \(C\). The cyclic-factor decomposition here is the usual diagonalization over a principal ideal ring: a presentation matrix is reduced using a nonzero entry of smallest valuation, which divides all other entries, followed by induction on the remaining block.

In a basis of \(L_j\), the projected generators are the rows of a full-column-rank \(n\times s_j\) matrix, with \(s_j\le\min(r_j,n)\). Whenever \(s_j\le t_j\), §2 gives a uniform output \(L_j^k\) from \(B_j\). If \(s_j>t_j\), then \(t_j=k< s_j\); necessarily \(t_j=\min(n,k)\) and \(D_{t_j}\) is the full matrix space, so the same uniformity holds. Thus the contribution \(\pi^{j-1}\operatorname{lift}(B_j)v\) is uniform on this layer regardless of the earlier digits. Condition on those earlier digits: the new output modulo \(\pi^jJ\) is uniform within the coset of the already determined prefix modulo \(\pi^{j-1}J\), and later digits do not affect it. Induction over \(j\) shows the final \(Av\) uniform on \(J^k\). This argument does not require the representative lifts to be additive; carries only translate a uniform layer.

## 4. Lower bound with arbitrary seed distributions

**When \(k\ge n\).** Take \(v\) whose first \(\min(n,r)\) entries are the generators of the longest distinct cyclic factors, and whose remaining entries are zero. Then \(|J(v)|=q^{\sum_{i\le\min(n,r)}e_i}\), so the entropy of its uniform output \(Av\) is \(k\sum_{i\le\min(n,r)}e_i\log q\). A deterministic image cannot have more entropy than \(A\), giving (1).

**When \(n\ge k\).** Let \(s=\min(k,r)\) and consider the random block consisting of the first \(s\) rows of \(A\), reducing row \(i\) modulo \(\pi^{e_i}\). This block is in \(\prod_{i=1}^s(R/(\pi^{e_i}))^n\); we prove that it is exactly uniform. The quotient chain ring \(R/(\pi^{e_i})\) admits a generating additive character \(\chi_i\): choose any additive character nontrivial on its smallest nonzero ideal (finite additive characters separate points). Its kernel contains no nonzero ideal. The characters \(a\mapsto \chi_i(az)\) as \(z\) runs through the quotient are distinct, because their difference being trivial means \(\chi_i\) kills the ideal generated by their difference. Hence they exhaust the additive dual.

Take any nontrivial Fourier character of the indicated row block, and write it as \(\prod_{i\le s,j\le n}\chi_i(A_{ij}z_{ij})\) with at least one \(z_{ij}\ne0\). Choose \(v_j\in C\) with coordinate \(i\) equal to \(z_{ij}\) for \(i\le s\) and other coordinates zero. On \(C^k\) let \(\chi\) take \(\chi_i\) of coordinate \(i\) in output row \(i\), all unused rows being ignored. The chosen row-block Fourier character of \(A\) is exactly \(\chi(Av)\). It is nontrivial on \(J(v)^k\): some coordinate projection of \(J(v)\) is a nonzero ideal of \(R/(\pi^{e_i})\), on which the corresponding generating character is nontrivial, and this can be put in row \(i\) alone. Its expectation vanishes by exactness. Thus all nontrivial Fourier coefficients of the row-block law vanish, proving uniformity. The resulting entropy is \(n\sum_{i\le s}e_i\log q\), the other half of (1). In both regimes support cardinality is at least the exponential of the entropy, so this also proves the cardinality lower bound.

**Products of chain rings.** Decompose the module and the matrix coordinates under the local idempotents. Independent copies of (2) give the upper bound. For \(k\ge n\) the same vector can choose the longest cyclic factors in every component, because idempotents isolate the components of its generated submodule. For \(n\ge k\) take the row-block test jointly across all components, with the selected rows and levels defined separately in each component. Any nontrivial joint character is the character of \(Av\) supported on those positions; a nonzero factor makes it nontrivial on \(J(v)^k\) in its own component. Thus the joint block is uniform, not just each marginal, and the local lower bounds add.

## 5. Why ordinary Toeplitz sampling does not give the same theorem

Let \(A_{ij}=a_{i-j}\) with all consecutive diagonals independent uniform, and fix \(v\). For a chain ring, the image of the diagonal-seed map is an \(R\)-submodule of \(J(v)^k\). Surjectivity holds exactly when it holds modulo \(\pi J(v)^k\), by the finite nilpotent form of Nakayama's lemma: a quotient \(Q\) with \(Q=\pi Q\) has \(Q=\pi^eQ=0\).

Let \(w_j\) be the residue of \(v_j\) in \(J(v)/\pi J(v)\), with coordinate index \(h=1,\ldots,s\), and index input positions \(j=0,\ldots,n-1\). Write \(f_h(z)=\sum_j(w_j)_h z^{n-1-j}\). The dual of the residue diagonal-seed map sends row functionals with polynomials \(g_h(z)\) of degree less than \(k\) to \(\sum_h f_h(z)g_h(z)\): the coefficient of \(z^{n-1+d}\) is exactly the test at diagonal \(d\). Thus Toeplitz is exact at this \(v\) if and only if there is no nonzero such tuple of bounded-degree polynomials with zero sum of products. A zero-dimensional layer is vacuous and a one-dimensional residue layer always passes, since \(\mathbb F_q[z]\) is a domain. If \(n,k\ge2\) and \(C\) has at least two cyclic factors, let \(v\) consist of their respective generators in its first two positions and zero elsewhere. Then \(f_1=z^{n-1}\), \(f_2=z^{n-2}\), and the nonzero syzygy \((1,-z)\) fails the test. Therefore independent Toeplitz diagonals are exact at **every** \(v\) precisely when \(C\) is cyclic, or \(n=1\) or \(k=1\). In the one-row or one-column cases Toeplitz already has fully independent entries. The mixed-length optimum (1) is not a Toeplitz result.

## 6. Attribution, implications, and limits

The residue code in §2 is the standard evaluation construction of [Gabidulin, *Theory of Codes with Maximum Rank Distance*](https://www.mathnet.ru/eng/ppi967), and the exact field-projection property is a consequence of its dual distance. Related rank-metric duality over chain rings is studied in [*MacWilliams duality for rank metric codes over finite chain rings*](https://www.sciencedirect.com/science/article/pii/S1071579725000140). The repository's [fixed-field rank-extractor note](https://github.com/mxym/math/tree/72ade8b24f1ba8422ab63863721a0c8b62e39376/research/fixed-field-strong-rank-extractors) uses related finite-field linearized evaluations for approximate subspace statistics. The additional point here is the optimal exact entropy across all **mixed-length module layers**, with arbitrary nonuniform lower bounds, and the precise limitation of the much simpler Toeplitz seed.

The ensemble can replace independent coefficient matrices in any of the [classical](module-information-spectrum.md), [CQ chain](cq-chain-quotient-window.md), or [CQ active-chain](cq-active-quotient-chain.md) hashing bounds wherever their other hypotheses hold: their random-matrix calculation depends only on the law of a single difference \(Av\) (equivalently on its tested characters), which (2) preserves exactly. This does not assert any joint distribution or incidence-design property across several differences. With an explicit field representation, the residue evaluations and digit assembly are ordinary finite algebra; no hardness, implementation, or concrete-parameter claim is made.

Run `python3 verify_chain_module_exact_seed.py` for exact forward laws on two small chain rings, both rectangular orientations, and Toeplitz checks. The checker only enumerates supplied algebraic inputs and forward images.
