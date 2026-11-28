# The finite rank deficit at arbitrary drifting tensor loads

For a fixed family of finite-field subspace directions, independently uniform columns need not reach the largest dimension allowed by the direction constraints. We give the entire limiting law of the remaining rank deficit for arbitrary sequences of integer loads, including loads drifting at multiple scales and labels with only finitely many columns. The only asymptotic information needed is which subsets remain within a bounded integer deficit of the best one. All other labels are removed by elementary onto/injective estimates; the middle admits a finite marked experiment.

The law is for supplied forward linear maps, not for inferring an unknown parameter.

## 1. Statement and the finite experiment

Fix \(F=\mathbb F_q\), a finite label set \(I\), and nonzero \(U_e\le W\) spanning a fixed space \(W\). Put \(W_J=\sum_{e\in J}U_e\), \(r(J)=\dim W_J\). The \(m_e(n)\) columns of label \(e\) are independently uniform on \(U_e\otimes F^n\), and all labels are independent. This defines a forward matrix \(M_n\). The integers \(m_e(n)\ge0\) are arbitrary. Let
\[
 D_n(J)=\sum_{e\in J}m_e(n)-nr(J),\qquad
 d_n^*=\max_{J\subseteq I}D_n(J),\qquad
 R_n=\sum_{e\in I}m_e(n)-d_n^*.
\]
The deterministic rank bound \(\operatorname{rank} M_n\le R_n\) follows by bounding the rank of any chosen collection \(J\) by \(nr(J)\). It is the largest possible rank given the column constraints, by the independent-transversal theorem (one can add \(d_n^*\) unrestricted auxiliary target dimensions, pick independent full representatives, then project away those dimensions).

Start along any subsequence where each label has load eventually constant \(h_e\) or tending to infinity. Denote the latter set by \(G\). Within \(G\) let \(d_{n,G}^*=\max_{J\subseteq G}D_n(J)\), and refine the subsequence so that each gap \(d_{n,G}^*-D_n(J)\) is eventually fixed or tends to infinity. Such a refinement always exists by compactness of the one-point compactification of the nonnegative integers, with finitely many coordinates. Let \(\mathcal T\) be the family of subsets of \(G\) with finite limiting gap. It is nonempty and closed under union and intersection; write \(T_-=\bigcap\mathcal T\) and \(T_+=\bigcup\mathcal T\).

In the quotient \(W_{T_+}/W_{T_-}\), the intermediate families \(\mathcal T\), with their common base \(T_-\) removed, form the order ideals of a poset on groups \(E_j\). Two labels of \(T_+\setminus T_-\) are in one group precisely if they have the same membership in every member of \(\mathcal T\). Group \(i\preceq j\) if every member containing \(j\) also contains \(i\). Choose any linear extension and the resulting chain \(T_-=I_0\subset I_1\subset\cdots\subset I_k=T_+\), with groups \(E_j=I_j\setminus I_{j-1}\). Put
\[
       r_j=r(I_j)-r(I_{j-1}),\qquad
       \ell_j=\sum_{e\in E_j}m_e(n)-nr_j.
\]
The offsets are eventually fixed integers, and the rank increments are independent of the linear extension. For a bounded label with \(U_e\subseteq W_{T_+}\), let \(J_e\) be the least order ideal for which \(W_{T_-\cup\bigcup_{j\in J_e}E_j}\) contains \(U_e\). This least ideal exists. It is empty for \(U_e\subseteq W_{T_-}\).

Draw independent \(d_j\sim D_{\ell_j}\), where \(D_\ell\) is the limiting right-nullity law of a uniform \(N\times(N+\ell)\) matrix over \(F\). Let \(a_j=d_j-\ell_j\). Build a small matrix \(L\) with row blocks \(F^{a_i}\) and column blocks \(F^{d_j}\), a uniform independent block on each strict comparable pair \(i\prec j\), and zero elsewhere. To it append \(h_e\) independent uniform columns in the coordinate subspace \(\bigoplus_{i\in J_e}F^{a_i}\) for every bounded label with \(U_e\subseteq W_{T_+}\). Denote the extended matrix by \(L^+\). Conditional on the dimensions, all allowed entries, including the appended ones, are independent.

