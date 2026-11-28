# Critical rank windows for tensor-direction matrices over a finite field

Columns independently sampled in prescribed tensor directions have many forced zero or correlated entries, even when each scalar input column is uniform. We identify their exact finite rank fluctuations in the strictly balanced case, and an entire two-layer class in which structured off-diagonal sharing becomes genuinely uniform only after passing to finite kernel and cokernel spaces.

The model evaluates a supplied **forward** linear pushforward of a uniform source. All directions, dimensions and realized matrices are known. There is no hidden parameter, key or scheme-specific reduction.

## 1. Model and rank laws

Fix a field \(F=\mathbb F_q\). Let nonzero vectors \(v_e\), \(e\in I\), in a fixed \(F\)-space \(W\) span \(W\), with \(I\) fixed. To a width \(m_e=m_e(n)\) associate an independent uniform \(n\times m_e\) matrix \(G_e\). Define the random linear map
\[
 M_n:\bigoplus_{e\in I} F^{m_e}\ \longrightarrow\ W\otimes F^n,
                   \qquad M_n(x)=\sum_e v_e\otimes G_e x_e.            \tag{1}
\]
Write \(r(J)=\dim\langle v_e:e\in J\rangle\). A diagonal group with direction space \(W\) is **strictly balanced** here if
\[
 m_e/n\to\gamma_e>0,\qquad
         \gamma(I)=r(I),\qquad \gamma(J)<r(J)
                  \quad(\varnothing\ne J\subsetneq I).                \tag{2}
\]
The excess \(\ell=\sum m_e-nr(I)\) is assumed to be an eventually fixed integer. Define \(D_\ell\) to have the usual limiting iid column-nullity law of an \(N\times(N+\ell)\) uniform \(F\)-matrix:
\[
 \Pr(D_\ell=d)=
    \frac{q^{-d(d-\ell)}\,C_\infty(q)}{C_d(q)C_{d-\ell}(q)},\qquad
    d\ge\max(0,\ell),\quad C_k(q)=\prod_{j=1}^k(1-q^{-j}).             \tag{3}
\]
This follows from finite rank counting, or the ordinary limiting finite-field rank law of [Fulman–Goldstein](https://arxiv.org/abs/1211.0504), transposing if needed.

**The single-group result.** Under (2), \(\dim\ker M_n\Rightarrow D_\ell\). There is also a stronger left-kernel assertion. For every fixed \(t\), with probability tending to one, *every* independent \(t\)-tuple of linear forms \(\alpha_1,\ldots,\alpha_t\) annihilating \(M_n\) has independent tensor coordinates: the associated map
\[
  W\otimes F^t\longrightarrow (F^n)^*,\qquad
  w\otimes(a_1,\ldots,a_t)\longmapsto
                     \big[z\mapsto\textstyle\sum_i a_i\alpha_i(w\otimes z)\big]
                                                                         \tag{4}
\]
is injective. This is vacuous when the left kernel has dimension below \(t\).

**The two-layer result.** More generally decompose the direction space as
\[
        W=(U_1\oplus\cdots\oplus U_p)\oplus(V_1\oplus\cdots\oplus V_h),
                    \qquad U=\bigoplus_{i=1}^p U_i .
\]
Partition the direction indices into \(p\) prefix groups and \(h\) suffix groups. A direction of prefix group \(i\) lies in \(U_i\), and these directions span \(U_i\). A direction of suffix group \(j\) lies in \(U\oplus V_j\); its projections onto \(V_j\) are nonzero and span \(V_j\). All the respective diagonal ensembles, on the \(U_i\)'s and on the \(V_j\) projections, satisfy (2), with excesses \(\ell_i,\ell'_j\). For suffix group \(j\) put
\[
             R_j=U\cap\operatorname{span}\{v_e:e\text{ in suffix }j\}.
\]
Say it touches prefix \(i\) if its projection to \(U_i\) is nonzero. Define a finite limiting experiment:

1. Independently draw \(d_i\sim D_{\ell_i}\) and \(b_j\sim D_{\ell'_j}\); let \(a_i=d_i-\ell_i\).
2. Conditional on these draws, take a matrix \(L:\bigoplus_j F^{b_j}\to\bigoplus_i F^{a_i}\), with all entries independent uniform in block \((i,j)\) if \(j\) touches \(i\), and zero in that block otherwise.

Then the original column nullity converges to
\[
                           \sum_i d_i+\dim\ker L.                     \tag{5}
\]
Thus the limiting law depends on the remaining cross-direction arrangement **only through the touches**, not on \(\dim R_j\) or the correlations among its projections. In particular one common diagonal line spilling into several prefix spaces can yield independent finite couplings into all their cokernels. The absence of a touch makes the corresponding reduced block exactly zero.

For the forward interpretation, a uniform \(X\) on \((W\otimes F^n)^*\) is sent through the supplied \(M_n^*\). Its conditional law, given the realized matrices, is uniform on its image, so its distance from uniform output is exactly \(1-q^{-\dim\ker M_n}\). Thus (3) or (5) gives the limiting law of this conditional TV; it is not a statement averaged by resampling the matrix with each draw.

## 2. An equality rule for tensor spans

We use an elementary consequence of strict matroid balance. Under (2), the vector \((\gamma_e)\) is a convex combination of incidence vectors of all direction bases, with positive coefficients on **every** basis. For the convex hull assertion, sort any weight vector, and write its dot product with \(\gamma\) as the last weight times \(r(I)\) plus a nonnegative combination of the successive initial-segment loads. Replace them by ranks. The greedy basis simultaneously attains those ranks, hence maximizes the weight over the bases; separation gives the convex hull statement. Positivity on every basis follows because one can subtract a sufficiently small positive multiple of any one basis incidence vector and rescale to preserve the inequalities, by their strictness and \(\gamma_e>0\), and then average such decompositions over bases. This is the base-polytope rule of [Edmonds](https://people.ece.uw.edu/bilmes/classes/ee563/ee563_spring_2014/lecture16_presented.pdf).

Fix subspaces \(L_e\le F^t\) and \(P=\sum_e v_e\otimes L_e\). For every direction basis \(B\), \(P\) contains the direct sum of these spaces over \(e\in B\). Therefore
\[
                          \dim P\ \ge\ \sum_e\gamma_e\dim L_e.        \tag{6}
\]
Equality forces every basis sum \(\sum_{e\in B}\dim L_e\) to equal \(\dim P\). Fix a basis \(B\) and put an edge between an index \(j\notin B\) and a basis index \(i\) if the \(v_i\) coefficient of \(v_j\) is nonzero. Then \(B-i+j\) is a basis, so \(\dim L_i=\dim L_j\) across the edge. Also \(v_j\otimes L_j\subset P=\bigoplus_{i\in B}v_i\otimes L_i\). Projection onto that coefficient gives \(L_j\subset L_i\) and hence equality. This graph is connected: otherwise the component spans are direct (the basis indices are disjoint and every nonbasis vector lies in its component span), contradicting the strict load inequality on every nonempty proper component and total load \(r(I)\). A single index is allowed. Thus equality in (6) holds exactly when all \(L_e\)'s are the same, and \(P=W\otimes L_e\) in that case.

We will also use the inequality with an arbitrary \(S\le W\otimes F^t\): put \(L_e=\{u:v_e\otimes u\in S\}\), so
\[
                      \dim S\ge\sum_e\gamma_e\dim L_e .
\]
Equality forces \(S=W\otimes L\) for a common subspace \(L\), by equality in both inclusions proving it. These two rigid equality statements are the source of the universality.

## 3. Right and left kernel moments

For \(t\ge0\) let \(J_t(d)=\prod_{\nu=0}^{t-1}(q^d-q^\nu)\), the number of injective maps \(F^t\to F^d\); take \(J_0=1\). For each ordered independent \(t\)-tuple in the domain of (1), write its component columns as \(T_e\in F^{m_e\times t}\). If its row span is \(L_e\le F^t\), the number of such component matrices of that specific span is \(J_{\dim L_e}(m_e)\). The tuple is independent exactly when \(\sum_e L_e=F^t\). For every fixed tuple, each of the \(n\) rows of \((G_e T_e)_e\) is independent, and for group \(e\) uniform on \(L_e\). Hence the probability that the tuple lies in the kernel equals
\[
                              q^{-n\dim\sum_e v_e\otimes L_e}.         \tag{7}
\]
The contribution of any type \((L_e)\) to the expectation of \(J_t(\dim\ker M_n)\) is at most \(q^{\sum_e m_e\dim L_e-n\dim P}\). Using (6) and (2), every strict type is exponentially small for fixed \(t\), and there are only finitely many types. By the equality rule and the independence condition the only remaining type is \(L_e=F^t\) for all \(e\), giving
\[
  q^{-nr(I)t}\prod_e J_t(m_e)\longrightarrow q^{t\ell}.                 \tag{8}
\]
All such moments match the iid experiment. The first moment gives tightness of the nullities, and the next moment gives uniform integrability of every fixed moment \(J_t\). These moments determine the law, as seen from the generating function
\[
 \mathbb E\prod_{\nu=0}^{D-1}(1+zq^\nu)
      =\sum_{t\ge0} q^{t(t-1)/2}
                   \frac{\mathbb E J_t(D)}{|GL_t(q)|}\,z^t.           \tag{9}
\]
For \(\mathbb EJ_t(D)=q^{t\ell}\) the series is entire and absolutely integrable for each complex \(z\), by the coefficient bound and the nonnegative coefficient formula at \(|z|\). Evaluating at \(z=-q^{-k}\), \(k=0,1,\ldots\), cancels terms with \(D>k\); the coefficient of \(\Pr(D=k)\) is nonzero. This recovers all probabilities recursively. The classical iid model has the same moments by direct rank counting and uniform integrability, giving (3).

For the stronger left assertion, count independent ordered \(t\)-tuples of forms \(\alpha_i\) whose associated map (4) has a specified kernel \(S\le W\otimes F^t\). There are at most \(q^{n(r(I)t-\dim S)}\) maps with that kernel. The probability that the forms annihilate every independent \(G_e\) column is
\[
                           q^{-\sum_e m_e(t-\dim L_e)},               \tag{10}
\]
where \(L_e=\{u:v_e\otimes u\in S\}\); the restriction of (4) at \(v_e\) has rank \(t-\dim L_e\). The leading exponent for each type \(S\) is \(-\dim S+\sum_e\gamma_e\dim L_e\). If it vanishes then \(S=W\otimes L\), but independence of the forms excludes \(L\ne0\), since that would give a nonzero coefficient vector of an identically zero linear combination. All nonzero \(S\)'s are therefore exponentially suppressed. A union bound over their finite types proves (4).

## 4. A marked moment lemma for the finite off-diagonal quotient

Write (1) for the two-layer model as
\(\begin{pmatrix}A&B\\0&D\end{pmatrix}\), with \(A=\bigoplus_i A_i\) and \(D=\bigoplus_j D_j^{(n)}\) the diagonal linear maps. For every realization,
\[
     \dim\ker M_n=\dim\ker A+\dim\ker\{\overline B:\ker D\to\operatorname{coker}A\},
                                                                         \tag{11}
\]
where \(\overline B\) is the off-diagonal map modulo \(\operatorname{im}A\). Denote the realized cokernel dimensions of \(A_i\) by \(a_i^{(n)}\).

First restrict the prefix realization to bounded cokernel dimensions; the complement can be made arbitrarily small by (3). With probability tending to one on this restriction, all these left kernels satisfy the full tensor-coordinate regularity (4), by the finite union over allowed dimensions. Their coordinate spans in \((F^n)^*\) are moreover jointly in direct sum. To see the latter, each prefix's distribution is invariant under applying an arbitrary \(GL_n(q)\) on the copy factor \(F^n\), because all primitive column vectors were uniform. Thus conditioned on its dimension and regularity its coordinate span is uniform among subspaces of its dimension \((\dim U_i)a_i^{(n)}\). Those subspaces are independent across prefixes. A fixed number of bounded-dimensional independently uniform subspaces are in direct sum with probability \(1-o(1)\), by bounding their nonzero intersections one at a time. Call such a prefix realization good.

Fix a good prefix and bases for its cokernels, and fix a suffix group \(j\). Write \(Y_j=\bigoplus_{i:\,j\ \mathrm{touches}\ i} F^{a_i^{(n)}}\). The map \(R_j\otimes F^n\to\operatorname{coker}A\) has image exactly \(Y_j\). Indeed its image vanishes in untouched coordinates. For any nonzero linear functional on the touched cokernel coordinates, select one touched \(i\) where its coefficients are not all zero and \(w\in R_j\) whose \(U_i\)-component is nonzero. Evaluation of this combination on the \(i\)-component is a nonzero form on \(F^n\) by (4). The other components cannot cancel it since their coordinate spans are in direct sum. This proves surjectivity by the dual criterion.

For an injective \(t\)-tuple \(T\) in the suffix domain, use the row-span types from (7) for the projected diagonal directions in \(V_j\). Only the tuples with all component row spans \(F^t\) contribute to leading moments, independently of any extra requirement. For each such tuple, condition on \(D_j^{(n)}T=0\). Since \(G_e T_e\) has independent uniform \(F^t\)-rows, the condition is exactly one fixed linear relation space per copy coordinate. Under it the off-diagonal images \(B_jT\) of the \(t\) columns are independent uniform on \(R_j\otimes F^n\): the group-direction coefficient space for a row is the kernel of the projection direction sum into \(V_j\), and its image under the \(U\)-direction sum is precisely \(R_j\). Surjectivity above gives independent uniform quotient images on \(Y_j\). This is a conditional statement for each fixed tuple, not yet for a randomly chosen basis of the actual kernel.

To carry it to the whole random kernel, put \(d=\dim\ker D_j^{(n)}\); for a fixed subspace \(Z\le Y_j\) put \(e_Z=\dim(\overline B_j|_{\ker D_j^{(n)}})^{-1}(Z)\). For \(0\le s\le t\), count injective \(t\)-tuples of diagonal kernel vectors whose first \(s\) images lie in \(Z\). The count is
\[
  J_s(e_Z)\prod_{\nu=s}^{t-1}(q^d-q^\nu)
                    =q^{s(t-s)}J_s(e_Z)J_{t-s}(d-s),                  \tag{12}
\]
with both sides zero when \(d<s\). By the preceding conditional uniformity, (7)–(8), and the negligible contribution of the other row-span types, its expectation tends to
\[
                            q^{t\ell'_j-s(\dim Y_j-\dim Z)}.           \tag{13}
\]
The error tends to zero uniformly over good prefixes of given fixed dimensions, since the generic tuple law is exactly uniform there and the error for other types is bounded by the unconditional diagonal moment. All quantities have uniformly integrable moments because (12) counts a subset of the tuples counted by \(J_t(d)\).

Here are details that identify the law rather than just its moments. For each fixed \(s,Z\), consider the nonnegative mass on \(d\ge s\) given by
\(\mathbb E[J_s(e_Z)1_{\{d=k\}}]\) at \(k=d\). The moments (12) give all of its \(J_u(d-s)\) moments. Formula (9) applied to this mass and variable \(d-s\) is entire: (13) gives a bound \(q^{O(u)}\) on these weighted moments for fixed \(s,Z\). The same negative evaluation points recover this mass, recursively. Thus one knows for each \(d\) every \(J_s(e_Z)\) moment restricted to that \(d\). Since \(0\le e_Z\le d\), the triangular finite system over \(s=0,\ldots,d\) then gives its distribution. In particular one knows the probability, jointly with each \(d\), of the event \(e_Z=d\), which means the image of the reduced map is contained in \(Z\). As \(Z\) runs over the subspaces of a fixed finite \(Y_j\), lattice inversion (subtracting smaller subspaces) determines the joint law of \(d\) and the image subspace.

The experiment \(d\sim D_{\ell'_j}\) followed by an independent uniform \(\operatorname{Hom}(F^d,Y_j)\) has exactly the moments (13), by testing its action on any fixed independent tuple. Tightness of \(d\), finiteness of the possible image subspaces, uniform integrability, and the uniqueness just proved give convergence to that experiment, uniformly along good prefix sequences of any fixed dimensions. Conditional on the prefix, the suffix groups are independent. The sum of their finite image subspaces determines the rank of \(\overline B\). Thus the conditional product of these experiments yields exactly the block matrix \(L\) in Section 1. Removing the bounded-prefix cutoff using tightness, then applying (11), proves (5).

## 5. Consequences and scope

A simple nontrivial test has \(W=F e_1\oplus F e_2\). A prefix group of direction \(e_1\) uses \(n-1\) columns. The suffix uses directions \(e_2\) and \(e_1+e_2\), with total \(n+1\) columns and limiting fractions \(1/2,1/2\). They are strictly balanced after projecting onto \(F e_2\). The suffix spill touches the prefix, so (5) gives a limiting probability of zero nullity equal to
\[
       \Pr(D_{-1}=0)\Pr(D_1=1)(1-q^{-1})
                      = C_\infty(q)^2/(1-q^{-1}).
\]
If instead both suffix directions are \(e_2\), the diagonal laws are identical but the cross projection is absent, and zero nullity is impossible for every \(n\). This shows why the critical law is not given by the diagonal deficiencies alone. For a correlated-to-independent example, take two prefix lines and suffix directions \(e_3,e_3+e_1+e_2\); the single spill line has nonzero projection to both prefixes, and the limiting off-diagonal maps to both cokernels are independent uniform.

For fixed field and numbers of groups, the limiting experiment can be evaluated to any additive precision in time polynomial in the reciprocal precision. The factors in (3) give \(q^{-d(d-\ell)}\) tails up to a constant, so truncating all draws at \(O(\sqrt{\log(1/\epsilon)}+\max|\ell|)\) loses at most \(\epsilon\). Enumerate the finite dimensions and the matrices \(L\) up to this bound, using at most \(q^{O(\log(1/\epsilon))}\) candidate matrices, and approximate \(C_\infty\) by a finite product with its geometric truncation bound. This approximates the limiting law, not a claimed uniform finite-\(n\) rate.

[Ordinary finite-field rank laws](https://arxiv.org/abs/1211.0504) and the moment method for [block triangular cokernels](https://arxiv.org/html/2411.11085v2) are useful precedents. The latter uses independent balanced entries in the constituent blocks and a growing sequence of blocks, not repeated primitive columns shared between diagonal and off-diagonal coordinates as here. The [field flat-source window](https://github.com/mxym/math/commit/02d52a59e24e0de077124d5f98cab1a29d9ae667) assumes a uniform field matrix on a fixed product support, whereas (1) is a tensor-direction ensemble with unequal loads, and the multi-output critical dependence here comes from the geometry of the diagonal tensor spans. The result is for fixed field, directions, two-layer structure and constant excess, not for arbitrary increasing structures, other alphabets, unknown data, or a cryptographic claim. The accompanying checker gives finite algebra replays for the equality rule, lift projection, and marked count ingredients.
