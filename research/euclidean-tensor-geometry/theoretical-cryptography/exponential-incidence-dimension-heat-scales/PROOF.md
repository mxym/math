# Exponential incidence dimension and singular scales of Gaussian heat families

Freezing positive exponential weights converts many critical-point equations into algebraic incidence problems. This operation does not itself reconstruct those weights, and the complex algebraic fibres can be much larger than the relevant real fibres. We prove a real dimension bound using only the dimensions of the algebraic problems with weights frozen. For Gaussian covariance families this shows that the complete locus of degenerate spatial critical points has codimension at least one in the scale parameters, uniformly without genericity assumptions on the mixture.

## 1. An incidence dimension theorem

Let \(U\subseteq\mathbb R^n\) be an open semialgebraic set, \(p=(p_1,\ldots,p_m):U\to\mathbb R^m\) a real analytic semialgebraic map, and \(R\subseteq U\times(0,\infty)^m\) a semialgebraic relation. Semialgebraic definitions are allowed arbitrary real constants. Write \(R_u=\{z\in U:(z,u)\in R\}\). If every \(R_u\) has real dimension at most \(h\), then
\[
     E=\{z\in U:(z,e^{p(z)})\in R\}
              \quad\text{has real dimension at most }h.          \tag{1}
\]
Here \(e^{p(z)}\) is taken coordinatewise, and real dimension can be taken in the o-minimal ordered field with the exponential function. In particular finite real fibres imply that \(E\) is finite globally, even on an unbounded domain. The hypothesis is on actual positive real fibres rather than fixed-dimensional complex Zariski closures. An empty relation or empty incidence makes the assertions immediate.

For \(h\ge1\) the dimension conclusion is sharp: let \(U=\mathbb R^{2h}\), \(z=(x,y)\), \(p(z)=x\), and \(R_u=\{(x,y):y=u\}\). The actual incidence is the graph of \(e^x\), of dimension \(h\). A singleton also makes the \(h=0\) conclusion sharp. The theorem fails if one drops semialgebraicity of the phase and keeps only analyticity: on \(U=(0,\infty)\), use \(p(z)=\log z\) and \(R_u=\{u\}\). Every frozen fibre is a singleton but the incidence is all of \(U\).

**Proof of (1): the upper bound on a chart.** Let \(z=\zeta(s)\), \(s\in\mathbb R^D\) open, be a real analytic immersion contained in \(E\). Set \(a=p\circ\zeta\) and \(u=e^a\). We can shrink around a generic point of the chart, and regard its coordinates as analytic germs, with complexification and field of fractions over \(\mathbb C\).

Apply cylindrical semialgebraic cell decomposition to \(R\), putting the \(u\) coordinates first. A cell of \(R\), after fixing a point of its \(u\)-projection, has at most \(h\) sector coordinates among the subsequent \(z\) coordinates. Its other \(z\) coordinates are sections: each is a semialgebraic function of the preceding coordinates. For example, after fixing the preceding coordinates, a section is described by a quantifier-free polynomial sign formula with exactly one solution in the final coordinate. There must be at least one polynomial in that formula which specializes to a nonzero polynomial in the final coordinate and vanishes at the solution. Otherwise all the nonzero specialized polynomials would maintain their signs on an interval through that point, contradicting uniqueness.

On a small open part of the chart, \((\zeta(s),u(s))\) lies in a single cell. To see this without assuming that \(\zeta\) is semialgebraic, compose its analytic coordinates with the finite polynomial sign formulas for the cells and all their section graphs. A nonzero analytic expression has zero set with empty interior; choose the chart point off every such zero set unless the expression vanishes identically. All signs are then stable on a neighborhood. The polynomial relation for any section at that point continues to hold as a germ, since its evaluation has the stable zero sign, and some coefficient is nonzero at the point. Adjoin the \(h\) or fewer sector coordinates to \(\mathbb C(u)\) and process the remaining coordinates in cylindrical order. Every section coordinate of \(\zeta\) is algebraic over the resulting field. The same singleton-graph argument for the semialgebraic map \(p\) shows that each \(a_i\) is algebraic over \(\mathbb C(\zeta)\). Include its graph sign formulas when shrinking the chart. We have proved
\[
              \operatorname{trdeg}_{\mathbb C(u)}
                            \mathbb C(u,\zeta,a)\le h .          \tag{2}
\]
No complex-fibre dimension statement was used. Cylindrical decomposition and the polynomial sign descriptions used here are over real coefficients.