**Theorem.** Along the specified subsequence,
\[
       R_n-\operatorname{rank}M_n\ \Longrightarrow\ 
                        \dim\ker L^+-\kappa                           \tag{1}
\]
in total variation on the integers, where
\[
       \kappa=\max_{J\ {\rm order\ ideal}}
           \left[\sum_{j\in J}\ell_j+
              \sum_{\substack{e\notin G,\ U_e\subseteq W_{T_+}\\J_e\subseteq J}}h_e
           \right].                                                 \tag{2}
\]
The deterministic shift \(\kappa\) is the eventual value of \(d_n^*-D_n(T_-)\). The limit in (1) is nonnegative, and the finite test is independent of the chosen extension. Empty cores, zero appended columns and paths with no stabilized original ratios are allowed. In particular every subsequential limit of the centered rank law is of this form after subsequence refinement. We keep \(q,W,I\) fixed; the statement is not uniform over growing direction families.

## 2. Outer loads disappear exactly with high probability

The gaps form a nonnegative submodular set function because \(D_n\) is supermodular. Thus the sum of the gaps of an intersection and union is at most that of their two sets, proving the closure of \(\mathcal T\). A maximal set attaining \(d_{n,G}^*\) at large \(n\) belongs to \(\mathcal T\) (there are finitely many divergent gaps). For any \(A,B\in\mathcal T\),
\[
 n\,[r(A)+r(B)-r(A\cap B)-r(A\cup B)]
\]
equals a combination of their four bounded gaps, so the bracket vanishes. In particular
\(W_{A\cap B}=W_A\cap W_B\) on this family. Modular rank on the family gives the extension-independent per-group rank increments. Equivalently this follows from the direct complements constructed below.

The columns from \(T_-\) span \(W_{T_-}\otimes F^n\) with probability \(1-o(1)\). If a nonzero left annihilator exists, its copy-evaluation map from \(W_{T_-}\) to \((F^n)^*\) has proper kernel \(K\). Fix \(K\); the map has at most \(q^{n(r(T_-)-\dim K)}\) choices. Let \(J\) be the labels in \(T_-\) with \(U_e\subseteq K\). Each column outside these labels must satisfy an independent uniform scalar equation. The expected count is therefore at most
\[
     q^{n(r(T_-)-\dim K)-\sum_{e\in T_-\setminus J}m_e(n)}
                    \le q^{-(D_n(T_-)-D_n(J))}=o(1),
\]
because \(J\subsetneq T_-\), \(r(J)\le\dim K\), and minimality of \(T_-\) means \(J\notin\mathcal T\). There are finitely many \(K\)'s. An empty \(T_-\) needs no argument.

Project all columns of \(G\setminus T_+\), and all bounded labels not contained in \(W_{T_+}\), modulo \(W_{T_+}\otimes F^n\). They are jointly independent with probability \(1-o(1)\) in the sense of linear independence of the realized columns. For any fixed relation candidate with nonempty active growing-label set \(S\subseteq G\setminus T_+\), its quotient value is uniform on the spans of all active directions tensored with the copy factor. Its probability of vanishing is at most \(q^{-n(r(T_+\cup S)-r(T_+))}\). The number of candidates for this \(S\) is at most \(q^{\sum_{e\in S}m_e(n)}\) times a fixed factor for the bounded coefficients, leaving exponent \(D_n(T_+\cup S)-D_n(T_+)\to-\infty\). For candidates using only bounded outside labels, the quotient span is nonzero, and the finite union bound costs \(O(q^{-n})\). These estimates do not use a fixed proportional gap.

Thus the upper overhang contributes its full number of columns to the rank, and the lower contributes exactly \(nr(T_-)\). With probability \(1-o(1)\), the nullity of the entire matrix is \(D_n(T_-)\) plus the nullity of the core quotient, including bounded columns inside \(W_{T_+}\).

## 3. The core survives even arbitrarily slow slack

The family between \(T_-\) and \(T_+\), after deleting \(T_-\), contains bottom and top. Each label's smallest containing member is its predecessor ideal in the membership preorder. Unions of these smallest sets show that every order ideal occurs. Choose bases of the projected directions in \(W_{I_j}/W_{I_{j-1}}\) and lifts from the corresponding original directions. A selected basis spans a complement \(W'_j\) in the central quotient. These complements decompose that quotient, and the span of all original directions from group \(j\), projected modulo \(W_{T_-}\), is \(W'_j\oplus S_j\) for some \(S_j\subseteq\bigoplus_{i<j}W'_i\). Draw a visible edge \(i\to j\) when \(S_j\) projects nontrivially to \(W'_i\). For a union of groups \(J\), the load is \(n\sum_{j\in J}r_j+\sum_{j\in J}\ell_j\), and its direction span already contains \(\bigoplus_{j\in J}W'_j\). Its gap is bounded exactly when the span equals this direct sum, because any extra dimension incurs a loss of at least \(n\), and the gap of \(T_-\) is bounded. Therefore bounded gap is equivalent to closure under visible predecessors. The transitive closure of the visible edges is the canonical poset. Also the minimal ideal containing an inside bounded label is the downward closure of the blocks it touches after projection to the central quotient, proving the assertion about \(J_e\).

