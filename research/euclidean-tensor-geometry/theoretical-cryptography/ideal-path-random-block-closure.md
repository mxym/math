# Ideal-valued path closure for random block matrices

Eliminating the unit pivots of a directed block matrix can create new random entries, including returns to its diagonal through nilpotent edge ideals. Over a finite ring these entries need not be uniform in the entire ring, or even in the ideal of an original edge. We give an exact finite law of the reduced matrix and a quantitative limit: the new ideal at an ordered pair is the sum of the products of the ideals along all nonempty directed walks between the pair. The finite law keeps track of the dependence when a pivot block is not wide enough for that limit.

Everything below concerns supplied forward matrix distributions. There is no unknown input, secret, cryptosystem, or recovery claim.

## 1. Model and result

Let \(R\) be a finite commutative local ring with maximal ideal \(\mathfrak m\) and residue field \(F\) of size \(q\). On a finite directed graph with vertices \(1,\ldots,k\), write \(I_{ij}\lhd R\) for the ideal on an arrow \(j\to i\), taking \(I_{ij}=0\) when there is no arrow and separately setting \(I_{ii}=0\). We allow directed cycles, with the condition that the arrows with \(I_{ij}=R\) form an acyclic graph. Equivalently every directed cycle contains an edge in the maximal ideal. The diagonal block \(M_{ii}\) has \(n_i\) rows and \(n_i+u_i\) columns. Its law can initially be arbitrary. Each off-diagonal block \(M_{ij}\) has independent uniform entries in \(I_{ij}\). The off-diagonal blocks are independent of one another and of the diagonals.

Condition on all diagonals. Put \(\rho_i=\operatorname{rank}_F(\bar M_{ii})\), \(a_i=n_i-\rho_i\), \(d_i=n_i+u_i-\rho_i\), and fix invertible row and column operations sending \(M_{ii}\) to \(\operatorname{diag}(I_{\rho_i},D_i)\), where \(D_i\) has \(a_i\) rows, \(d_i\) columns, and entries in \(\mathfrak m\). For every ordered pair, define
\[
 J_{ij}=\sum_{\pi:j\leadsto i}\ \prod_{(h\to v)\in\pi} I_{vh},\qquad
 b(J)=\dim_F(J/\mathfrak mJ),\qquad
 g_i=\sum_j d_j b(J_{ij}).
 \tag{1}
\]
The walks are nonempty; because the unit-ideal arrows are acyclic and \(\mathfrak m\) is nilpotent, all sufficiently long walk products vanish. A missing walk gives \(J_{ij}=0\). The closed model is \(D=(D_i)_i\) plus independent uniform entries in \(J_{ij}\) on every block. In particular a cycle may add an independent term in \(J_{ii}\subseteq\mathfrak m\) to the given \(D_i\).

**Path closure.** After the unit pivots have been removed, the distance in total variation of the entire residual matrix from the closed model, conditional on the original diagonals, is at most
\[
             \min\left(1,\frac{1}{q-1}\sum_i q^{-\rho_i}(q^{g_i}-1)\right).
 \tag{2}
\]
The residual matrix presents the original cokernel, and its ordinary and transpose kernels are isomorphic to the corresponding kernels before elimination. Thus (2) bounds the distance for these invariants jointly, including all nonunit Smith factors over a principal local ring. The finite distribution is given exactly by the row-module law in Section 2; in particular closure is not an assertion that small-width fill entries are independent.

**Growing random diagonals.** Suppose the diagonals instead have independent iid uniform \(R\)-entries. Fix \(k,q,u_1,\ldots,u_k\), and allow \(R\), the graph, and the supplied ideals to change with the sizes. If all the \(b(J_{ij})\) are at most a fixed \(B\), the closed model with the following independent random sizes and diagonals approximates the residual law in total variation with error \(O_{k,q,(u_i),B}(\sum_i q^{-n_i})\):
\[
 \begin{split}
 &a_i\ \text{has mass }\ 
   \frac{P_\infty\,q^{-a_i(a_i+u_i)}}{P_{a_i}P_{a_i+u_i}}
   \quad(a_i\ge\max(0,-u_i)),\qquad d_i=a_i+u_i,\\
 &P_j=\prod_{h=1}^{j}(1-q^{-h}),\quad P_0=1,\quad
   P_\infty=\prod_{h\ge1}(1-q^{-h}),\\
 &D_i\mid a_i\ \text{is uniform on }\mathfrak m^{a_i\times d_i}.
 \end{split}                                                        \tag{3}
\]
In (3), the extra \(J_{ii}\)-entry can be omitted because \(D_i\) is already uniform on \(\mathfrak m^{a_i\times d_i}\) and independent. This compares the two laws over the **same** ring at each size; it need not assert convergence in a single space when the rings change. In particular it applies to chain-ring quotients of arbitrary thickness with the fixed residue field. For fixed \(k,q,(u_i)\), the weaker condition \(\max_{ij}b(J_{ij})=o(\min_i n_i)\) still gives \(o(1)\) total variation. Formula (2) itself does not require a fixed graph or iid diagonal assumptions.