**Proof of (1): the lower bound and cancellation of phase rank.** Let \(\ell\) be the dimension of the \(\mathbb Q\)-span of the germs \(a_i\) modulo constant germs, and choose a basis from among them. All the exponentials of the other \(a_i\) are algebraic over the exponentials of the basis: clear denominators in the corresponding rational linear relations and exponentiate. Thus \(\operatorname{trdeg}_{\mathbb C}\mathbb C(u)\le\ell\). Let \(r\) denote the maximal differential rank of the phase map \(a\) on the chosen chart. The \(\ell\) basis germs have the same differential rank \(r\). Ax's power-series theorem [Ax] after subtracting the constant terms gives
\[
            \operatorname{trdeg}_{\mathbb C}\mathbb C(a,u)
                                  \ge\ell+r .                 \tag{3}
\]
If \(r=\ell=0\), this is interpreted as the trivial bound zero.

Shrink further to a full-rank patch for the analytic constant rank theorem. In analytic coordinates \((v,w)\), of dimensions \(r,D-r\), all the \(a_i,u_i\) depend only on \(v\). Since \(\zeta\) is an immersion, there are \(D-r\) coordinate functions of \(\zeta\) whose Jacobian with respect to \(w\) is invertible at the chart point. They are algebraically independent over \(\mathbb C(a,u)\): in any putative polynomial relation clear denominators and fix \(v\) in an open set where the coefficients can be evaluated. The selected coordinates range over an open set as \(w\) varies, forcing every coefficient to vanish. This conclusion for all such \(v\) gives the zero coefficient germs. Real open ranges suffice for polynomials with complex coefficients.

Combining this with (3) gives \(\operatorname{trdeg}_{\mathbb C}\mathbb C(\zeta,a,u)\ge\ell+D\), whereas (2) gives at most \(\ell+h\). Hence \(D\le h\). This step pays for the directions on which the phase is locally constant, rather than bounding only the rank of the exponential map.

The incidence \(E\) is locally semianalytic (substitute the analytic phase into a finite real polynomial sign formula), and its local dimension is detected by its analytic strata [BM]. It is also definable in \(\mathbb R_{\exp}\), because the graphs of the phase coordinates are semialgebraic. Wilkie's o-minimality theorem [Wi] and cell decomposition then give the global dimension assertion and finiteness in dimension zero. The same reasoning with the coefficients of a fixed semialgebraic format treated as parameters gives uniform finiteness for a fixed semialgebraic format in any case where all its resulting incidences have dimension zero; this is the qualitative uniform-fibre conclusion from cell decomposition, not an algorithmic bound.

## 2. Gaussian families with affine covariance

Fix component means \(\mu_j\in\mathbb R^d\) and strictly positive weights \(\pi_j\), \(1\le j\le m\). Let \(s=(s_1,\ldots,s_k)\in (0,\infty)^k\). For each \(j\) choose symmetric matrices \(C_j,B_{j1},\ldots,B_{jk}\) that are positive semidefinite, with \(\sum_{\ell=1}^k B_{j\ell}\) positive definite. Define
\[
    \Sigma_j(s)=C_j+\sum_{\ell=1}^k s_\ell B_{j\ell},\qquad
    f_s(x)=\sum_{j=1}^m \frac{\pi_j}{\sqrt{\det\Sigma_j(s)}}
       \exp\!\left(-\tfrac12(x-\mu_j)^{\mathsf T}
                                 \Sigma_j(s)^{-1}(x-\mu_j)\right).
                                                               \tag{4}
\]
The omitted Gaussian factor \((2\pi)^{-d/2}\) does not change critical points. All covariances in the open parameter domain are positive definite. Common heat diffusion of a finite Gaussian mixture (or of a finite point measure) belongs to (4): use the same \(B_{j1}\) across \(j\), and take \(C_j=0\) for point components. Allowing unequal positive \(B_{j1}\) includes common multiplicative scale \(s_1\) with differing fixed kernel shapes. We do not assume distinct means or weights.

