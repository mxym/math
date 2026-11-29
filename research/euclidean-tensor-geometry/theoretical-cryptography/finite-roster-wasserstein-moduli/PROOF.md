# Finite weight rosters control Wasserstein inverse moduli

For finite atomic observations, an unrestricted continuum of weights
can be replaced by finitely many rational weight rosters when deciding
injectivity or an inverse modulus. The rosters are chosen without
knowing the observation maps and work for every Wasserstein order.
The argument is an extremal-transport decomposition, not a uniqueness
theorem for Euclidean labeled support parameters.

## 1. Statements

Let \(X\) be a nonempty compact metric space and let
\(P_j:X\to Y_j\), \(1\le j\le m\), be finitely many continuous maps
to metric spaces. We can restrict the targets to their compact
images. Write \(\mathcal A_a(X)\) for probability laws with at most
\(a\ge1\) atoms, with no lower bound on positive weights or on site
separation. For two laws set
\[
 \Delta_p(\mu,\nu)=
 \left(\sum_{j=1}^m W_p((P_j)_\#\mu,(P_j)_\#\nu)^p\right)^{1/p}
\]
for \(1\le p<\infty\), using the maximum for \(p=\infty\).
A concave modulus here is a nonnegative nondecreasing continuous
concave function \(\omega\) on \([0,\infty)\) with \(\omega(0)=0\).
Constants can depend on the fixed spaces, maps and caps and, in
statements about a prescribed modulus, on that modulus.

**Finite roster theorem.** For each \(a,b\) there is an explicit
finite set \(\mathcal R=\mathcal R(a,b)\) of rational pairs of weight
vectors of lengths \(a,b\). It is independent of the metrics, maps,
and even the number of views. Put \(n=a+b-2\); the members may be
taken to have common denominator at most \(\lfloor n^{n/2}\rfloor\)
when \(n\ge1\), and denominator 1 when \(n=0\). Equality of the views
forces equality of the laws across \(\mathcal A_a,\mathcal A_b\)
if and only if it does so for the rosters in \(\mathcal R\), with
arbitrary site tuples and zero-weight padding. In particular,
when \(a=b=2\) it suffices to test Dirac masses and equally weighted
pairs, including repetitions. For each concave modulus \(\omega\), the following are equivalent:

1. \(W_\infty(\mu,\nu)\le C\omega(\Delta_\infty(\mu,\nu))\) on all
   rosters in \(\mathcal R\).
2. \(W_p(\mu,\nu)\le C'\omega(\Delta_p(\mu,\nu))\) on
   \(\mathcal A_a\times\mathcal A_b\) for some one \(p\in[1,\infty]\).
3. This bound holds on those two classes with one constant for
   all \(p\in[1,\infty]\).

Thus if the finite-cap domain is injective, some common concave
inverse modulus always exists. No semialgebraic assumption is
needed for this assertion.

**One unrestricted side.** With \(a=k\), use the finite second
cap \(b=1+m(k-1)\). Both the qualitative injectivity criterion and
the admissible concave inverse moduli are unchanged if the second
law may instead be *any* probability law on \(X\).

**Semialgebraic exponent.** If \(X\subseteq\mathbb R^d\) is compact
semialgebraic and the views are continuous semialgebraic maps into
Euclidean spaces, the optimal exponent \(0<\theta\le1\) of an
injective finite-cap domain is rational, attained, and the same for
every \(p\in[1,\infty]\). The norm may be any fixed norm in each
ambient space. The statement also holds for the one-unrestricted-side
case. With effectively specified algebraic coefficients one can
decide injectivity and compute this exponent by finite real
algebraic elimination; no polynomial time bound is claimed for the
roster or elimination procedures. For polynomial \(P_j\), if the
quantifier-free description of \(X\) and the \(P_j\) have degree at
most \(D\ge1\), the finite-cap exponent satisfies
\[
                    \theta\ge (8D)^{-2(d(a+b)+7)}.             \tag{1}
\]
The bound on the exponent, not the comparison constant, ignores
the number and output dimensions of the views.

**Noninjective repair.** Even without injectivity on the finite-cap
domain, there is a common coordinate correction modulus
\(\omega_{\mathrm{site}}\), defined in §5 by jointly zeroing selected
view-edge equalities. If \(p<\infty\), the pair can be repaired to
equal views, still with the same upper atom caps and sites in \(X\),
with sum of its two \(W_p\) errors at most a constant times
\[
        \epsilon+\omega_{\mathrm{site}}(C\Delta_p/\epsilon)
        \qquad (0<\epsilon\le\epsilon_0).                    \tag{2}
\]
At \(p=\infty\) or on any fixed weight roster at finite \(p\), both
weight rosters can be kept, and the error is at most a constant
times \(\omega_{\mathrm{site}}(C\Delta_p)\). For semialgebraic data
there is a largest common site power \(\sigma\in(0,1]\) (rational
and attained). Equation (2) gives \(\Delta_p^{\sigma/(1+\sigma)}\),
uniformly for finite \(p\); this general exponent is sharp across
examples, not claimed optimal for each menu. The repair moves both
laws and is not approximation to a prescribed unchanged target.

## 2. Weight polyhedra and the common modulus inequality

Write a pair of atom laws using \(a,b\) labeled sites, allowing
zero weights and repetitions. A coupling between projected laws
can be optimized on these same labels: any mass at coincident
projected sites can be split across their original labels in
the ratios of their weights (separately in each merged row or
column). This also holds for the original source metric. The
cost matrix is a matrix of distances, raised to the \(p\)-th
power for finite \(p\).

Every vertex of a transportation polytope has forest support in
the bipartite row/column graph: a supported cycle permits a
two-sided alternating perturbation. Add zero edges to extend its
support to a spanning tree. The unique flow on a fixed tree is
a homogeneous linear function of the row and column weights;
an edge flow is the signed net margin on one side of the cut
created by removing that edge. A tree is feasible exactly when
all these linear functions are nonnegative. A finite-\(p\)
optimum can be taken at such a vertex. A bottleneck optimum at
\(p=\infty\) can also be so taken, by deleting edges exceeding
the optimal distance. The resulting nonempty face has its
vertices among the original vertices.

Cut the product of the probability simplices by all hyperplanes
\[
              \sum_{i\in I}w_i=\sum_{j\in J}z_j
\]
for vertex subsets on the two sides. A tree edge flow is one
of the signed differences in this list. Consequently at the
closure of any sign cell, all trees feasible in that cell
remain feasible. Take the vertices of the closures of all
nonempty sign cells, including lower-dimensional faces.
Alternatively use the full rational grid of weight pairs
with the common denominators specified in §1.

To prove the bound, eliminate the last marginal coordinate
on each side using its simplex sum. The remaining \(n=a+b-2\)
variables have simplex and subset equations with coefficients
in \(\{-1,0,1\}\) and integer right sides. At a vertex there
are \(n\) independent tight equations in these variables:
otherwise a small two-sided movement preserving them would
stay in the face. By Cramer's rule and Hadamard's bound
the common denominator is at most \(\lfloor n^{n/2}\rfloor\).
For \(n=0\) both sides are Dirac. All tree flows at such
weights have the same denominator, including source trees.
Thus there is a common positive lower edge bound \(c_0\),
the reciprocal of that denominator bound, independent of \(m\).
For \(a=b=2\) the bound is 2 and every roster is Dirac or
an equal pair on each side. Repeated sites encode a Dirac
in the same two-label description if desired.

Given a pair of laws choose projected optimal trees \(B_j\).
In the closure of the margin sign cell of its weight pair
\(w\), write \(w=\sum_\ell t_\ell v_\ell\) with its cell vertices
\(v_\ell\in\mathcal R,\ t_\ell>0,\sum t_\ell=1\).
All chosen trees are feasible there; write \(\pi_j(v_\ell)\)
for their flows.
Keep the sites while changing the weights to \(v_\ell\), giving
laws \(\mu_\ell,\nu_\ell\). Let \(r_\ell\) be the greatest projected
edge distance of any positive tree edge at \(v_\ell\), over all
views. Projected plans remain feasible, so
\(\Delta_\infty(\mu_\ell,\nu_\ell)\le r_\ell\).
For finite \(p\), by flow linearity,
\[
 \Delta_p(\mu,\nu)^p
     =\sum_{\ell,j,e}t_\ell\,\pi_j(v_\ell)_e\,d_{j,e}^p
     \ \ge\ c_0\sum_\ell t_\ell r_\ell^p.                    \tag{3}
\]
For \(p=\infty\), each positive edge of \(\pi_j(v_\ell)\)
also has positive mass in \(\pi_j(w)\); hence
\(\max_\ell r_\ell\le\Delta_\infty(\mu,\nu)\).
In particular a collision at arbitrary weights decomposes into
collisions at every participating vertex. If roster collisions
imply equal source laws, averaging gives the same property at
the original weights, proving the qualitative criterion.

For \(p\ge1\) and a concave modulus \(\omega\),
\(u\mapsto\omega(u^{1/p})^p\) is concave. For \(u>0\)
its almost-everywhere derivative, with \(t=u^{1/p}\), is
\(\omega'(t)(\omega(t)/t)^{p-1}\).
Both nonnegative factors are nonincreasing in \(t\):
concavity gives this for the first factor, and
\(\omega(0)=0\) for the second. On intervals bounded away
from zero the functions are locally absolutely continuous,
so the decreasing derivative proves concavity there.
Continuity extends it to zero. In particular
\[
 \left(\sum_\ell t_\ell\omega(r_\ell)^p\right)^{1/p}
 \le \omega\!\left(\left(\sum_\ell t_\ell r_\ell^p\right)^{1/p}\right).
                                                               \tag{4}
\]
This also holds for integrals of bounded functions. We will use
\(\omega(Cu)\le\max(1,C)\omega(u)\), another consequence
of concavity.

If roster condition 1 holds, each \(W_\infty\) source coupling
at \(v_\ell\) can use only edges of length \(C\omega(r_\ell)\)
or less. Average these source plans: the left and right marginals
are the original laws. By (3)--(4) its finite-\(p\) cost is at most
\(C\omega(c_0^{-1/p}\Delta_p)\le Cc_0^{-1}\omega(\Delta_p)\).
The argument at \(p=\infty\) is immediate by the common support
bound on all participating couplings. This proves condition 3.

Conversely at a *fixed roster*, a source optimal finite-\(p\)
vertex coupling has every positive mass at least \(c_0\). Its
bottleneck distance is at most \(c_0^{-1/p}W_p(\mu,\nu)\).
Also \(\Delta_p\le m^{1/p}\Delta_\infty\).
These inequalities and the dilation property of \(\omega\) show
that condition 2 implies condition 1, including if \(p=\infty\).
The implication 3 to 2 needs no estimates. Finally under exact
injectivity the maximum roster modulus
\[
 R(u)=\max_{\ell,\ \mathrm{sites}:\ \Delta_\infty\le u}
                           W_\infty
\]
tends to zero at zero by compactness: for a fixed roster its
Wasserstein bottleneck distances are finite minima of continuous
maxima. A concave majorant with limit zero is
\(\inf_{\delta>0}\{R(\delta)+B u/\delta\}\) with \(B\) a bound
on \(R\): each line dominates \(R(u)\), and the infimum is
nonnegative, concave and tends to zero. If \(R\equiv0\) use any
modulus. This proves existence even without power growth.

## 3. Removing a cap by best fitting the decorated tuples

Let \(\mu\in\mathcal A_k\) and \(\nu\) be arbitrary. For each view,
take an optimal coupling of its two image measures. Given
\(y\sim\nu\), sample a tuple \(u=(u_1,\ldots,u_m)\) of atoms from
the corresponding views of \(\mu\), using the conditional
probabilities over \(P_jy\) from those chosen plans, independently
across views conditional on \(y\). This construction uses only
Radon--Nikodym derivatives for the finite labels. The marginal
law for \((P_jy,u_j)\) is the original plan. Let \(E_p(y,u)\)
be the \(\ell^p\)-norm of the individual edge distances
\(d_{Y_j}(P_jy,u_j)\) (or their maximum at infinity). Its
\(L^p\) norm is \(\Delta_p(\mu,\nu)\).

For each tuple \(u\) choose \(x(u)\in X\) minimizing
\(\max_j d_{Y_j}(P_jx,u_j)\). There are only finitely many
tuples and the minimum exists by compactness and continuity.
For every \(y\), this minimum is no larger than
\(\max_j d_{Y_j}(P_jy,u_j)\). In particular
\[
 \max_j d_{Y_j}(P_jy,P_jx(u))\le 2E_p(y,u).
\]
Suppose a concave modulus holds for the finite-cap test pair
\(k,b\) where \(b=1+m(k-1)\).
Applying it to the two Dirac laws, at order infinity, gives
\(d_X(y,x(u))\le C\omega(2E_p(y,u))\).
The snap from \(\nu\) to the law \(\widehat\nu\) of \(x(u)\)
therefore has \(W_p\) cost at most
\(C\omega(2\Delta_p(\mu,\nu))\) by (4), with the same
pointwise argument at infinity.

The tuple distribution \(w\) is a finite probability array
with prescribed one-coordinate marginals, the actual views
of \(\mu\). If these supports have sizes \(n_j\), the rank of
the marginal constraints is at most \(1+\sum_j(n_j-1)\le b\).
Each extreme vector has at most this many positive coordinates:
otherwise a dependence among its positive columns permits a
two-sided supported movement. Decompose \(w\) into these
extreme arrays \(w_\ell\) with coefficients \(t_\ell>0\).
Each gives a law \(\nu_\ell\) on at most \(b\) sites \(x(u)\).
The \(w_\ell\)-law of \((P_jx(u),u_j)\) is a valid projected
plan to the corresponding view of \(\mu\). Its costs over
all views, before taking the \(p\)-th root, are bounded by the
sum of the decorated tuple costs. For finite \(p\), their
average over the extreme arrays is bounded by
\[
 \sum_\ell t_\ell\Delta_p(\mu,\nu_\ell)^p
 \le\mathbb E\sum_j d_{Y_j}(P_jx(u),u_j)^p
 \le m\,\Delta_p(\mu,\nu)^p ,
                                                               \tag{5}
\]
since individually each edge is at most \(E_p(y,u)\).
For \(p=\infty\), every positive tuple in a contributing extreme
array occurs in \(w\), so all relevant costs are at most
\(\Delta_\infty(\mu,\nu)\).

Use the finite-cap modulus at each \(\nu_\ell\), mix the resulting
source plans with their common \(\mu\) marginal, and apply (4)
to (5). This gives
\(W_p(\mu,\widehat\nu)\le C\omega(m^{1/p}\Delta_p(\mu,\nu))\).
The snap error and triangle inequality prove the desired bound.
These steps never compose two Hölder exponents; the snap uses
the same modulus already tested on Dirac pairs. Necessity is
by restriction. For the qualitative assertion either use the
finite-cap implication to the existence of a modulus in §2,
or observe that when the projected costs vanish, \(x(u)=y\)
almost surely by the Dirac case of finite-cap injectivity.
Then each \(\nu_\ell=\mu\) by the finite test. This explains why
the finite simplex rank rather than the full Cartesian tuple
count is the correct cap for this reduction.

## 4. Exact semialgebraic powers and an independent-of-views bound

Use maximum norms here; fixed norm changes affect each distance
by constant factors independently of \(p\). For fixed margins,
\(W_\infty(\mu,\nu)\) is the minimum over finitely many feasible
transport trees of the maximum distance along their positive
edges. The function \(\Delta_\infty\) is a maximum of the
analogous functions over views. Both are continuous semialgebraic
functions of the site coordinates. Test for an exact collision
at each roster by quantifier elimination in these site variables.

Under injectivity, on each roster the one-variable maximal
function \(R_v(u)\) given by maximizing \(W_\infty\) subject to
\(\Delta_\infty\le u\) is semialgebraic, by elimination, and tends
to zero as \(u\downarrow0\) by compactness. On a sufficiently small
positive interval it is either zero or has leading behavior
\(c u^\gamma(1+o(1))\) with \(c>0\) and a positive rational
\(\gamma\). This is the ordinary semialgebraic Puiseux
dichotomy (for instance the same maximal-graph argument in
[BN, proof of Theorem 2.2]). Thus the maximal admissible
exponent in \((0,1]\) is \(\min(1,\gamma)\), or \(1\) in
the zero case. Compactness extends the local estimate to all
\(u\), and the minimum of the roster exponents is the exact
full exponent by §2. The one-sided statement follows from §3.

For an explicit finite method, take a quantifier-free formula for the
graph of \(R_v(u)\). Since its graph has empty interior, every
point on it belongs to the zero set of some nonzero
nonconstant polynomial in a sign description. The product of
these polynomials gives a polynomial relation on the graph;
discard identically zero polynomials and constant atoms.
On a nonzero local branch, cancellation of least order
in the relation requires at least two monomials
\(u^{i_1}z^{j_1},u^{i_2}z^{j_2}\) with \(j_1\ne j_2\)
and \(i_1+j_1\gamma=i_2+j_2\gamma\).
It suffices to enumerate all resulting positive rational slopes
not exceeding one, and the candidate 1. Validity of each bound
\(R_v(u)\le C u^{a/b}\) is a first-order real decision:
raise to the denominator power and quantify a constant (using
nonnegative quantities). This avoids making a complexity
claim about computing an analytic branch or depending on a real
input exponent \(p\). Iterate over the finite rosters.

If the views are polynomial, the graphs of
\(f=\Delta_\infty\) and \(g=W_\infty\) at a roster admit
quantifier-free descriptions of degree at most \(D\): write the
finite minimum and maximum of absolute coordinate differences
by threshold tests and a disjunction of equality to one of the
polynomial values. There are no extra site or weight variables
in these graph descriptions. The domain has \(d(a+b)\) dimensions.
As \(f^{-1}(0)\subseteq g^{-1}(0)\), [BN, Theorem 2.2]
gives \(g^N\le c f\) with
\(N\le(8D)^{2(d(a+b)+7)}\), regardless of the number of graph
predicates. Minimize over the finitely many rosters,
using the common order-independent exponent from §2.
This proves (1), with no corresponding independence assertion
for the constant.

## 5. Repair at a noninjective menu without new atoms

For a set \(J\) of labeled view edges let \(E_J\) be the subset of
site tuples in \(X^{a+b}\) on which all those edge distances
vanish. It is nonempty (co-locate every site) and closed.
For the maximum product metric, let \(d(z,E_J)\) be coordinate
correction cost, and \(r_J\) the maximum edge residual
(\(r_\varnothing=0\)). By compactness and continuity, finitely
many edge sets admit one common concave modulus
\(d(z,E_J)\le\omega_{\mathrm{site}}(r_J)\). One can use the
construction in §2 on the maximum of their distance functions
subject to \(r_J\le u\). In the semialgebraic case,
\(d(z,E_J)\) is semialgebraic by minimization over a compact
set. Applying the same one-variable argument as in §4
gives the maximal common site exponent \(\sigma\in(0,1]\)
and its effectiveness for algebraic descriptions.

Choose view trees and decompose the weights as in §2.
For finite \(p\) discard all \(v_\ell\) with
\(t_\ell\le\epsilon^p\). The discarded sum is at most
\(|\mathcal R|\epsilon^p\) and for a fixed sufficiently small
\(\epsilon_0\) is at most \(1/2\). At each retained vertex
every positive projected edge has residual at most
\(c_0^{-1/p}\Delta_p/\epsilon\), by (3).
Take \(J\) to be the union of these retained positive edge
sets. Correct the *one* common site tuple into \(E_J\)
at cost at most \(\omega_{\mathrm{site}}(c_0^{-1}\Delta_p/\epsilon)\).
Renormalize the retained mixture of weight vertices for both
laws. The same selected transport trees remain feasible at
these new weights and are zero cost at the new sites. Each
law still has at most its original cap. At fixed sites, the
change in weights costs at most
\(\operatorname{diam} X(|\mathcal R|\epsilon^p)^{1/p}\):
couple the common masses and transfer the total discarded
fraction. The site move at the new weights costs at most the
maximum point motion. These two costs give (2). If
\(\Delta_p=0\) do nothing; for large \(\Delta_p\) use one
common point as needed. For a power setting, balance
\(\epsilon=\Delta_p^{\sigma/(1+\sigma)}\) at small
\(\Delta_p\).

If \(p=\infty\) use the supports of bottleneck optimal plans
directly at the original weights. Their edge residuals are at
most \(\Delta_\infty\). If the margins are fixed and \(p<\infty\),
positive masses of all feasible basis plans at that fixed
roster have a positive lower bound, so use the supports of
optimal finite-\(p\) plans with residual at most a constant
times \(\Delta_p\). In both cases the same site correction
works without changing any weight. These two improvements
do not assert linear repair for all variable weights.

## 6. Sharp examples: mixtures and weight--site interaction

For a nonlinear inverse with no critical gradient in any
view, take \(X=[0,1]^2\), cap two, and observations
\[
                  x,\qquad y,\qquad x+y^q,\qquad q\ge2
                  \text{ an integer}.
\]
The stack contains the identity coordinates, so is pointwise
bi-Lipschitz, and each scalar gradient is nowhere zero.
Nevertheless the sharp mixture exponent is \(1/q\).
Map the source first by \(T(x,y)=(x,y^q)\).
The three transformed views \(x,y^q,x+y^q\) are distinct
linear functionals in the transformed space. They determine
every two-atom target even among arbitrary probability
laws: an outside site in the intersection of the three
support preimages would have to match one of the two
target sites under at least two independent functionals,
so would equal that site. The remaining weights are then
read in some separating view. The pinned finite-cap linear comparison [C0, §3] yields a
linear inverse on the transformed laws. If the second law is
unrestricted, use the same comparison at the finite cap in §3
and apply that reduction. The second view can be transformed from
\(y\) to \(y^q\) at Lipschitz cost at most \(q\).
The inverse of \(T\) is \(1/q\)-Hölder on the square,
which gives the claimed exponent for the laws by (4).
For sharpness take equal weights on diagonally opposite
corners \((0,0),(t,t)\) versus the antidiagonal
\((0,t),(t,0)\), \(0<t<1\).
The first two views agree. In the third view the sorted
pairs are \(0,t+t^q\) and \(t^q,t\); their discrepancy is
\(t^q\) for every \(p\), by the ordered one-dimensional
coupling. The full source distance is \(t\) for every
\(p\) even in the maximum norm. Thus pointwise stability of
the joint map does not bound the conditioning of independently
unlabeled image laws.

For the repair example retain the square but use just the
view \(x^q\). All selected edge equations assert equality of
horizontal coordinates along a bipartite graph. In each
connected component of that graph their coordinate
differences are bounded by a constant times the \(1/q\)-th
power of the greatest residual, by the scalar root
inequality along a path. Aligning them to one member proves
\(\sigma\ge1/q\); taking one edge at 0 and \(t\) gives equality.
Fix any finite \(p\) and compare two laws on sites
\(A=(0,0)\), \(B=(t,1)\) with weights
\((1/2+t^p,1/2-t^p)\) and \((1/2,1/2)\), respectively.
Their single projected \(W_p\) discrepancy is \(t^{q+1}\).
Any repair at cost less than \(c t\), with a sufficiently
small absolute \(c>0\) and small \(t\), must keep one site of
each repaired law near each of \(A,B\): a missing anchor
neighborhood would cost a fixed positive amount of transport,
and the cap is two. At most \((2ct)^p\) mass crosses between
the two anchor neighborhoods, since the cross-anchor distance
is at least \(1/2\). Thus each repaired lower-anchor weight
is within \((2ct)^p\) of its original such weight, and the two
weights still differ. Moreover at least \(1/4\) mass from
each anchor goes to its one associated repaired site, so
its horizontal shift is at most \(4^{1/p}ct\le4ct\).
For \(c<1/16\) the horizontal ranges near 0 and \(t\)
are disjoint, and strictly monotone \(x^q\) preserves that
separation. Exact equality of the projected laws would
force equal weights at the lower anchors, a contradiction.
The repair cost is therefore at least \(c t\).
This proves the sharp general exponent \(1/(q+1)\)
in (2) for \(\sigma=1/q\). With bottleneck cost or fixed
one-point weight rosters, a pair of single-point laws at
horizontal separation \(t\) already shows sharpness of the
site exponent \(1/q\): at cost less than \(t/3\), the two
horizontal repair supports stay in disjoint neighborhoods.
This stays true for the bottleneck even if extra atoms are
allowed.