There is also an exact criterion without taking a limit. Conditional on the original diagonals, the residual distribution equals the closed model **if and only if** every pair with \(a_i d_j>0\) has \(J_{ij}=I_{ij}\). This concerns the entire normalized residual matrix; distinct matrix distributions can have identical cokernel distributions.

## 2. Exact row-module law, including cycles

Put \(E_j=R^{d_j}\) in its own coordinate block of the common row module \(E=\bigoplus_j R^{d_j}\). For an ideal \(I\) and a submodule \(W\le E\), \(IW\) is the submodule generated by \(iw\) for \(i\in I,\ w\in W\). For any tuple \(W=(W_i)_i\) of submodules of \(E\) put
\[
 T_i(W)=\sum_j I_{ij}(E_j+W_j),\qquad b(W_i)=\dim_F(W_i/\mathfrak mW_i).
\]
The probability of the tuple \(W\) is zero unless \(W_i\subseteq T_i(W)\) for every \(i\); otherwise it is
\[
                 \prod_i\left[
                 \left(\frac{|W_i|}{|T_i(W)|}\right)^{\rho_i}
                 \prod_{h=0}^{b(W_i)-1}(1-q^{h-\rho_i})\right].        \tag{4}
\]
When \(b(W_i)>\rho_i\) that factor is zero. Conditional on the tuple, the residual matrix is \(D\) plus \(a_i\) independent uniform rows in \(T_i(W)\) at each vertex, independent also across vertices. If the whole graph is acyclic, (4) has a sequential form in a topological ordering: draw \(\rho_i\) independent uniform rows of \(T_i(W)\) and take their row span as \(W_i\), proceeding in that order. With cycles (4) is a joint mass, not a sequential generation rule from individually normalized factors. Either way, for a bounded residual column size and a fixed finite ring its state spaces are bounded independently of the pivot widths.

**Derivation.** The unit-pivot reduction for each diagonal is possible by lifting an invertible residue minor and taking its Schur complement. Multiplication on both sides by the within-block invertible row and column operations preserves the uniform measure on matrices with entries in any prescribed ideal: it is a bijection of that additive space. Conditional on the starting diagonals, the transformed off-diagonal blocks are still independent ideal-uniform matrices.

Group pivot rows and pivot columns before the residual coordinates. The full matrix in these ordered coordinates is
\[
                  \begin{pmatrix} I+B&V\\ U&D+Z\end{pmatrix}.
\]
Here \(B,V,U,Z\) comprise disjoint parts of the original blocks; their entries are independent, with the prescribed ideal at each pair. All within-vertex mixed blocks are zero. If \(\mathfrak m^h=0\), then \(B^k\) has entries in \(\mathfrak m\) and \(B^{kh}=0\), because the reduction of \(B\) is supported on an acyclic graph. Thus \(I+B\) is invertible for **every** choice of coefficients. Removing it leaves \(D+Z-UP\) with \(P=(I+B)^{-1}V\).

For clarity, fix a deterministic candidate matrix \(P\) with row-block spans \(W\). The event that this candidate is the actual matrix is exactly
\[
                             P=V-BP.                                \tag{5}
\]
With this candidate held fixed, each row of \(B_{ij}P_j\) is a uniform image of its independent coefficient row, on \(I_{ij}W_j\), and the matching \(V_{ij}\) row is uniform on \(I_{ij}E_j\). This uses equal fibers of an additive surjection. The sum of independent uniform measures on subgroups is uniform on their sum, even when those subgroups intersect. The equations (5) therefore impose independent row conditions on the coefficients of \(B,V\), and the mass of this one candidate is \(\prod_i |T_i(W)|^{-\rho_i}\) if its rows are supported there and zero otherwise. The argument does not condition on a randomly chosen \(P\) before imposing (5); holding the candidate fixed is what permits cycles. There are \(|W_i|^{\rho_i}\) candidate row lists in each \(W_i\) times the probability that their uniform residue classes span \(W_i/\mathfrak mW_i\), by Nakayama's lemma. The latter probability is the product in (4). This proves the normalized joint mass by counting and the uniqueness of the solution of (5). Using the disjoint \(U,Z\) variables, the conditional residual rows are uniform on the same \(T_i(W)\) and independent conditional on \(P\). This conditional law only depends on \(W\), so it stays a product after forgetting the precise \(P\).