Let
\[
 {\cal D}=\{(x,s)\in\mathbb R^d\times(0,\infty)^k:
        \nabla_x f_s(x)=0,\quad \det\nabla_x^2 f_s(x)=0\}.
\]
Then \(\dim{\cal D}\le k-1\), and the same bound holds for the closure of its scale projection relative to \((0,\infty)^k\). In fact that projection is already closed in the parameter domain. For \(k=1\), the entire set of critical pairs in \({\cal D}\) is finite over all scales, including arbitrarily small positive scales. For each fixed scale, there are finitely many spatial critical points; this last assertion alone is known for arbitrary finite Gaussian mixtures [AR]. The dimension bound is sharp for every \(k\).

Write \(Q_j(s)=\Sigma_j(s)^{-1}\), \(v_j=Q_j(s)(x-\mu_j)\), and \(\phi_j=-(x-\mu_j)^{\mathsf T}Q_j(s)(x-\mu_j)/2\). The \(\phi_j\) are real analytic semialgebraic phases. Freeze the pure exponentials \(u_j>0\), and put \(\omega_j(s,u)=\pi_j u_j/\sqrt{\det\Sigma_j(s)}\). These are positive analytic semialgebraic functions of \(s,u\) in the domain. Differentiating (4) only in \(x\) shows that the equations with weights frozen are
\[
          \sum_j\omega_j v_j=0,\qquad
          \det\!\left(\sum_j\omega_j(v_jv_j^{\mathsf T}-Q_j)\right)=0 .
                                                               \tag{5}
\]
The pointwise equations in (5) are obtained by actual differentiation before freezing; no frozen weight is differentiated. The first equation at fixed \(s,u\) gives precisely the real point
\[
          x(s;u)=\left(\sum_j\omega_j Q_j(s)\right)^{-1}
                              \left(\sum_j\omega_j Q_j(s)\mu_j\right).
                                                               \tag{6}
\]
Invertibility follows from positivity of all weights and matrices. This point depends analytically and semialgebraically on \(s,u\).

For each fixed \(u>0\), the determinant along the graph (6) is an analytic semialgebraic function of \(s\) which is not identically zero on the connected parameter domain. To prove this uniformly without any genericity, use the ray \(s_1=\cdots=s_k=t\to\infty\), and normalize the \(\omega_j\) by their sum; their normalization changes neither equation. Put \(B_j=\sum_\ell B_{j\ell}>0\). The eigenvalues of \(Q_j\) are bounded above and below by positive constants times \(1/t\). Hence the inverse of the normalized average matrix in (6) is \(O(t)\) and the right-hand vector to which it is applied is \(O(1/t)\), so \(x(s;u)\) is bounded. Thus \(v_j=O(1/t)\) while the normalized average \(Q_j\) has a positive lower eigenvalue of order \(1/t\). The Hessian matrix in (5), divided by the sum of the weights, is negative definite for all sufficiently large \(t\), uniformly in positive \(u\). Its determinant cannot vanish identically.

A nonzero real analytic function on a connected open set does not vanish on an open subset. Its semialgebraic zero set therefore has dimension at most \(k-1\). Since the first equation forced the graph (6), the frozen incidence fibre has dimension at most \(k-1\), even if some of its analytic components are singular. Theorem (1) now applies to \(p=(\phi_j)\) and the semialgebraic relation (5). This proves the bound on \({\cal D}\) and its scale projection. For fixed \(s\), omit the determinant condition and apply (1) to the unique solution of the frozen gradient equation to obtain finiteness of critical points.

