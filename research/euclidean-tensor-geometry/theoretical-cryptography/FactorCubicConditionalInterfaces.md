# Conditional cubic interfaces and an observable Gram error certificate

This extends the [conditional pivot experiment](FactorRegularEchoStress.md) and the [disjoint-block signed cut method](FactorSignedCutCompression.md) to **arbitrary** cubic monomials straddling cuts. Each retained interface is conditional on an affine syndrome. The computed error is in the original signed observable's units, including its physical normalizer. Polynomial cost requires small actual interfaces or a verified useful truncation, not just a sparse hypergraph.

## 1. Conditional signed row labels

Let the scalar be
\[
         \beta=\Gamma\,\mathbb E_x(-1)^{f(x)}1_{\{Ax=c\}},
\]
with \(f\) of degree at most three. Handle an inconsistent affine system as zero, otherwise translate by one solution to make \(c=0\). Let \(S\sqcup T\) split the variables. Write \(f_S,f_T\) for wholly internal terms and \(f_{S,T}(x,y)\) for the mixed terms. A global constant is handled once. For fixed \(x\) on \(S\), the mixed phase is quadratic-or-less in \(y\). Feasible \(x\)'s have syndrome \(e=A_Sx\in\operatorname{im}A_T\). For each feasible \(e\), choose any exterior solution section \(y_0(e)\) and an exterior homogeneous kernel basis \(K_T\). Define
\[
  f_{S,T}(x,y_0(e)+K_T z)=g_S(x)+q_{S,x}(z),\qquad q_{S,x}(0)=0 .
\]
The row label \(k_S(x)\) consists of \(e\) and all nonconstant coefficients of \(q_{S,x}\). Two \(x\)'s with the same label yield exactly the same outside row up to the known sign \(g_S(x)\). This statement uses the entire compatible exterior affine fibre, not just a sampled suffix.

For an upper bound on the number of labels, fix a feasible syndrome \(e\) on both sides and reparameterize \(x\) and \(y\) by their affine solution fibres. Write the mixed coefficients as a matrix \(M_{S,e}\), with rows indexed by squarefree internal monomials of degree one or two and columns by squarefree exterior monomials of degree one or two, omitting constants on both sides. For each internal assignment, the exterior nonconstant coefficient vector is a fixed base plus \(M_{S,e}^T\) applied to its internal monomial feature vector. Thus there are at most \(2^{\operatorname{rank}M_{S,e}}\) labels at syndrome \(e\). An upper bound on the overall label count is \(\sum_{e\in\operatorname{im}A_S\cap\operatorname{im}A_T}2^{\operatorname{rank}M_{S,e}}\). For \(A=0\) this is simply one binary mixed-coefficient rank. Labels' feasibility may be nonlinear, and the estimate does not require finding assignments for all candidate labels.

## 2. Signed exact contraction by representatives

Use any binary tree over the variables, with leaf blocks of bounded size. A node stores, for each actually generated nonzero label \(k\), a representative \(p\) having that label and the number
\[
          F_S(k)=2^{-|S|}\sum_{x:k_S(x)=k}
                        (-1)^{f_S(x)+g_S(x)} .
\]
Leaves use direct enumeration. Suppose \(S=U\sqcup V\) has child representatives \(p_U,p_V\) for two chosen labels. Form \(p=p_U+p_V\) on disjoint coordinates and check its parent syndrome feasibility. If infeasible skip the pair. Otherwise compute its parent label and add
\[
      (-1)^{f_{U,V}(p_U,p_V)+g_S(p)+g_U(p_U)+g_V(p_V)}
                  F_U(k_U)F_V(k_V).                            \tag{1}
\]
Here \(f_{U,V}\) contains exactly the terms inside the parent involving both children; terms also involving the outside belong to the parent's mixed phase, not this term.

To verify (1), for any two true child assignments in the same respective labels, keep a parent-compatible exterior fixed and replace the first child by its representative, then the second. Each replacement keeps the syndrome and changes the phase of the terms involving that child and its exterior exactly by the difference of the two corresponding child gauges. This is independent of which compatible parent exterior was fixed. It follows both that the parent label is unchanged and that the resulting parent gauge has precisely the correction used in (1). The representative may therefore be chosen from any pair that generated the label: there is no need to solve for a witness to an arbitrary array of quadratic features. Exact zero inner sums need no representative. The root is scalar.