For each group \(j\), any proper nonempty collection \(S\subset E_j\) has projected slack
\[
                n[r(I_{j-1}\cup S)-r(I_{j-1})]
                         -\sum_{e\in S}m_e(n)\ \longrightarrow+\infty. \tag{3}
\]
Indeed inserting \(S\) would otherwise give an intermediate member of \(\mathcal T\). All its label loads tend to infinity. This permits the [finite critical-face theorem](https://github.com/mxym/math/blob/21012509b912e6400d1f2c4206c650ed8723a902/research/euclidean-tensor-geometry/theoretical-cryptography/critical-face-rank-poset.md) to be used without its fixed positive limiting load assumption, as follows.

Within layer \(j\) subtract \(\ell_j/|E_j|\) from each load and divide by \(n\). The resulting vector \(x_{n,j}\) is inside the grouped base polytope: its coordinates are positive, its total is \(r_j\), and its proper inequalities are strict by (3). Let \(g_n\to\infty\) be the minimum of all adjusted (undivided) loads and proper projected slacks across all current layers, and let \(y_j\) be the average grouped incidence vector of the layer's bases. For some fixed \(c>0\), with \(\delta_n=cg_n/n\) the point
\((x_{n,j}-\delta_n y_j)/(1-\delta_n)\)
is still feasible for every layer: the changes of inequalities are bounded by \(\delta_n r_j\), and each positivity inequality has the same scale of margin. Choose \(c\) small enough also to have \(\delta_n\le1/2\). The grouped base polytope is the convex hull of basis counts by greedy support-function equality.

For the entire prefix, sample **all** layers uniformly over their bases with common probability \(\delta_n\), and otherwise sample bases realizing the adjusted vectors above. The marginal expected counts are the \(x_{n,j}\)'s, and every active basis of the prefix has weight at least \(c' g_n/n\) for a constant \(c'>0\). A single common mixture is required: independently thinning favorable probabilities in each layer would in general lose a power of \(g_n/n\).

We give details of the implications for the earlier proof. For a fixed right tuple size \(t\), assign to each label the row span \(L_e\le F^t\) of that tuple's coordinates. The right annihilation exponent in layer \(j\) is
\(\sum_e m_e\dim L_e-n\dim\sum_e\widetilde U_e\otimes L_e\).
The direct tensor sum of any active basis is contained in the latter span. Unless all basis tensor sums equal the full span, at least one dimension is smaller by at least one, hence averaging just proved makes this exponent \(-\Omega(g_n)+O_t(1)\). At equality the same exchange argument as in [the strictly balanced subspace proof, §3](https://github.com/mxym/math/blob/055342b60a233c3c0381b943ee7d65522ce99e5a/research/euclidean-tensor-geometry/theoretical-cryptography/local-ring-tangent-cokernel-lifting.md) identifies all row spans; injectivity then forces all to be \(F^t\). Since all \(m_e\to\infty\) in the core, the full-type expected count tends to \(q^{t\ell_j}\). This gives the same iid nullity moments and their higher-moment bounds.

For a fixed left tuple of a prefix, let \(S\) be the kernel of its tensor copy evaluation and set \(L_e=\{z:U_e\otimes z\subseteq S\}\). The count exponent is \(\sum_e m_e\dim L_e-n\dim S\), since that prefix's total offset is fixed (up to an additive \(O_t(1)\)). Each basis tensor sum lies in \(S\); if one has smaller dimension, the new mixture again gives \(-\Omega(g_n)+O_t(1)\). Thus only equality shapes remain, and projected exchanges give \(S=\bigoplus_iW'_i\otimes L_i\) just as in the pinned proof. There are finitely many types at each \(t\). The bounded diagonal nullity laws give tight prefix dimensions, so the good left shape applies to complete left bases with probability \(1-o(1)\).

These are exactly the annihilator and right-tuple inputs of the marked law in §§3–5 of the pinned critical-face proof. For clarity, there the spill on a generic right tuple, given its diagonal annihilation, is uniform in the image of \(S_j\otimes F^n\) in the preceding cokernel; this assertion is exact for every fixed good prefix. The bad right types still contribute \(o(1)\) here by the exponent above. The uniform marked moments are identified by the same \(q\)-binomial inversion because the diagonal moments are unchanged. The full spill is onto that target with failure probability at most
\(q^{O(1)}q^{-\min_{e\in E_j}m_e(n)}\) on bounded prefixes, so this part also persists. The finite marked process therefore holds verbatim with the weaker slack (3): introduce a birth row space \(F^{a_i}\) per layer; its marked image in the core cokernel, together with the birth spaces of all its ancestors, is the image \(C_i\) of \(W'_i\otimes F^n\). Equivalently the final core cokernel is the cokernel of \(L\) with those labeled images. No uniform rate beyond convergence is asserted, and the proof uses no lower bound on \(g_n\) beyond divergence.

## 4. Bounded columns and exact centering

The same good left shape identifies the image of *any* further direction \(U\) in the core cokernel: it is the sum of the \(C_i\)'s for the blocks touched by its projection. Indeed its annihilator consists of the left combinations lying in each of the \(L_i\)'s for the touched coordinates. That is the annihilator of exactly this sum. For an inside bounded label this target is the image of the birth spaces for \(J_e\), since the \(C_i\)'s consist of the ancestor-closed births. Its independently uniform columns are therefore sampled in the finite experiment by taking uniform representatives in those birth spaces before quotienting, and adjoining them as extra columns. Conditional independence of appended columns is preserved by this realization. This proves the claimed core limit \(L^+\), in TV by tightness of the finite process and of the diagonal sizes.

To center the full nullity, a maximizing subset in the deterministic bound cannot have its growing part outside \(\mathcal T\), because the divergent gap cannot be recovered by the bounded number of extra columns. For a fixed growing subset in \(\mathcal T\), adding any bounded label not contained in its direction span incurs at least \(n\) extra rank capacity and at most a fixed total load, so cannot maximize. All contained bounded labels can be included without penalty. The growing set is \(T_-\) plus an order ideal \(J\), giving exactly the value in (2) above \(D_n(T_-)\). In the finite experiment the columns of the same order ideal and its contained bounded labels map entirely to that ideal's row spaces, with column excess equal to the value in (2). Hence \(\dim\ker L^+\ge\kappa\) deterministically. Applying the exact outer decomposition proves (1).

As an example take four independent directions \(e_1,e_2,e_3,e_4\). Let \(s_n\to\infty\), \(s_n=o(n)\) arbitrarily slowly. The growing labels are \(e_1\) of load \(n+s_n\); the two lines \(e_2,e_2+e_1\) of total load \(n\) split \(n-s_n,s_n\); the two lines \(e_3,e_3+e_2\) of total load \(n-1\) split \(n-1-s_n,s_n\); and \(e_4\) of load \(n-s_n\). The middle has two comparable groups, with offsets \(0,-1\). Add bounded labels \(e_1,e_2,e_3+e_2,e_4\) with loads \(1,2,1,3\) respectively. Their core targets are zero, the first birth, both births, and no core column (the last is outside), respectively. Formula (2) gives \(\kappa=3\). Over \(F_2\), on the diagonal outcome \(d_1=1,d_2=0\), reaching the deterministic rank bound requires the first-birth columns not both zero and the both-birth column to have nonzero second entry: probability \(3/8\). This example includes vanishing normalized loads, a strictly exhausted prefix, a growing spare capacity in the tail, and nontrivial bounded-column influence.

## Sources and checks

[Rado, A theorem on independence relations](https://doi.org/10.1093/qmath/os-13.1.83) gives the deterministic independent-transversal context. [Fulman–Goldstein](https://arxiv.org/abs/1211.0504) supply the standard rectangular iid rank laws. [Mészáros, The rank evolution of block bidiagonal matrices over finite fields](https://arxiv.org/abs/2504.12275) studies supplied bidiagonal independent boxes, including a growing number of blocks in a different regime. Here the core, marked birth spaces and finite column targets are derived from an arbitrary supplied direction family. The exact fixed-offset critical law was proved in the pinned repository theorem linked above; the new work is removing all proportional-load/slack assumptions, the saturated and underloaded removals, and the full bounded-column contribution.

Run **verify-drifting-tensor-load-rank.py** with Python 3 and no external packages for exact lexicographic gap/poset and rank-centering identities and a finite-window example. The replay does not infer the asymptotic statement from finite samples.