On any compact subregion of scale space, all \(Q_j\) have uniformly bounded norms and positive lower eigenvalues. Formula (6) bounds every critical \(x\) there, even as the actual exponential weights vary (normalize them to sum one). The critical equations are continuous, so critical pairs over compact parameter sets form a compact set. This proves that the scale projection of \({\cal D}\) is relatively closed. Its definable complement is open, dense, full measure, and has finitely many connected components. The critical set over each component is a proper local analytic diffeomorphism onto parameter space wherever it is nonempty: this is the implicit function theorem for the invertible spatial Hessian. Thus it is a finite-sheeted covering, and the number of critical points and their Morse-index multiset are constant on each component. This asserts local analytic branches, not global labelling in a parameter chamber with nontrivial loops.

For a single scale parameter the regular components are intervals and each covering splits into analytic branches. They can be chosen definable, as the connected components of the definable critical manifold over each interval. Any two such analytic critical values are either tied on the whole interval or tie only at finitely many isolated scales: their tie set is definable in one real variable and real analyticity excludes an interval unless the equality is identical. Consequently the order, with persistent ties allowed, of all critical values is also constant on a finite refinement of the regular intervals. No monotonicity of the count under smoothing is asserted.

As a sharpness example use \(d=1\), two equal weights with means \(\pm a\), \(a>0\), and common variance \(v(s)=c+\sum_\ell b_\ell s_\ell\) with \(b_\ell>0\) and \(0\le c<a^2\). The origin is critical at every scale, and its second log-density derivative is \(a^2/v(s)^2-1/v(s)\). The entire codimension-one plate \(v(s)=a^2\) is therefore singular. In fact it is exactly the singular locus here: a nonzero critical point gives \(y=x/a\in(-1,1)\) with \(\operatorname{artanh}y=a^2 y/v(s)\); degeneracy there would give \(v(s)=a^2(1-y^2)\), which contradicts \(\operatorname{artanh}y<y/(1-y^2)\) for \(0<y<1\) by the integral of \(1/(1-y^2)\), and similarly for \(y<0\). The fixed-mean assumption prevents trivial persistent degeneracies of moving-mean families: for mean pair \(\pm s\) with common variance \(s^2\), the origin is degenerate for every \(s>0\).

## 3. A finite discriminant for the log-Laplace penalty

A different application keeps the atoms and their Laplace weights fixed rather than changing the covariances in a density mixture. Let
\[
       K(t)=\log\sum_j p_j e^{a_j^{\mathsf T}t},
       \qquad A_\beta(t)=\tfrac{\beta}{2}t^{\mathsf T}Ct-K(t),
                     \quad \beta>0 ,
\]
with \(p_j>0\), arbitrary real atoms \(a_j\), and a fixed positive definite matrix \(C\). The degenerate stationary pairs \((t,\beta)\) of \(A_\beta\) form a finite set on the entire axis \(\beta>0\), even for nonlattice atoms. Freeze \(u_j=e^{a_j^{\mathsf T}t}\), and let \(m(u),V(u)\) be the mean and covariance using the normalized weights \(p_j u_j/\sum_i p_i u_i\). The real algebraic incidence conditions are
\[
                  \beta Ct=m(u),\qquad
                           \det(\beta C-V(u))=0 .
\]
For fixed \(u\), the second condition is a degree-\(d\) polynomial in \(\beta\) with nonzero leading coefficient \(\det C\); each positive root leaves exactly one \(t\). Thus the real fibres are finite and (1) applies. This result concerns **all** singular stationary points, not just global maximizers or projections of a compact scale interval.

For the finite-support lattice problem with \(C=\operatorname{Cov}(X)>0\) and \(\beta=\alpha/(\alpha-1)\), only finitely many finite Rényi orders \(\alpha>1\) can have singular saddles. This supplies a statement uniform through the order axis. It is distinct from the local-order asymptotics and construction of particular saddle germs in [R], which do not bound the number of singular orders of one fixed law. Neither of the present dimension arguments assumes decidability of the real exponential field or gives an efficient method to compute exact scale values.
