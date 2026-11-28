# Exact minimum disclosure under simultaneous quotient-entropy caps

Let \(S\) be a nonempty finite alphabet and \(\mathcal L\) a finite lattice with bottom \(0\). Each \(V\in\mathcal L\) has a specified deterministic label map \(\pi_V\) on \(S\). We need only these structural properties:

* \(\pi_0\) distinguishes all letters.
* If \(V\le W\), then \(\pi_W\) is determined by \(\pi_V\).
* The pair \((\pi_V,\pi_W)\) is equivalent, on \(S\), to the label \(\pi_{V\land W}\). Thus two letters have the same meet label exactly when both labels agree.

The join label is then a common deterministic function of \(\pi_V\) and \(\pi_W\); it need not be their finest common function among all partitions of \(S\). Let \(r:\mathcal L\to[0,\infty)\) be strictly increasing under strict inclusion, satisfy \(r(0)=0\), and be submodular:
\[
              r(V\land W)+r(V\lor W)\le r(V)+r(W).
\]
For \(p\in\Delta(S)\) put \(h_p(V)=H_p(X\mid\pi_VX)=H(p)-H((\pi_V)_*p)\), and for \(\lambda\ge0\) define
\[
 f_{p,\lambda}(V)=h_p(V)-\lambda r(V),\qquad
 \Phi_\lambda(p)=\max_{V\in\mathcal L}f_{p,\lambda}(V),\qquad
 F_\lambda(p)=H(p)-\Phi_\lambda(p).
\]
All logarithms are natural. This note concerns arbitrary auxiliary random variables with finite alphabet when a finite number of stages is asked for. It is separate from implementations by any specific observation family, and assumes no system or recovery target.

**Theorem 1 (exact pointwise disclosure).** Given \(X\sim p\), minimize \(I(X;B)\) over channels \(B\) such that *each* positive-probability posterior \(q_b=\mathcal L(X\mid B=b)\) satisfies
\[
                        h_{q_b}(V)\le\lambda r(V) \quad(V\in\mathcal L). \tag{1}
\]
The minimum is exactly \(\Phi_\lambda(p)\), and the same minimum holds if (1) is weakened to the averaged inequalities \(H(X\mid B,\pi_VX)\le\lambda r(V)\). Let \(E_\lambda(p)\) denote the least maximizing \(V\) in the definition of \(\Phi_\lambda(p)\). Every optimal channel for the averaged problem is independent of \(\pi_{E_\lambda(p)}X\), and each originally maximizing constraint is tight on average. An optimal pointwise channel exists with at most
\[
                   |\operatorname{supp}p|-|\pi_{E_\lambda(p)}(\operatorname{supp}p)|+1
\]
positive-probability outputs. For that channel each originally maximizing constraint is tight at every posterior.

Equivalently, write \(\mathcal C_\lambda=\{q:h_q(V)\le\lambda r(V)\ \forall V\}\). The concave envelope of \(H\) restricted to \(\mathcal C_\lambda\), in the sense of maximizing averaged \(H(q_b)\) over posterior mixtures with mean \(p\), has the formula
\[
                  F_\lambda(p)=\min_V\{H((\pi_V)_*p)+\lambda r(V)\}.     \tag{2}
\]
In particular \(F_\lambda\) is not just an upper bound on that envelope.

**Theorem 2 (exact successive disclosure).** At any finitely many strictly decreasing levels \(\lambda_1>\cdots>\lambda_m\ge0\), there is one finite disclosure tree. Let \(B_j\) be the transcript through level \(j\). The constraints (1) hold at each posterior after stage \(j\) with \(\lambda_j\), and
\[
                  I(X;B_j)=\Phi_{\lambda_j}(p),\qquad
                  I(X;B_j\mid B_{j-1})
                          =\Phi_{\lambda_j}(p)-\Phi_{\lambda_{j-1}}(p)
                                  \quad (j\ge2).
\]
No extra information is required for requesting the levels in succession rather than requesting the last level directly. There is also one nested family of sigma fields \((\mathscr F_\lambda)_{\lambda\ge0}\), with \(\mathscr F_\mu\subseteq\mathscr F_\lambda\) for \(\mu>\lambda\), whose conditional distribution of \(X\) satisfies (1) almost surely for each prescribed \(\lambda\), and for which
\(H(X)-H(X\mid\mathscr F_\lambda)=\Phi_\lambda(p)\). The last statement allows an infinite disclosure space, not a finite alphabet across all real levels.