## 3. Proof of closure and the rate

Write \(S_i=\bigoplus_j J_{ij}E_j\). Classifying walks by the last edge shows
\[
                    S_i=\sum_j I_{ij}(E_j+S_j),\qquad b(S_i)=g_i.
\]
The finite expansion \(P=\sum_{\ell=0}^{kh-1}(-B)^\ell V\) gives \(W_i\le S_i\) directly, hence \(T_i(W)\le S_i\). In (4), take \(W_i=S_i\) at every vertex; the probability of this tuple is exactly
\[
                         \prod_i\prod_{h=0}^{g_i-1}(1-q^{h-\rho_i}).  \tag{6}
\]
On that event the output rows have the closed law. The probability of its complement is bounded by the right side of (2); if some \(g_i>\rho_i\) the sum in (2) is already at least one. More precisely, if one retains the entire same \(W\)-process as auxiliary data on both sides, their joint distance is
\[
        {\mathbb E}\left[1-\prod_i
                         \left(\frac{|T_i|}{|S_i|}\right)^{a_i}\right].
\]
Indeed the actual conditional measure is uniform on a subset of the closed product support. After forgetting \(W\) this is an upper bound, not necessarily equality. For example \(W_i\ne S_i\) at a vertex with no outgoing arrows need not cause an error in the output.

For the exact criterion, use the probability of the residual matrix being \(D\), i.e. of every random fill entry being zero. Conditional on the row modules this mass is \(\prod_i |T_i|^{-a_i}\), which is never smaller than the corresponding closed mass. All pivot rows can simultaneously be zero with positive probability in a finite ring. In that case \(T_i=\bigoplus_j I_{ij}E_j\), the smallest possible receiving module. If any ideal has strictly increased in a pair with \(a_i d_j>0\), the mass at \(D\) is therefore strictly larger than in the closed model. If no such ideal has increased, every output with \(a_i>0\) has its smallest and largest receiving module equal, so the conditional row law is always the same as in the closed model.

For independent uniform diagonals, condition first on their complete residue matrices and lift row and column transformations taking each to the pivot coordinates of its residue. Those fixed transformations preserve uniformity of the lift fiber. Conditional on the lifted pivot and its mixed blocks, the lower-right diagonal piece remains uniform on its prescribed \(\mathfrak m\)-matrix coset, which is \(\mathfrak m^{a_i\times d_i}\). Subtracting the Schur correction just translates this coset. Therefore the actual diagonal \(D_i\)'s have the exact conditional law stated in (3), even before passing to a limit.

Counting rank-\((n-a)\) matrices in \(F^{n\times(n+u)}\) gives the finite mass
\[
       q^{-a(a+u)}
       \frac{P_nP_{n+u}}{P_aP_{a+u}P_{n-a}},
       \qquad \max(0,-u)\le a\le n.
\]
For instance, count factorizations through an \((n-a)\)-dimensional space using full-rank maps on both sides, dividing by its number of bases. The masses are uniformly bounded by a constant times \(q^{-a(a+u)}\), so they and the limiting masses have uniformly bounded moments \({\mathbb E}q^{t a}\) for each fixed \(t\). The ratio of the finite mass to (3), on this support, differs from one by \(O_{q,u}(q^{-n+a})\): replace each product \(P_j\) by \(P_\infty(1+O_q(q^{-j}))\), using the common positive lower bound \(P_\infty\). Outside the finite support the limiting tail is \(O_{q,u}(q^{-n})\) as well. This proves \(O_{q,u}(q^{-n})\) total variation for the diagonal dimension law.

Under the finite dimension law, \(q^{-\rho_i+g_i}=q^{-n_i}q^{a_i+\sum_j d_j b(J_{ij})}\). Independence and the preceding uniform moment bounds bound its mean by \(C_{k,q,(u_i),B}q^{-n_i}\). Average (2), then couple all dimension laws to (3) and use exactly the same ideal-label conditional output law. This proves the exponential estimate. When \(b\) is only \(o(\min n_i)\), first restrict the defects to any fixed tight cutoff, on which \(g_i=o(\min n_i)\), and then remove that cutoff. This proof uses only the residue field for the generation probabilities, but the topology and sizes of ideals over the full ring for the effective interactions.

## 4. Examples and a limit on uniformity

