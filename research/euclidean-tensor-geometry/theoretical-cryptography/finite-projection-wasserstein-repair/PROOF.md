# Finite projections of atomic measures: uniform inverse and exact-fibre repair

## 1. Statements

Fix a positive integer \(k\), a dimension \(d\), and a nonempty finite
list of fixed linear maps \(P_j:\mathbb R^d\to\mathbb R^{d_j}\),
\(1\le j\le m\). Let \(\mathcal A_k\) be the probability measures
on \(\mathbb R^d\) with at most \(k\) atoms. The sites and all
weights may vary independently; zero padding and coincident sites
are permitted. Put
\[
 \delta_p(\mu,\nu)=
   \left(\sum_{j=1}^m W_p((P_j)_\#\mu,(P_j)_\#\nu)^p\right)^{1/p}
   \quad(1\le p<\infty),
 \qquad
 \delta_\infty=\max_j W_\infty((P_j)_\#\mu,(P_j)_\#\nu).
\]
The ground norms may be Euclidean or any fixed norms. In
\(W_\infty\) the cost of a coupling is its largest ground
distance on an edge of positive mass.

**Uniform inverse.** Suppose the joint map of projected probability
measures is injective on \(\mathcal A_k\). Then for every
\(\mu,\nu\in\mathcal A_k\) and \(1\le p\le\infty\),
\[
                         W_p(\mu,\nu)\le C\,\delta_p(\mu,\nu).        \tag{1}
\]
One constant works for all \(p\) and all locations and weights.
The reverse inequality with another uniform constant follows directly
by projecting a full coupling. Thus qualitative injectivity of
this fixed finite menu suffices for a global bi-Lipschitz bound.
There is no claim of a constant independent of the maps or \(k\).

**Exact-fibre repair.** Without an injectivity assumption, if
\(\mu,\nu\in\mathcal A_k\) are supported in the closed Euclidean unit
ball, then there are \(\mu',\nu'\in\mathcal A_k\) supported in that
ball such that \((P_j)_\#\mu'=(P_j)_\#\nu'\) for every \(j\) and
\[
  W_p(\mu,\mu')+W_p(\nu,\nu')\le C\,\delta_p(\mu,\nu)^{1/2}
                  \quad(1\le p<\infty).                              \tag{2}
\]
Again one constant works for all finite \(p\). The exponent \(1/2\)
is optimal in general for each finite \(p\), even in the plane
with two atoms and one one-dimensional projection. In contrast,
at \(p=\infty\) repair is linear and can preserve all weights. The
same linear repair is possible for every \(p\) if the two atomic
weight rosters are fixed in advance (even if different), using
a constant allowed to depend on those rosters.

Here repair changes both laws. It means distance to the
relation of equal projection lists, not distance to the fibre of
one unchanged, arbitrary target. In particular, if the list is
not injective, (1) itself is false, and the square-root example
below does not assert failure of linear repair for every such list.

## 2. A finite product of transport charts

By equivalence of finite-dimensional norms it is enough to prove
the estimates in \(\ell^1\) in the source and every target space.
The norm-equivalence constants in those Wasserstein metrics do
not depend on \(p\). We keep the Euclidean unit-ball support
restriction for repair. For the inverse, simultaneous
scaling of all sites gives it everywhere once proved in the cube
\([-1,1]^d\).

Write the two padded, labelled site lists as \(X=(x_a,y_b)_{a,b=1}^k\)
and their respective weights as \(w=(w^+_a,w^-_b)\), with both totals 1.
A plan is a \(k\times k\) nonnegative matrix with marginals \(w^+,w^-\).
The same description applies after every projection: when several
labels project to the same site, plans pushed forward from labelled
ones cover all plans between the aggregate measures. For instance
split the mass of every projected edge among labels in its source
and target fibres in proportion to their weights, omitting zero
marginals. This preserves cost.

For each projected transport problem, pick one basic optimum of
its finite linear program in the plan variables. This is possible
for every finite \(p\), including under degeneracies; for now
discuss only \(p<\infty\). The equality-constraint matrix is fixed
and has rank \(2k-1\) after deleting one redundant row. Extend a
vertex's independent nonzero columns to a basis if necessary.
For a fixed basis \(\mathcal B_j\), the corresponding plan
\(\Pi_j(w)\) is linear in \(w\), and its set of feasible probability
weights is a closed polytope defined by nonnegativity.
Thus the collection of tuples of bases \(\mathcal B\) is finite,
depending only on \(k,m\). Fix one for the input and use the
intersection of its feasibility polytopes. On this polytope
the plans \(\Pi_j\) are feasible, but need not be optimal at
other inputs. Let the vertices of the weight polytope be \(w_l\).

Independently, fix the weak signs of every coordinate of every
original difference \(x_a-y_b\) and every projected difference
\(P_j(x_a-y_b)\), consistently with the input. Intersect the
resulting closed polyhedral cone with the product site cube.
Call the vertices of this bounded geometry polytope \(X_i\).
Inside it every \(\ell^1\) edge length, in the source or a
target space, is a nonnegative linear functional of \(X\).
There are finitely many such polytopes. This partition requires
no nondegeneracy; choose either sign at zero.

Write \(w=\sum_l\lambda_l w_l\), \(X=\sum_i\kappa_i X_i\) as convex
combinations, with nonnegative coefficients summing to 1 in each.
For each weight/geometry vertex pair define the projected plan
certificate
\[
   f_{li,p}=\sum_{j,a,b}(\Pi_j(w_l))_{ab}\,
                 \|P_j(x_{i,a}-y_{i,b})\|_1^p .
\]
These finitely many numbers are nonnegative. At the input the
same expression using \(X,w\) is exactly \(\delta_p^p\) because
the bases were chosen optimal there. Vertex expressions need
only give upper bounds on the true vertex projection costs.
Superadditivity of \(t^p\) on nonnegative numbers and the linear
edge lengths give the crucial **lower** estimate
\[
               \delta_p^p\ \ge\ \sum_{l,i}\lambda_l\kappa_i^p f_{li,p}.
                                                                         \tag{3}
\]
The zero pattern of \(f_{li,p}\) is independent of finite \(p\).
There is a fixed \(a>0\) such that for every positive entry,
\(f_{li,p}^{1/p}\ge a\) for all \(p\ge1\): some term has a
positive weight \(\omega\) and a positive edge length \(b\),
and \((\omega b^p)^{1/p}\ge\min(1,\omega)b\).
Take the minimum over the finite set of such terms and charts.
If there are no positive entries, the certificates vanish
everywhere and repair is immediate. These estimates use
nonnegative plans throughout; no cancellation of edges can
manufacture a zero.

## 3. One full coupling for all zero geometry vertices

Assume injectivity. Fix a weight vertex \(w_l\). For the vertices
\(X_i\) with \(f_{li,p}=0\), the prescribed projected plans have
zero cost: every one of their edges of positive mass has
projected endpoints equal. At the average \(X_0\) of all these
zero geometry vertices the same plans still have cost zero,
by linearity of those endpoint constraints. Hence at
\((X_0,w_l)\) the two full measures are identical by injectivity.
Choose any labelled full plan \(G_l\) that realizes this identity
with zero cost. It is one feasible plan for the marginals \(w_l\).
On each edge of \(G_l\) of positive mass the original coordinate
differences at \(X_0\) vanish. Every coordinate difference has
the same weak sign throughout the chosen geometry cell, so they
vanish at **each** of the zero vertices separately. Therefore the
one plan \(G_l\) has zero source cost at all zero vertices.
If there are no such vertices, choose any feasible \(G_l\).
This step cannot be replaced by choosing unrelated optimal full
plans at the separate geometry vertices.

At the remaining vertices, the \(p\)-cost of \(G_l\) is at most
\(B^p\) for the fixed cube diameter \(B\), hence is at most
\((B/a)^p f_{li,p}\). Use the feasible full plan
\(\sum_l\lambda_l G_l\) for the original marginals. If there
are \(I\) geometry vertices, then
\((\sum_i\kappa_i z_i)^p\le I^{p-1}\sum_i\kappa_i^p z_i^p\)
for \(z_i\ge0\). Consequently its source cost is bounded by
\[
 I^{p-1}(B/a)^p\sum_{l,i}\lambda_l\kappa_i^p f_{li,p}
      \ \le\ I^{p-1}(B/a)^p\delta_p^p .
\]
Taking \(p\)-th roots and using the maximum chart size gives
(1) with a single constant for all finite \(p\).
For a finite pair of atomic measures, \(W_p\uparrow W_\infty\):
the upper bound is immediate, and any sequence of optimal
couplings has a convergent subsequence, whose positive entries
would force at least their edge lengths as limiting lower
bounds on the \(p\)-cost roots. Apply this also to each projected
pair and pass to the limit, since there are finitely many maps.
This proves (1) at \(p=\infty\) without any lower bound on atom
masses.

A basic existence example is a menu of \((d-1)k+1\) scalar
directions in which no hyperplane through the origin contains
more than \(d-1\) of them (Vandermonde directions give one).
For a nonzero difference \(\mu-\nu\) pick a positive signed site
\(x\) after cancellation. If every projected difference is zero,
then along each direction at least one negative signed site
projects to \(x\). Each of at most \(k\) negative sites accounts
for at most \(d-1\) directions, a contradiction. The qualitative
separation is the standard finite-support projection mechanism;
the uniform estimate (1) applies to any injective menu, not just
this sufficient construction.

## 4. Repair by removing small mass/geometry terms

For \(p<\infty\) work in the same two polytopes without assuming
injectivity. The case \(\delta_p=0\) needs no change. For
\(\delta_p\) sufficiently small and positive set
\(\epsilon=C_0\sqrt{\delta_p}\) with fixed \(C_0>1/\sqrt a\).
Keep only weight coefficients \(\lambda_l>\epsilon^p\) and
geometry coefficients \(\kappa_i>\epsilon\). By (3) and the
positive-entry lower bound, no retained pair can have
\(f_{li,p}>0\): taking the \(p\)-th root of its single term
would give a bound greater than \(a\epsilon^2>\delta_p\).
The total discarded weight coefficients are \(O(\epsilon^p)\)
and the total discarded geometry coefficients \(O(\epsilon)\),
uniformly in \(p\), since each chart has bounded size. For small
enough \(\delta_p\), each retained set is nonempty and its total
coefficient is at least \(1/2\).

Renormalize each retained convex combination separately to
obtain \(w',X'\). The prescribed projected plans
\(\Pi_j(w')\) are still feasible by linearity and convexity.
If an edge in one of them is positive, it is positive at some
retained \(w_l\). It then has zero projected length at every
retained \(X_i\), by the zero certificates. The same holds
at \(X'\), so the two repaired laws have identical projections.
We have \(\|w-w'\|_1=O(\epsilon^p)\) and
\(\max_{a,b}\{\|x_a-x'_a\|,\|y_b-y'_b\|\}=O(\epsilon)\).
Changing the weights at fixed sites costs at most a bounded
diameter times the \(p\)-th root of the transferred mass, hence
\(O(\epsilon)\) with a constant uniform in \(p\); moving the
sites at fixed weights is also \(O(\epsilon)\).
If required, rescale *all* repaired sites by one common factor
\(1/(1+C_1\epsilon)\) so that they lie in the Euclidean unit
ball. Their original unit-ball sites and the uniform displacement
bound guarantee this fits with a fixed \(C_1\), the extra
movement is \(O(\epsilon)\), and equality of the projected laws
is preserved. For larger \(\delta_p\), replacing both measures
by the atom at the origin gives (2) with an enlarged constant.
This proves the stated uniform square-root repair.

## 5. When linear repair is possible, and when it is not

For \(p=\infty\), choose one \(W_\infty\)-optimal labelled
coupling for each projection. Every edge of positive mass in
it has projected length at most \(\delta_\infty\).
Retain the weights exactly and impose on the site vector \(X\)
all equations \(P_j(x_a-y_b)=0\) for positive edges of these
couplings. These are homogeneous linear constraints, and there
are only finitely many possible matrices of such constraints,
depending only on the maps and \(k\). For any one matrix \(L\),
distance to \(\ker L\) is at most \(C_L\|LX\|\), by restricting
\(L\) to the orthogonal complement of its kernel (the zero
matrix needs no restriction). Hence all the site coordinates
can be changed by \(O(\delta_\infty)\) to satisfy every equation.
The selected plans then prove exact equality of the projected
laws. Common rescaling as above preserves equality and the
linear bound; the large-error case can move every label to 0
without changing its weight. Positional changes at fixed
weights directly bound the repaired \(W_\infty\).

For finite \(p\) and two prescribed weight rosters,
the basic feasible couplings form a fixed finite list.
Every positive edge in any chosen projected basic optimum then
has weight at least a fixed \(\alpha>0\). Its length is at most
\(\alpha^{-1/p}\delta_p\), so exactly the same linear-constraint
argument gives linear repair, with constant uniform in \(p\).

For sharpness with variable weights fix finite \(p\ge1\), use
\(k=d=2\) and projection onto the first coordinate. Let
\(A=(0,-1/2)\), \(B=(t,1/2)\), and for small \(t>0\) set
\[
 \mu_t=(1/2+t^p)\delta_A+(1/2-t^p)\delta_B,\qquad
 \nu_t=(1/2)\delta_A+(1/2)\delta_B .
\]
The projected cost is \(\delta_p=t^2\), since a surplus of
\(t^p\) crosses horizontal distance \(t\). Suppose two
candidate repairs of at most two atoms each had total source
\(W_p\) error smaller than \(c t\), for a small constant \(c\)
depending only on \(p\). In each repaired law an atom must be
within distance \(1/4\) of each of \(A,B\): otherwise the
original mass at that point, bounded below by \(1/3\) for small
\(t\), would travel at least \(1/4\). Thus there is exactly one
near each point. Cross transport between these two locations
costs a distance bounded below by a constant, so the repaired
mass near each point differs from its original mass by at most
\(C_p (c t)^p\). At least \(1/4\) of the original mass at
either point then travels to its nearby atom when \(t\) is
small, so that atom has displacement at most \(4^{1/p}ct\).
Choose \(c\) so small that each displacement is less than
\(t/4\), and that twice the mass error bound is less than \(t^p\).
Both repaired projections have one site near 0 and another
near \(t\), with these two neighborhoods disjoint.
Equality of those projections would force their lower-site
masses to agree, impossible since the original lower-site
masses differ by \(t^p\). Therefore every repair has source
error \(\Omega_p(t)\). No exponent higher than \(1/2\) is
valid in general in (2) for finite \(p\).