## 1. Lower bound and the ordering of active labels

For any channel obeying the averaged conditions, each deterministic label gives
\[
 I(X;B)=I(\pi_VX;B)+I(X;B\mid\pi_VX)
       \ge h_p(V)-H(X\mid B,\pi_VX)
       \ge h_p(V)-\lambda r(V).                                       \tag{3}
\]
Take the maximum to prove the lower bound. If equality holds in that maximum, for any active \(V\) each inequality in (3) is equality: the label \(\pi_VX\) is independent of \(B\), and its residual conditional entropy is exactly \(\lambda r(V)\).

The objective \(f_{p,\lambda}\) is supermodular. Indeed the meet label is the pair of labels, and the join label is a common function, so
\[
 H(\pi_V X)+H(\pi_W X)
     = H(\pi_{V\land W}X)+I(\pi_V X;\pi_W X)
     \ge H(\pi_{V\land W}X)+H(\pi_{V\lor W}X).
\]
Subtract from \(2H(p)\) and use the rank submodularity. Hence the finite set of maximizers is closed under both meet and join: supermodularity forces both terms on its upper side to equal the maximum. This gives a least and greatest maximizer, and the label at the least one is the joint label of **all** maximizers. This explains the stronger independence conclusion at equality in (3); independence of each separate label would not by itself imply independence of their joint label in an arbitrary family.

There is a strict cross-level order, stronger than choosing consistently highest maximizers. Suppose \(a<b\), \(V\) is any maximizer at \(a\), and \(W\) any maximizer at \(b\), for the same \(p\). Then
\[
\begin{aligned}
 f_{p,a}(V)+f_{p,b}(W)
 &\le f_{p,a}(V\lor W)+f_{p,b}(V\land W)\\
 &\qquad -(b-a)\bigl(r(W)-r(V\land W)\bigr).
\end{aligned}                                                          \tag{4}
\]
This follows by applying supermodularity at \(a\) and subtracting the \(b-a\) term from \(W\) and from its meet. The sum on the first line cannot exceed the left side by optimality. Strict rank monotonicity therefore forces \(W=V\land W\), so \(W\le V\). This works also when either optimizer is not unique and when \(a=0\).

## 2. A posterior face with no over-cap extreme point

Work on the simplex supported on \(S_p=\operatorname{supp}p\). Let \(E\) be the least maximizer at \(p,\lambda\), and let \(m_E=(\pi_E)_*p\). Form the compact convex set
\[
 \mathcal K_{\lambda,E}=
 \{q:\ (\pi_E)_*q=m_E,\quad
     H((\pi_V)_*q)+\lambda r(V)\ge H(m_E)+\lambda r(E)\quad\forall V\}.
                                                                         \tag{5}
\]
Its convexity uses concavity of each entropy in \(q\), in the form of superlevel sets. It contains \(p\), and every point of it still has \(E\) as a maximizer. Consequently every point has the same value of \(F_\lambda(q)=H(m_E)+\lambda r(E)\). All labels active at the original \(p\) are coarser than \(E\), so their marginals stay fixed; they remain active everywhere in (5).

The key is that every extreme point of (5) has \(\Phi_\lambda=0\). Suppose \(q\) at such a point had \(\Phi_\lambda(q)>0\), and let \(M\) be the meet of all maximizing indices at \(q,\lambda\). It is again maximizing, and \(h_q(M)>0\) because \(r(M)\ge0\). Thus there are distinct letters \(a,b\) with \(q(a),q(b)>0\) and \(\pi_M(a)=\pi_M(b)\). The two opposite perturbations
\[
                       q\pm t(\delta_a-\delta_b)
\]
for sufficiently small \(t>0\) are supported probabilities, and preserve the marginals of **all** active labels, including \(E\). The finitely many nonactive inequalities of (5) have strict slack, so they survive both perturbations by continuity. This contradicts extremality. No numerical differentiability of entropy at a vanishing probability is used.

Express \(p\) as a convex combination \(p=\sum_b w_bq_b\) of extreme points of (5). Finite-dimensional compact convexity and Carathéodory suffice, and the affine dimension of the fixed-\(\pi_E\) slice is at most \(|S_p|-|\pi_E(S_p)|\). Realize the mixture as a channel by
\(\Pr(B=b\mid X=a)=w_bq_b(a)/p(a)\) on the positive support. Every posterior is in \(\mathcal C_\lambda\), and its entropy equals \(F_\lambda(p)\). Thus \(I(X;B)=H(p)-F_\lambda(p)=\Phi_\lambda(p)\). Every originally active label stays active and its \(f\)-value is zero at those posteriors, giving pointwise tightness. Together with (3), this proves Theorem 1 and (2), including sources supported on one letter or \(\lambda=0\).