If every cut has at most \(2^w\) possible labels, time is \(2^{2w}\operatorname{poly}(n)\) using this direct contraction, with polynomial-size arithmetic for normalized dyadic entries. A supplied decomposition of small width is helpful, but no submodularity or general bound on this nonlinear feature width is asserted. For \(\deg f\le2\) it is closely related to the earlier rank-width contraction. The familiar width-based tensor simulation is not new (cf. [Markov–Shi](https://doi.org/10.1137/050644756), [Van den Nest et al.](https://arxiv.org/abs/quant-ph/0608060)); the point here is the arbitrary *cubic* cross features and affine-side gauge.

## 3. The quadratic exterior Gram of actually dropped signed entries

Approximate contraction can keep a small explicit list at each node. Let \(D_S\) be the signed table of entries actually produced at \(S\) and then dropped, after the earlier choices on its descendants. Define on the exterior
\[
 R_k(y)=1_{\{A_Ty=e_k\}}(-1)^{q_k(z)},\quad
 \mathsf G_{kl}=\mathbb E_y R_k(y)R_l(y).
\]
For distinct syndromes the Gram entry is zero. For equal syndrome it is \(2^{-\operatorname{rank}A_T}\) times the normalized quadratic Gauss sum of \(q_k+q_l\) on the kernel coordinate \(z\). Thus every needed entry can be computed exactly, and \(D_S^T\mathsf G D_S\ge0\) measures the **signed** combined drop, not the sum of individual absolute amplitudes.

For rigor, freeze the chosen lists and apply the drops in postorder. At each node, dropping an entire label is equivalent to inserting its keep indicator on the original assignments in that subtree. When processing node \(S\), every earlier indicator is either inside \(S\) (already accounted for in \(D_S\)) or in a disjoint exterior subtree; no earlier indicator belongs to an ancestor. All exterior indicators therefore multiply the exterior phase by a function of \(y\) bounded by one in absolute value. The physical correction caused by this drop has the form
\[
           \Gamma\,\mathbb E_y h_T(y)\sum_{k} D_S(k)R_k(y),
                    \qquad |h_T(y)|\le1 .
\]
Cauchy–Schwarz bounds its magnitude by \(|\Gamma|\sqrt{D_S^T\mathsf G D_S}\). Summing those bounds over the postorder gives a valid total observable error. If using raw integer node numerators instead of \(F_S\), the corresponding \(2^{-|S|}\) must also appear. Certified dyadic square-root upper bounds are enough. In particular a short kept list makes all those certificates computable without evaluating every dropped underlying path; the error might be too large to resolve a decision.

This can detect exact zero error from a nonzero signed drop because distinct quadratic rows need not be linearly independent. For example on exterior bits \(x,y\),
\[
   2(-1)^{xy}-1-(-1)^x-(-1)^y+(-1)^{x+y}=0.
\]
Its coefficient vector has positive Euclidean norm and zero signed exterior Gram energy. This special detection is different from assigning all individual high-rank paths a common magnitude.

## 4. Replay on the previously failed echo, without hiding sparse-truncation failure

The [pinned 9-wire six-layer regular echo](FactorRegularEchoStress.md) with exact bias \(3309/8192\) failed the four-pivot decision certificate and retained 69 raw cubic variables after Gaussian removal. It is reproduced here in two exact contractions. The uneliminated 101-bit time order uses at most 512 nonzero signed row labels and mixed-coefficient rank at most ten. On the 69-variable Gaussian residual, greedily choose the next coordinate minimizing the next raw binary mixed-feature rank: at most 936 nonzero labels and rank ten, again giving **exactly** \(3309/8192\) with the retained physical scale. These finite exact successes do not imply small interfaces at larger width. In particular the raw time order is allowed to exploit the small physical circuit width of this example.

With a cap of 64 signed rows on the raw sweep, the actual approximation is only \(1/8192\); the resulting Gram certificate is also far too large. This is a genuine approximation failure at that cap, not just a weak error bar. Sign-aware estimation alone does not guarantee that a particular retained list is good.

`python3 verify_factor_cubic_conditional_interfaces.py` independently checks 120 exact random cubic/affine contractions and their certified clipped variants (558 clipped labels), the Gram-null signed combination, and both exact contractions and the 64-list experiment on the stress case.