* **Hidden fill beyond the first layer.** On a three-vertex path over \(F[t]/(t^3)\), put \(tR\) on both edges. The new edge has ideal \(t^2R\) even though the original corresponding entry is zero and every arrow is zero in the residue field. With a middle diagonal \(I_w\) and one zero diagonal coordinate at each endpoint, the normalized fill is \(-t^2\sum_{j=1}^w x_j y_j\), with independent uniform \(F\)-scalars. Its mass at zero is \(q^{-1}+(1-q^{-1})q^{-w}\): condition on the \(x\)-vector and separate \(x=0\). The effect is absent over \(F[t]/(t^2)\). Thus projecting all data to a fixed thin quotient can remove a genuine receiving ideal.

* **Cycle return.** Over \(F[t]/(t^3)\), use two opposite arrows with ideal \(tR\) and diagonal blocks \(\operatorname{diag}(I_{w_i},0)\). The two diagonal fill entries are \(-U_{12}V_{21}\) and \(-U_{21}V_{12}\), because every additional factor of \(B\) gives zero. They are independent and have masses at zero \(q^{-1}+(1-q^{-1})q^{-w_2}\) and \(q^{-1}+(1-q^{-1})q^{-w_1}\), respectively. Thus the length-two return tends to uniform on \(t^2R\) even though the entire off-diagonal residue matrix is zero.

* **A growing-ring bottleneck.** Let \(X,Y\) be \(2w\)-dimensional \(F\)-spaces, \(G=X\otimes_FY\), and take \(R=F\oplus X\oplus Y\oplus G\), with \(xy=x\otimes y=yx\), all other products of nonconstant homogeneous components zero, and the usual scalar action. This is a commutative local ring because its nonconstant ideal has cube zero. Use the same three-vertex geometry with first edge \(X\oplus G\) and second edge \(Y\oplus G\). The path ideal is \(G\), but the fill belongs to sums of at most \(w\) decomposable tensors, so its tensor rank is at most \(w\). The closed uniform \(G\)-entry corresponds to a uniform \(2w\times2w\) field matrix. Its probability of rank at most \(w\) is at most \((1-q^{-2w})/(q^w-1)\), by the expected number of nonzero kernel vectors. The two laws therefore have TV distance tending to one, even on cokernel isomorphism types: the first Fitting ideal of the two-coordinate residual cokernel is the ideal of its entries, namely \(Fz\) for the fill \(z\in G\) (zero included). Tensor rank is unchanged under multiplication by a nonzero field scalar. This example has growing generator count, so it does not contradict (2) or (3).

## 5. Scope relative to earlier results

This is a further finite-local-ring **forward comparison** in the direction of the question list's C07 algebraic structure problem, not an answer to its worst-case-lattice reduction question. The earlier [critical-face poset theorem](https://github.com/mxym/math/blob/21012509b912e6400d1f2c4206c650ed8723a902/research/euclidean-tensor-geometry/theoretical-cryptography/critical-face-rank-poset.md) derives residue rank laws for correlated tensor-direction inputs; the present independent ideal-block hypothesis does **not** include those correlated inputs. The [socle-layer result](https://github.com/mxym/math/blob/e4e4d632cb994029e9b9c755232d2e779cfc2363/research/euclidean-tensor-geometry/theoretical-cryptography/socle-layer-critical-cokernel.md) gives full law for a different correlated model when products of off-diagonal ideals vanish and fixed-target moments beyond that; here products may be nonzero at arbitrary depth, and the exact residual matrix law, rather than a moment or first quotient, is identified.

In the literature, [Mészáros, *Universal constant order fluctuations for the cokernels of block triangular matrices*, Theorems 1.1–1.4](https://arxiv.org/html/2411.11085v2) and his [finite-field block bidiagonal work](https://arxiv.org/abs/2504.12275) analyze long chains and their limiting fluctuations, allowing additional nonuniform models in the former. Their long-chain estimates are not consequences of this fixed-graph exponential statement. [Jang, Kaplan, Lee and Yu, *A mod p determinant criterion*, Theorems 1.2, 1.4 and 1.5](https://arxiv.org/html/2606.06993v1) characterize convergence to a single dense Cohen–Lenstra law in different zero-pattern ensembles. The path expansion itself is the ordinary triangular Schur expansion; closely related field transfer matrices occur in [Ho et al., *A Random Linear Network Coding Approach to Multicast*](https://authors.library.caltech.edu/records/e9xap-44498). The contribution here is the exact **ideal-valued row-module law** after joint unit elimination, its nonrecursive law for cycles with a proper-ideal edge, its bounded-generator full-precision limit, and its growing-ring obstruction. It does not establish analogous universality for nonuniform off-diagonal entries, graphs with a directed cycle of unit-ideal arrows, or correlated directions.

The companion script uses only Python's standard library and checks complete exact histograms on small finite rings, not asymptotic inference from a numerical run.
