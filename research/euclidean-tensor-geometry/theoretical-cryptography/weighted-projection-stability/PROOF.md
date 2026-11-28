# Weighted finite projection separation and Wasserstein stability

A fixed finite list of linear observations on atomic laws either fails to distinguish some pairs, or quantitatively distinguishes all pairs in every Wasserstein distance, uniformly over arbitrarily small atom weights. Giving the projected transports common marginals makes this dichotomy finite. We also extend the small generic lists of projections from equal-count multisets to arbitrary weighted laws, without discretizing the masses.

## 1. Results

Fix \(d,s,q\ge1\). Write \(\mathcal P_s(\mathbb R^d)\) for all probability measures with at most \(s\) atoms, with arbitrary positive real weights on their distinct support points. Let \(\mathcal A=(A_1,\ldots,A_q)\) be a fixed list of linear maps \(A_a:\mathbb R^d\longrightarrow\mathbb R^{r_a}\), with Euclidean norms on the input and outputs. The observation is the list of full pushforward laws. Say the list separates \(\mathcal P_s\) if equality of all observations implies equality of the two original laws. Put \(M=2ds\) and
\[
 D=2^{qs^2}(q+1)^{2s}.
\]
For \(1\le p<\infty\), let 
\[
 E_p(\mu,\nu)=\Big(\sum_{a=1}^q W_p((A_a)_\#\mu,(A_a)_\#\nu)^p\Big)^{1/p};
\]
for \(p=\infty\) take the maximum of the projected distances.

**Theorem 1: stability.** The list separates \(\mathcal P_s\) if and only if \(E_p\) is bi-Lipschitz equivalent to \(W_p\) there, for any (equivalently every) \(1\le p\le\infty\). More precisely, there is a finite constant \(K(\mathcal A,s)\) independent of \(p\) and the weights with
\[
 W_p(\mu,\nu)\le K(\mathcal A,s)D^{1/p}E_p(\mu,\nu),
 \qquad
 E_p(\mu,\nu)\le
       \big(\textstyle\sum_a\|A_a\|_{\mathrm{op}}^p\big)^{1/p}W_p(\mu,\nu), \tag{1}
\]
interpreting \(D^{1/\infty}=1\) and the operator-norm factor as a maximum at \(p=\infty\). If the entries are integral of absolute value at most \(H\), where \(H\ge1\), one can take \(K=2\sqrt{M}(\sqrt{2dM}H)^{M-1}\). With rational entries, multiply each row by a positive integer to clear its denominators, choose \(H\) for the resulting list, and multiply this bound by the largest such row multiplier. There is no claim of optimal dependence on \(s\) or \(H\).

**Theorem 2: finite exact criterion.** Whether a rational list separates \(\mathcal P_s\) is decidable by finitely many rational vertex and linear rank tests. If it fails, a counterexample exists with rational probability weights of common denominator at most \(D\) and integer positions of polynomial bit length in the input data and \(s\). In particular failure has an NP certificate for a unary support cap \(s\), or when complexity is measured in the actual size of the allowed atomic model. We do not claim a polynomial-time separation test for varying \(s\).

**Theorem 3: few generic directions for arbitrary weights.** Suppose \(d\ge2\), set \(b=2s\), and let
\[
 T=\left\lceil 4\log b\,\log(4\log_2 b)\right\rceil,\qquad q_0=2dT .
\]
For almost every list of \(q_0\) linear scalar observations, every set of between \(2\) and \(b\) distinct points has a singleton fiber in at least one observation. In particular the list separates \(\mathcal P_s\) simultaneously for all weights and satisfies (1). There are such lists with positive integral entries of bit length \(O(db\log(q_0b))\) per entry: uniform choices on an explicit finite integer grid succeed with probability at least \(1/2\). This is a positive-probability construction guarantee, not a polynomial-time certificate of success for a sampled list. In the other direction the usual switching cube obstruction applies, and more than \((d-1)(\lfloor\log_2 s\rfloor+1)\) directions are necessary. Our upper order is \(O(d\log s\log\log(s+2))\) for \(s\ge2\), not a determination of the exact minimum.

**Theorem 4: comparison to unrestricted laws and polynomial inversion in fixed dimension.** With the generic choice of Theorem 3 made at support cap \(s^d\) instead of \(s\), the same single list identifies every \(s\)-atomic probability law among **all** probability laws. Its inverse Wasserstein inequality holds against any competitor with finite \(p\)-moment (and at \(p=\infty\) whenever the projected distance is finite). For fixed \(d\) this still uses \(O_d(\log s\log\log(s+2))\) directions. Given their exact rational tables and rational directions, the \(s\)-atomic law can be computed by one ordinary rational linear feasibility program on at most \(s^d\) candidate points, hence by a deterministic polynomial bit algorithm for fixed \(d\). This stronger asymmetric conclusion uses more observations when \(d\) varies.

## 2. The polytope of synchronized transports

Use \(m,n\le s\) labelled atoms for \(\mu\) and \(\nu\), allowing labels to coincide, and let their masses be \(u_i,v_j\). A plan for the pushforwards under one map is representable on the same input labels, even when a fiber contains several of them: split a projected plan on each source-target fiber pair proportionally to the original source and target masses inside those fibers. Such a lift keeps all costs and satisfies all label marginals.

Consider the one polytope, independent of positions and maps, with nonnegative coordinates
\[
 (u_i,v_j,c_{a,ij}),\qquad
     \sum_i u_i=1,\qquad
     \sum_j c_{a,ij}=u_i,\qquad \sum_i c_{a,ij}=v_j
       \quad (a=1,\ldots,q).                                      \tag{2}
\]
The equation \(\sum_j v_j=1\) follows, and every plan and marginal entry is in \([0,1]\), so it is bounded. A point is a convex combination of its finitely many vertices. At a vertex its positive-coordinate columns in the equality matrix must be independent, since a dependence would give positive and negative feasible perturbations on just those coordinates. Choose a square nonsingular restriction to those columns and equally many rows. Cramer's rule gives one common integer denominator, the absolute determinant. A transport column has at most two unit entries and norm at most \(\sqrt2\). A marginal column has at most \(q+1\) unit entries and norm at most \(\sqrt{q+1}\). Thus the determinant, by the column form of Hadamard's inequality, is bounded by
\[
 2^{qmn/2}(q+1)^{(m+n)/2}\le D .
\]
Every positive flow entry at a vertex is at least \(1/D\), even when the original input weights are arbitrarily small and possibly irrational. That vertex finding is used to decompose plans and certify a finite set, not to bound the complexity of enumerating all vertices.

Given any support pattern of the flows, define its homogeneous linear coincidence system in \(z=(x_1,\ldots,x_m,y_1,\ldots,y_n)\):
\[
             A_a(x_i-y_j)=0\qquad\text{when }c_{a,ij}>0.             \tag{3}
\]
Take a maximal independent choice of scalar rows \(R\) of (3). If \(R\) is empty the kernel is the whole position space and no adjustment is necessary. Otherwise orthogonal projection from \(z\) to \(\ker R\) moves it by at most \(\|Rz\|_2/\sigma_{\min}(R)\), where the smallest singular value on the row space is positive. All possible choices come from a finite set of rows with at most \(M\) columns. If all active vector displacements under their maps are of Euclidean norm at most \(e\), then \(\|Rz\|_2\le \sqrt{M}e\). One constant \(K\) valid for all patterns is twice \(\sqrt M\) times the maximum reciprocal smallest singular value among the independent nonempty choices, or any larger positive number. There is no division for an empty system. If the rows have integer entries of magnitude at most \(H\), a row has at most \(2d\) such entries. The product of the positive singular values is \(\sqrt{\det RR^{\mathsf T}}\ge1\), while every singular value is at most \(\|R\|_F\le\sqrt{2dM}H\). This proves the displayed bound for \(K\); clearing rational denominators changes the pointwise residual by at most the largest row multiplier.

## 3. Stability after mixture of vertex plans

Assume separation. For finite \(p\), fix the original labelled atom locations, and choose for each projection an optimal \(p\)-transport plan on the labels. Together the plans and the original marginals give one point of (2). Write it as the convex combination with weights \(\theta_v\) of vertices \(v\). The **locations are the same** in all of these components; only their masses and prescribed plans change. At a vertex denote the resulting laws at those locations by \(\mu_v,\nu_v\), and the sum of the given projected \(p\)-costs by
\[
 {\cal E}_{v}=\sum_{a,i,j} c_{a,ij}^{v}\|A_a(x_i-y_j)\|_2^p .
\]
The vertex plans need not themselves be optimal. Their costs still sum exactly:
\(\sum_v\theta_v{\cal E}_{v}=E_p(\mu,\nu)^p\), since the cost is linear in the plan coordinates at fixed locations.

All active displacements at this vertex are bounded by \((D{\cal E}_v)^{1/p}\). Project the labelled locations onto the linear kernel in (3). For the new pair, the same plans now have zero cost in every projection. Both new laws still have at most \(s\) atoms, since moving labels can never create more than their count. They are equal by separation. Coupling each old labelled law with its moved version along labels shows that each distance is at most the Euclidean norm of the total location adjustment; the two original laws therefore satisfy
\[
            W_p(\mu_v,\nu_v)^p\le K^pD\,{\cal E}_{v}.
\]
The convex mixture of ambient plans is a plan for the original \(\mu,\nu\). Summing the bounds proves the first inequality (1) for finite \(p\). This mixture step is essential; a tiny positive weight in one original plan would not by itself justify a linear error bound from (3).

For \(p=\infty\) choose optimal bottleneck plans on the labels and use (3) directly, without decomposing (2): every positive entry already has displacement at most \(E_\infty\), independent of its mass. The same movement proof works and gives (1). The upper inequality follows by pushing forward any ambient coupling and the operator norm. Conversely, if a lower bound holds for even one \(p\), equal projections force \(W_p=0\), so the two laws are equal. This proves Theorem 1 for maps of all output ranks; no property of ordering projections in one dimension is used.

## 4. Exact criterion and small failure certificates

It suffices to use \(m=n=s\) in (2), by zero-mass labels. For each vertex \(v\), calculate the kernel \(N_v\) of (3). Form equivalence classes of the \(m+n\) labels by putting two labels together exactly when their entire position vectors agree identically on \(N_v\). These universal equalities are linear rank tests; all labels in a class have one forced position, and there may also be coincidences not forced by the system. For each class calculate the left marginal mass minus the right marginal mass of the vertex. The criterion is that each of these differences is zero at every vertex.

To prove necessity, suppose a class has a nonzero difference. Choose a point of \(N_v\) avoiding all unwanted coincidences between different classes. Each unwanted coincidence is a proper linear subspace of \(N_v\); their finite union cannot exhaust a real vector space. At these locations the two vertex marginals really differ, and the plans give zero projected observations of their difference. To prove sufficiency, suppose that some original weighted pair fails. All their lifted projection plans can be chosen with zero cost, so after decomposing the point of (2), each vertex with positive mixture weight has only active edges of zero displacement at those same original locations. The locations lie in \(N_v\) for each such vertex. If all forced classes are balanced, any accidental mergers of them are balanced as well and the vertex laws at those locations agree. Mixing them would make the original pair identical, a contradiction.

For rational maps, (3) can be cleared to integral coefficients of absolute value at most \(H\). A basis of the kernel \(N_v\) can be chosen with integer vectors of coordinate size at most \(\max(1,M!H^M)\). Indeed, select a maximal nonsingular row-column minor and solve for pivot coordinates as functions of free ones by Cramer's rule, then multiply each resulting free-coordinate vector by that determinant. If the basis has \(\ell\) vectors, take their linear combination with coefficients \(1,t,\ldots,t^{\ell-1}\). For any pair not forced equal, at least one coordinate of their difference is a nonzero polynomial in \(t\) of degree at most \(\ell-1\). Thus at most \((\ell-1)\binom{m+n}2\) integers are forbidden; an integer \(t\) from \(1\) to one larger than that bound is enough. (If no distinction is possible then all classes are already one balanced class.) The resulting positions have polynomial bit length, since \(\ell\le M\). Vertex masses have common denominator at most \(D\), which has polynomial bit length in \(q,s\). A certificate need supply just the two rational tables with those positions and masses: summing rational weights on exactly equal images and on exactly equal original positions verifies failure. Rational atom coordinates suffice in particular even if the original failure was over arbitrary reals. This proves Theorem 2.

## 5. Few generic observations without matching the masses

The combinatorial input is an extension of the graph argument for equal-count sorting projections. A color on a finite graph may be equipped with nonnegative edge weights so that every vertex has weighted degree exactly one in this color. Its edges have positive weight when included, and loops are not used. The unweighted graph used for connectivity is its support. Unlike a matching, this can be done on an odd projection fiber.

We first show a connectivity statement. Suppose there are \(b'\) vertices, with \(2\le b'\le b\), and at least \(q_0=2dT\) colors of the indicated kind. Keep exactly \(q_0\). For \(U\) a subset of vertices write \(e(U)\) for the **total weight**, summed across all colors, of the edges contained in \(U\). Among \(|U|\ge2\) choose \(W\) maximizing \(e(U)/(|U|\log |U|)\), let \(w=|W|\), and call this value \(\rho\). Taking the full vertex set gives \(\rho\ge q_0/(2\log b')\). For \(A\subset W\), \(1\le a=|A|\le w/2\), maximality applied to \(A\) and \(W\setminus A\) gives crossing weight at least
\[
 \rho\left(a\log\frac wa+(w-a)\log\frac w{w-a}\right).
\]
Within one color its crossing weight is at most \(a\), by the weighted degree condition. So the number of crossing colors is at least \(\rho\log(2w/a)\). Here \((u-1)\log(u/(u-1))\ge\log2\) for \(u=w/a\ge2\); it is increasing since its derivative is \(\log(1+1/(u-1))-1/u\ge0\).

Choose a uniformly random ordering of the colors, and let \(X_j\) be the number of connected components on \(W\) after the first \(j\) colors. Given \(X_j=x>1\) and all the first colors, no used color crosses any component. The expected number \(Y\) of components of size at most \(w/2\) crossed by the next color is at least
\[
             \frac{\rho}{q_0}\sum_{\text{small components }B}
                                      \log\frac{2w}{|B|}
             \ \ge\ \frac{\rho}{q_0}x\log x .
\]
For the last inequality, if all components are small, Jensen gives \(x\log(2x)\). Otherwise the \(x-1\) small components have total size at most \(w/2\), giving \((x-1)\log(4(x-1))\ge x\log x\); one uses \(x-1\ge x/2\) and \(2^{x-1}\ge x\) for integer \(x\ge2\). The new color reduces component count by at least \(Y/2\): every connected group of affected old components has at least two members. Therefore the drop in log count is at least \(Y/(2x)\). Iteration gives
\[
 \Pr[X_T>1]\le \frac{\mathbb E\log X_T}{\log 2}
          \le \log_2 b\,\exp\!\left(-T/(4\log b)\right)\le\frac14 .
\]
This works even if the first colors already connect \(W\), in which case the log count stays zero. Partition a uniformly random ordering into \(2d\) blocks of length \(T\). Each block alone fails to connect \(W\) with probability at most \(1/4\), because it has the same marginal law as the initial block. The expected number of failures is at most \(d/2\), so some partition has at least \(d\) successful blocks. In particular there are \(d\) spanning trees of \(W\) whose color sets are pairwise disjoint.

Now let \(z_1,\ldots,z_{b'}\) be distinct points and assume that no observation produces a singleton fiber among them. In each fiber of color \(a\), put edge weight one on its only pair when the fiber has size two, or put weight \(1/2\) around a cycle through that fiber if it has at least three vertices. Put no edges across fibers. This is the exact weighted-degree-one hypothesis, with \(b'\) vertices and no duplicated copies depending on the masses. Apply the graph statement. An edge \((i,j)\) of color \(a\) imposes \(A_a(z_i-z_j)=0\). On the \(w\) tree vertices translate one anchor to zero. The union of the \(d\) trees gives a square system of \(d(w-1)\) rows in \(d(w-1)\) unknowns. Its determinant as a polynomial in the scalar row vectors \(A_a\) is not identically zero: set every color of the \(l\)-th tree to the \(l\)-th standard coordinate functional, for \(1\le l\le d\). There is no conflict between these substitutions. Each tree then forces one coordinate of all its vertices to be equal to the anchor coordinate, so the specialized system is nonsingular. Thus for generic observations its actual kernel contains only the coincident locations, violating distinctness.

There are only finitely many possible subsets and colored tree patterns on labels in \(\{1,\ldots,b\}\). For a concrete upper bound on the degree of their nonzero product determinant polynomial one may use
\[
                          B=db\,2^b(q_0 b^2)^{db}.
\]
Indeed there are at most \(2^b\) choices of the vertex set; an ordered list of at most \(db\) edge-color choices describes all trees for that set, using a fixed tree order and length depending on its size. There are at most \(q_0b^2\) choices per edge, and the degree of each determinant is at most \(db\). Outside the common bad polynomial's zero set every set has the singleton property, so the conclusion holds for almost all real lists. For a finite grid take each coefficient of each direction independently uniform from \(\{1,\ldots,2B\}\). By the elementary polynomial zero bound on a product grid (induction in the last variable), failure has probability at most \(B/(2B)\). This gives the stated integer sizes and a nonconstructive existence guarantee with a finite random sampler. No product polynomial need be expanded to sample directions.

If two distinct weighted probability laws of size at most \(s\) have the same observations, cancel the shared masses. The residual signed measure is nonzero, has at most \(2s\) distinct support points, and every nonempty observation fiber has zero total signed mass. A singleton fiber is impossible. This proves the weighted conclusion and shows why unweighted matchings are not required.

For the elementary lower bound, partition \(q\) directions into \(g=\lceil q/(d-1)\rceil\) nonempty groups of size at most \(d-1\). In each group's common kernel choose a nonzero vector \(v_i\). Choose scalar multiples of these vectors so that their subset sums are all distinct; the bad conditions exclude only a finite union of proper linear subspaces of the scalar choices. The convoluted signed measure \(\bigast_i(\delta_0-\delta_{v_i})\) has \(2^{g-1}\) positive and \(2^{g-1}\) negative atoms; its pushforward vanishes in every direction by the corresponding zero factor. After normalization this rules out \(q\) whenever \(2^{g-1}\le s\), yielding the claimed lower bound. The switching cube itself is classical.

## 6. Arbitrary competitors via the finite coordinate grid

Apply Theorems 1 and 3 at cap \(S=s^d\). Throughout this section put \(K_S=K(\mathcal A,S)\), \(D_S=2^{qS^2}(q+1)^{2S}\), and let \(L_p\) be the upper operator-norm factor of (1). The scalar direction matrix spans the dual space because the list distinguishes any two Dirac masses. Choose \(d\) independent directions as rows of an invertible matrix \(B\).

Fix an \(s\)-atomic law \(\mu\); let \(C_1,\ldots,C_d\) be its supports in these basis directions. If any probability law has the same observations as \(\mu\), its image by each selected direction lies in its respective \(C_i\) almost surely. The intersection of those \(d\) probability-one events confines it to
\[
                    \mathcal G=B^{-1}(C_1\times\cdots\times C_d).
\]
This grid has at most \(s^d\) points. The candidate law is thus finite automatically; no assumption of finitely many original occurrences or of rational weights is used to obtain uniqueness.

For stability let \(\nu\) be the arbitrary competing law. For each \(C_i\) choose a Borel map \(r_i:\mathbb R\to C_i\) to a nearest point (fix ties by any order). Round \(x\) to
\[
 {\cal R}(x)=B^{-1}\big(r_1((Bx)_1),\ldots,r_d((Bx)_d)\big),\qquad
 \nu'={\cal R}_\#\nu.
\]
It is supported on \(\mathcal G\). With \(\kappa=\|B^{-1}\|_{\rm op}\) the pointwise movement is at most \(\kappa\sum_i\operatorname{dist}((Bx)_i,C_i)\). The \(p\)-norm of each summand under \(\nu\) is at most the projected \(W_p\) to the corresponding marginal of \(\mu\), because in any projected coupling the other endpoint belongs to \(C_i\). This argument includes the essential supremum. Coupling along the deterministic map and taking the \(p\)-norm proves
\[
        W_p(\nu,\nu')\le \kappa d\,E_p(\mu,\nu).
\]
Thus \(E_p(\mu,\nu')\le(1+L_p\kappa d)E_p(\mu,\nu)\) by the triangle inequality in each observation and the upper bound of (1). Apply the lower bound to \(\mu,\nu'\) and use the ambient triangle inequality to get
\[
 W_p(\mu,\nu)\le
       \big[\kappa d+K_S D_S^{1/p}(1+L_p\kappa d)\big] E_p(\mu,\nu).
\]
At \(p=\infty\) there is nothing to prove if \(E_\infty=\infty\); otherwise the rounding coupling itself proves that \(\nu\) has bounded support up to null sets and all relevant distances are finite. These bounds make no assumption about a mass floor, distance between grid points, or the support size of \(\nu\).

For the exact inversion algorithm, find \(d\) independent rational directions by elimination, form the displayed explicit grid, and discard a candidate grid point if its image in any observation is not in that observed support. Assign an unknown nonnegative mass to each remaining point. For each observed value and direction require that the total assigned to its fibre equals the observed rational probability; also require total one. This rational linear system with nonnegativity has the true law as a feasible point, by the promise on the data. Every feasible point is itself a probability law with those observations, so by uniqueness the feasible set is a singleton. Exact rational linear programming then computes it in polynomial bit time in the grid and table sizes. The grid computation, tests for exact scalar equality, and rational projections use polynomial bit time as well. At fixed \(d\) the number of grid variables is polynomial in \(s\). No claim is made about a polynomial algorithm in variable dimension \(d\) or from noisy tables, and no test of universal separation is required to use the linear program on a list that is promised to have the stated property.