There is an explicit alternative to invoking extreme points for constructing a decomposition. At an over-cap point pick the two letters as above and take the maximal closed mass-transfer interval in (5). By convexity it is an interval with strictly negative and positive endpoints, and the point splits as a convex combination of the two endpoints. Every old equality is preserved. At either endpoint either one of the moved atoms becomes zero, or a formerly strict constraint becomes active. In the latter case its label separates the moved pair (otherwise its entropy is unchanged), so the meet of active indices strictly decreases. The sequence of active meets can strictly decrease at most the height of the finite lattice, and an atom that has become zero is never moved again. Thus repeating this rule gives a finite binary tree ending in posterior distributions obeying (1), with at most \(|S_p|+\operatorname{height}(\mathcal L)\) steps along any branch. Endpoints may be found on a one-dimensional convex feasible interval, with entropy-defined values; this is an existence/structure statement, not an exact rational output or a uniform polynomial-time algorithm in a variable number of labels.

## 3. The simultaneous-face argument

For requested levels \(\lambda_1>\dots>\lambda_m\ge0\), let \(E_i=E_{\lambda_i}(p)\). These levels have a fixed order and the \(E_i\) are nested by (4). For each \(i\) use the face conditions (5) with the **original** \(p\), \(\lambda_i\), and \(E_i\); call the resulting set \(\mathcal K_i\). A later refinement depends on the current posterior, but does not change these fixed reference marginals.

For each \(j\), every extreme point \(q\) of the intersection
\[
                           \mathcal K_j\cap\cdots\cap\mathcal K_m        \tag{6}
\]
has \(\Phi_{\lambda_j}(q)=0\). The preceding mass-transfer argument extends exactly as follows. If \(\Phi_{\lambda_j}(q)>0\), let \(M\) be the meet of all maximizers at the **largest remaining parameter** \(\lambda_j\), and pick two positive letters with the same \(M\) label. They have the same label at every active index for this parameter. At each smaller \(\lambda_i\), every active index contains \(M\) by (4), applied to this same \(q\). Thus the pair transfer preserves all active projected marginals across all levels, including each \(E_i\)'s fixed marginal. All remaining finitely many strict inequalities survive sufficiently small opposite moves. This proves the assertion about extreme points of (6).

Starting at \(p\in\bigcap_i\mathcal K_i\), split into extreme points of (6) for \(j=1\). At stage \(j\), split each current posterior into extreme points of the intersection for that \(j\); it belongs there by the previous stage. Each split uses a convex mixture of its input posterior and therefore is realizable as a conditional channel given the current transcript. For instance, given current posterior \(q\), use probabilities \(w_bq_b(a)/q(a)\) on its positive support. The transcript is a refinement of the previous transcript, and all the lower-level conditions in (6) remain available. At stage \(j\), every new posterior has zero \(\Phi_{\lambda_j}\), and
\[
           H(q_b)=F_{\lambda_j}(q_b)
                 =H((\pi_{E_j})_*p)+\lambda_j r(E_j)
                 =F_{\lambda_j}(p).
\]
This proves the claimed total and incremental disclosure formulas. It is a refinement of *charges*, not of literal nested label maps chosen to meet all thresholds by deterministic reporting. For example with a nondegenerate binary source and only the full uncertainty constraint, a deterministic signal can either say nothing or reveal the letter; a nontrivial exact intermediate cost requires randomization.

## 4. One family of posteriors for all numerical levels

The finite theorem can be made simultaneous over all nonnegative real parameters with nested sigma fields. We give details because choosing independent optimal channels for each parameter would not imply this consistency.

First use all nonnegative rational parameters \(t\). Consider probability laws on
\(S\times\prod_{t\in\mathbb Q_{\ge0}}\Delta(S)\), a compact metrizable space. Write \(Q_t\) for each simplex coordinate. Impose the following closed conditions on the law:

1. \(X\) has law \(p\), and \(Q_t\in\mathcal C_t\) almost surely with \(\mathbb E H(Q_t)=F_t(p)\).
2. For every finite decreasing rational chain \(t_1>\cdots>t_j\), every letter \(a\), and every continuous function \(g\) of these \(j\) coordinates,
\[
 \mathbb E[\mathbf1_{\{X=a\}}g(Q_{t_1},\ldots,Q_{t_j})]
          =\mathbb E[Q_{t_j}(a)g(Q_{t_1},\ldots,Q_{t_j})].
\]
Closed support conditions in the first item are valid because entropy is continuous on the finite simplex, including zeros. Expectation tests of continuous functions are weakly closed. For any finite subcollection, the finite successive theorem applied to all levels it mentions supplies such a law on those levels (take their posterior vectors and fill the other coordinates arbitrarily). Consequently weak compactness of laws on a compact metric space and the finite intersection property give one law satisfying them all.

For rational \(t\), put \(\mathscr F_t=\sigma(Q_s:s\in\mathbb Q,\ s\ge t)\). The second item shows \(Q_t\) is the conditional distribution of \(X\) given \(\mathscr F_t\): for finite subcollections include \(Q_t\) and use the expectation identities, extend continuous tests to bounded measurable ones on the finite-dimensional product, and then generate the countable sigma field. Hence the asserted capacities and total cost hold at all rational levels.

For an irrational \(\lambda\ge0\) put \(\mathscr F_\lambda=\sigma(Q_s:s\in\mathbb Q,\ s>\lambda)\). A sequence of rationals \(t_j\downarrow\lambda\) gives increasing fields whose union generates this field. The bounded conditional probabilities \(Q_{t_j}(a)\) converge almost surely to \(\Pr(X=a\mid\mathscr F_\lambda)\) by martingale convergence for increasing sigma fields. The inequalities \(h_{Q_{t_j}}(V)\le t_jr(V)\) pass by continuity, and bounded convergence gives expected entropy \(\lim_j F_{t_j}(p)=F_\lambda(p)\), as the right side of (2) is a finite minimum of continuous functions of the scalar parameter. The sigma fields are nested for all real parameters by construction. There is no claim of a finite output alphabet or efficient access to the entire continuum.

## 5. Applications and range

**Subspace labels.** If \(S\subset\mathbb R^d\) is finite, let \(\mathcal L\) consist of spans of differences of alphabet letters, with \(\pi_V(x)=x+V\). Its join is \(V+W\) and its meet is the span of alphabet differences inside \(V\cap W\). The meet partitions \(S\) exactly as the true intersection does, so the label axiom holds. The dimension function is strictly increasing and submodular because
\(\dim(V+W)+\dim(V\cap W)=\dim V+\dim W\).
The exact profile from integer-sum observations in the associated repository theorem therefore equals the minimum abstract disclosure needed to reduce these posterior conditional entropies, if \(\lambda=c/2\). This does not identify the abstract optimal channel with any Bernoulli measurement design.

**Finite groups.** Take a finite group \(G\), \(S=G\) (or any finite subset), and any sublattice of subgroups closed under intersection and generated join, containing the trivial subgroup. Use right-coset labels with the convention \(\pi_V(x)=Vx\); equalities of two such labels are equivalent to \(xy^{-1}\in V\), so meets give the joint labels. Take \(r(V)=\log |V|\). This is strictly increasing on strict subgroup inclusion. For general nonpermuting subgroups, the containment of \(VW\) in the generated join gives the reverse of the desired submodular inequality for log cardinality. Thus this particular \(r\) applies when all selected subgroup pairs permute, for example in finite abelian groups or for normal subgroups of a finite group, when \(VW=V\lor W\) and \(|VW||V\cap W|=|V||W|\). No assertion is made for arbitrary nonpermuting subgroups with this penalty. In the applicable case the theorem gives a sharp threshold trade-off simultaneously for all quotient labels of the group.

**Partition labels.** Any sublattice of partitions of \(S\) containing the discrete partition, with order from finer to coarser, meets the label axioms. For the full partition lattice the rank \(r(V)=|S|-\#\text{blocks of }V\) is strictly increasing and submodular. One proof makes each partition the set of edges whose endpoints lie in a common block in the complete graph on \(S\); the graphic rank is the number of vertices minus the number of connected components. Intersections of edge sets correspond to meets, and the connected closure of a union to the join, giving the desired inequality from rank submodularity. Restricting to a sublattice preserves it. The joint entropy budget can therefore express constraints with no underlying linear algebra.

Only scalar-parameter costs of the form \(\lambda r(V)\), deterministic labels and Shannon conditional entropy are used. The result does not characterize simultaneous costs of arbitrary incomparable scales, impose a predetermined measurement distribution, require a practical mechanism, or report a complexity or security consequence beyond these stated mathematical constraints.
