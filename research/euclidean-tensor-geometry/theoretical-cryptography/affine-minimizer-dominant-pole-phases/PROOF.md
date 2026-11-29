# Dominant poles from the affine lattice of a minimizing face

Consider a compact nonempty rational polytope \(P\subset
\mathbb R^n\), and on it the convex piecewise affine function
\[
             F(x)=\max_{j\in J}(c_j+\ell_j(x)),
                    \qquad c_j\in\mathbb Z,\quad
                    \ell_j\in(\mathbb Z^n)^* .
\]
Fix finitely many rational affine probe forms \(H_i\).
For each sign pattern of the \(H_i\), including signs zero,
give its points the weight \(w_\sigma(q)\). The \(w_\sigma\)
are rational functions without poles on \(q\ge2\), strictly
positive there, with finite strictly positive limits at
infinity. Set, for positive integers \(L\),
\[
 A_L(q)=\sum_{a\in LP\cap\mathbb Z^n}
              w_{\operatorname{sgn} H(a/L)}(q)\,
              q^{-L F(a/L)},\qquad
 Z_q(T)=\sum_{L\ge1} A_L(q)T^L.                                \tag{1}
\]
Weights on a boundary are the ones explicitly assigned to its
sign pattern. They are not inferred by taking a limit from a
neighboring chamber.

Let \(h=\min_P F\), \(M=\{x\in P:F(x)=h\}\),
\(d=\dim M\), and \(V=\operatorname{span}_{\mathbb R}(M-M)\).
The set \(M\) is a rational polytope, though it need not be a
face of \(P\). Write \(e\) for the least positive integer
such that \(\operatorname{aff}(eM)\) contains an integer point.
It is the affine \(d\)-index of \(M\), not its vertex
denominator. Its contribution is different from that of
the rational height \(h\).

**Theorem 1.** The series (1) is rational in \(q,T\). Its
radius in \(T\) for every fixed real \(q\ge2\) is \(q^h\),
with a positive real pole of order exactly \(d+1\).
On the circle of radius \(q^h\) all poles have order at
most \(d+1\). The ones of order exactly \(d+1\) can occur
only at \(q^h\xi\) with \(\xi^e=1\); for every sufficiently
large \(q\) they occur at all \(e\) such points. This does
not bound the phases of poles of lower order on that
circle for a general \(P,F,H\). Also
\(\operatorname{den}(h)\mid e\).

More precisely, there are explicit nonnegative normal-lattice
sums \(b_0(q),\ldots,b_{e-1}(q)\) with \(b_0(q)>0\) such that
\[
         L^{-d}q^{hL} A_L(q)\longrightarrow b_r(q)
                       \quad (L\longrightarrow\infty,\ L\equiv r\bmod e).
                                                                    \tag{2}
\]
Each \(b_r\) is effectively a rational function of \(q^{1/e}\).
For fixed \(q\), a candidate \(q^h\xi\), \(\xi^e=1\), has order
\(d+1\) if and only if \(\sum_{r=0}^{e-1}b_r(q)\xi^r\ne0\).
In the abstract model the qualification on large \(q\) cannot
in general be omitted.

**Theorem 2.** Apply this to independent primitive Haar columns
\(U,Z_1,\ldots,Z_n\) in \(O^3\) over a nonarchimedean local
integer ring of residue size \(q\). For any finite simple graph
\(G\) on \(\{1,\ldots,n\}\), mark only
\[
                v\det(U,Z_u,Z_v)\ge L \quad (uv\in E(G)).        \tag{3}
\]
With \(A_L(q)\) now the probability of these ordinary marks,
Theorem 1 holds with \(P=[0,1]^n\) and
\[
          F(x)=2\sum_v x_v+
                    \max_{B\ {\rm forest}}\sum_{uv\in B}(1-x_u-x_v).
                                                                    \tag{4}
\]
The primal mask graph has treewidth at most
\(\operatorname{tw}(G)+1\) when \(G\) is nonempty.
There are consequently width-three masks without zero
guards with exactly \(k\) poles on their first circle,
for every \(k\ge2\) and all sufficiently large residue sizes.
One family has radius \(q^{6k-3-1/k}\). Another, with the same
\(k\) phases, has radius \(q^{k(6k-3)-1}\), an integer power of
\(q\). Thus even an integral rate need not have trivial
dominant phase. For the first family the common pole order is
\(2+\max(0,k-3)\); for the second it is
\(1+k(1+\max(0,k-3))\).
In either family the positive pole has the stated radius
and order for every residue size \(q\). At all sizes the
first circle has no other possible phases than the \(k\)-th roots.

Moreover a mask of just \(17m-6\) columns (\(m\ge1\))
can have first positive pole with exponent of reduced
denominator exactly \(2^m\), for **every** residue size.
For large residue sizes it has exactly \(2^m\) first-circle
poles, all of order \(m+1\).
Another mask on \(51m-37\) columns (\(m\ge2\)) has exactly
\(2^m\) first-circle poles, all of order \(3m\) for large
residue sizes, while its first radius is the integer
power \(q^{44m-33}\). Both constructions have treewidth
at most three and use a single threshold and no guards.

For arbitrary common-anchor graph masks with \(n\) nonanchor
columns every pole, not only one on the first circle, is a
root of a binomial \(1-q^{-s}T^t\) with \(1\le t\le2^n\).
Thus the upper and lower bounds give a sharp exponential
growth class in the number of columns, without asserting
this upper bound for general treewidth-three masks.

## 1. Integral normal fibers and the gap

Since \(V\) is rational, \(V\cap\mathbb Z^n\) is a primitive
rank-\(d\) sublattice: if a nonzero integer multiple of an
integer vector is in \(V\), the vector is in \(V\). Complete
an integer basis of this sublattice to a unimodular basis
of \(\mathbb Z^n\). Write its two column blocks as \(K\) and
\(J_0\), of sizes \(d\) and \(m=n-d\). Let \(\theta,\psi\)
be the two coordinate projections in that basis, so that
\[
  a=K\theta(a)+J_0\psi(a),\qquad \psi(\mathbb Z^n)=\mathbb Z^m,
               \qquad \ker_{\mathbb R}\psi=V .
\]
In particular this is a quotient by the *full affine direction
space* of \(M\), not by the linear span of \(M\) as a subset
based at the origin. Put \(\eta=\psi(M)\), a single rational
vector, and
\[
     M'=\{x\in\mathbb R^d:Kx+J_0\eta\in M\}.
\]
Its ordinary coordinate volume is the relative volume of \(M\)
normalized by the lattice \(V\cap\mathbb Z^n\).
For \(d=0\), \(\mathbb R^0\) is a single point with volume one.
The integer \(e\) in the theorem is exactly the order of
\(\eta\) in \(\mathbb Q^m/\mathbb Z^m\); if \(m=0\) take \(e=1\).
Indeed a point in \(\operatorname{aff}(eM)\) has projection
\(e\eta\), and every integral projection lifts to an integer
point. All candidate \(a\)'s at scale \(L\) split uniquely into
\[
  z=\psi(a)-L\eta\in\mathbb Z^m-r\eta,\qquad
                 a=Kk+J_0(L\eta+z),\quad k\in\mathbb Z^d,
                 \qquad r=L\bmod e .                            \tag{5}
\]
This lattice shift is exact at every \(L\). There is no
condition involving the individual vertex denominators of \(M\).

Let \(I\subseteq J\) consist of the affine branches of \(F\)
which equal \(h\) identically on \(M\). It is nonempty and is
the active set at every point of \(\operatorname{relint}M\).
In fact, \(c_j+\ell_j\le h\) on \(M\); equality at a
relative interior point forces equality everywhere by affine
linearity. Each \(\ell_j\) for \(j\in I\) kills \(V\), so
\(h=c_j+\ell_j(J_0\eta)\) gives \(eh\in\mathbb Z\).
Represent \(P\) by finitely many weak rational affine
inequalities \(G_i(x)\ge0\), using two inequalities for
an equality if necessary. With \(G_i^{\rm lin}\) denoting
its linear part, let
\[
 \mathcal N=\{z\in\mathbb R^m:
       G_i^{\rm lin}(J_0z)\ge0
           \text{ whenever }G_i|_M=0\},\qquad
       g(z)=\max_{j\in I}\ell_j(J_0z).                              \tag{6}
\]
For fixed \(z\) and \(x_0\in\operatorname{relint}M\),
the points \(x_0+\varepsilon J_0z\) lie in \(P\) for all
sufficiently small \(\varepsilon>0\) exactly when
\(z\in\mathcal N\). If \(z\notin\mathcal N\), a universally
tight inequality fails for every \(x\in\operatorname{aff}M\).
When \(z\in\mathcal N\), the active branches for evaluating
the maximum for small \(\varepsilon\) are among \(I\)
and
\[
              F(x_0+\varepsilon J_0 z)-h=\varepsilon g(z).       \tag{7}
\]
Strict inactive branches and nonidentically tight
inequalities have a positive margin at \(x_0\).
Equation (7) is directional; no coercivity
is asserted outside \(\mathcal N\).

We use the elementary polyhedral error bound
\[
                  F(x)-h\ge c\,\operatorname{dist}(x,M)
                                     \qquad (x\in P) .          \tag{8}
\]
This follows by a finite closed subdivision of \(P\) on
which \(F\) is affine. In a cell with any optimal vertices,
express a point as a convex combination of vertices;
the total mass on nonoptimal vertices is at most its gap
divided by the smallest positive vertex gap there.
Moving that mass to an optimal vertex costs at most
the cell diameter times that mass. A cell with no
optimal vertex has a uniform positive gap; a cell
all of whose vertices are optimal is in \(M\).
This proves (8) even if \(P\) is lower dimensional; the
case \(P=M\) is vacuous. If \(m>0\), projection implies
\(\operatorname{dist}(x,M)\ge
\|\psi(x)-\eta\|/\|\psi\|\). Apply to (7) and also to
(5) to conclude, for some \(c_0>0\),
\[
 \begin{split}
    g(z)&\ge c_0\|z\|\quad(z\in\mathcal N),\\
    LF(a/L)-hL&\ge c_0\|z\|\quad(a\in LP).
 \end{split}                                                       \tag{9}
\]
For \(m=0\) both bounds are harmless with only \(z=0\).
If \(P=M\) but \(m>0\), (7) and \(P=M\) imply
\(\mathcal N=\{0\}\). This handles affine constraints
and one-sided endpoint cones without adding inadmissible
transverse points.

## 2. The exact leading coefficient on each class

For \(z\in \mathcal N\) let
\[
 c(z;q)=\int_{M'} w_{\sigma(x,z)}(q)\,dx.                        \tag{10}
\]
The sign used in (10) for probe \(H_i\) is
\(\operatorname{sgn}H_i(Kx+J_0\eta)\) if its restriction
to \(M\) is not identically zero, outside its zero
set of relative measure zero. If it is identically
zero, use \(\operatorname{sgn}H_i^{\rm lin}(J_0z)\),
including zero. Set \(c(z;q)=0\) for \(z\notin\mathcal N\).
The integral is a finite weighted sum of volumes of
rational polytopes in the \(K\)-coordinates, with exact
signs on the affine identities. It is effectively rational
in \(q\). Its only \(z\)-dependence is through the signs
of a fixed finite list of rational linear forms and the
membership in \(\mathcal N\).

Fix a class \(r\) and one \(z\in\mathbb Z^m-r\eta\).
Use (5), placing the terms of (1) from this normal
layer on the half-open mesh boxes
\(k/L+[0,1/L)^d\), with value
\(w_{\operatorname{sgn}H(a/L)}(q)q^{hL-LF(a/L)}\);
use zero for \(a/L\notin P\).
Their integral is precisely the contribution
to \(L^{-d}q^{hL}A_L(q)\).
At a point \(x\) of the relative interior of \(M'\),
away from the nonidentically vanishing probe walls,
the mesh point \(k/L\) ultimately lies in a compact
interior neighborhood. The margins underlying (7)
are uniform on this neighborhood, and the exact
gap is \(g(z)\): the tight branches kill all the
mesh errors in the \(K\)-space.
The weights are exactly those assigned in (10).
Outside \(M'\), a point \(x\) at positive distance
from that set eventually has positive gap bounded
away from zero on the normalized scale, whenever
its mesh boxes are feasible, by (8).
Thus the step-function integral tends to
\(q^{-g(z)}c(z;q)\) for \(z\in\mathcal N\), and to zero
otherwise. The relative boundary of \(M'\) and
the nonidentically vanishing probe walls have measure
zero; when \(d=0\), the affine chart contains one
point and there is no such exceptional set.
The step functions are bounded, with bounded support
in the \(\theta\)-projection of \(P\) enlarged by a
unit box.

For all \(L\ge1\) the number of points in a normal
layer is \(O_P((L+1)^d)\), uniformly in \(z\), since
the integer coordinate \(k=\theta(a)\) belongs
to the fixed compact box \(L\theta(P)\) enclosed
in a coordinate box. The weights are bounded
uniformly on \(q\ge2\): there are finitely many and
they have finite limits at infinity and no poles.
Together with (9) this bounds every normalized
layer by \(C\,2^{-c_0\|z\|}\).
On each shifted lattice the bound is summable.
Taking the limit of the whole sum proves (2) with
\[
 b_r(q)=\sum_{z\in(\mathbb Z^m-r\eta)\cap\mathcal N}
                                q^{-g(z)}c(z;q).               \tag{11}
\]
The same uniform domination applies to \(q\to\infty\)
in (11). There is a layer \(z=0\) precisely for \(r=0\),
and precisely this layer can have \(g(z)=0\).
Its leading coefficient tends to the integral of
the corresponding positive limiting weights over
\(M'\), which is strictly positive. The other
classes tend to zero. This is the step that
prevents simultaneous cancellations for large \(q\):
a comparison of volumes of optimal cells alone
would not control the off-optimum infinite tails.

For effectivity, obtain \(M\) by finite rational
polyhedral operations and obtain the primitive
basis by integer normal form. Partition the
normal cone by rational homogeneous sign walls
in (10) and by the maximizing linear form
for \(g\), and if necessary also by orthants to
give pointed cones. On each cell \(c(z;q)\) is a
fixed rational function in \(q\) and \(g\)
is linear. The lattice in (11), after replacing
\(z\) by \(ez\), is one residue coset modulo
\(e\mathbb Z^m\) in \(\mathbb Z^m\). Moreover
\(e g(z)\) is a nonnegative integer on that lattice.
In each simplicial cone, use its primitive rays
in the sublattice \(e\mathbb Z^m\), together with
the finitely many representatives of the residue
coset in a half-open parallelepiped. Translating
by those rays preserves the residue coset; open
faces can be included or subtracted separately.
The series in \(q^{-1/e}\) is therefore a rational
function, with convergent geometric factors by (9).
This computes (11) without claiming efficient
triangulation or coefficient listing.

## 3. From the clock to actual poles

For rationality of (1), homogenize \(P\) and partition
its cone \(\{(L,a):L\ge0,\ a\in LP\}\) by the weights'
sign walls and maximizing branches of \(F\).
The cone is pointed since at \(L=0\) it contains only the
origin. On each piece the summand at an integer point
is a fixed rational function of \(q\) times a monomial
in \(q,T\). Triangulation and fundamental parallelepipeds
in the integer lattice give rational series; relatively
open faces can again be handled by subtraction, and
the scale-zero term is discarded. All nonzero rays
have positive \(L\)-coordinate. Their denominator
factors have the form \(1-q^{-s}T^t\) with \(s\in
\mathbb Z\), \(t\in\mathbb Z_{>0}\).
This proof of rationality needs no claim that every
such factor is an actual pole.

The bound on the total mesh sum shows that
\(q^{hL}A_L(q)=O_q(L^d)\); (2) with \(r=0\),
where \(b_0(q)>0\), makes the radius exactly \(q^h\).
For \(|\xi|=1\) and \(0<x<1\), multiplying
\(Z_q(q^h\xi x)\) by \((1-x)^{d+1}\) gives the limit
\[
 \begin{cases}
     \dfrac{d!}{e}\displaystyle\sum_{r=0}^{e-1} b_r(q)\xi^r,
                           &\xi^e=1,\\[4pt]
     0,&\xi^e\ne1 .
 \end{cases}                                                     \tag{12}
\]
To see this, substitute \(q^{hL}A_L(q)=L^d b_{L\bmod e}(q)+o(L^d)\).
The error goes to zero under this Abel scaling by the bound
\(\sum_{L\ge1} L^d x^L=O((1-x)^{-d-1})\):
discard a fixed initial segment and uniformly bound
the rest by any prescribed multiple of \(L^d\).
For the periodic leading term, finite Fourier expansion
reduces to \(\sum L^d y^L\); at \(y=x\) its
scaled limit is \(d!\), and at a fixed nontrivial
rotation it is a rational function with no pole
there. This proves (12) also for \(d=0\).
Rationality and \(|Z_q(q^h\xi x)|\le Z_q(q^h x)\) exclude
any higher-order pole on the circle; a nonzero limit
in (12) is precisely the occurrence of order \(d+1\).
At \(\xi=1\) it is nonzero for every \(q\).
For large \(q\) the inequality
\(b_0(q)>\sum_{r>0} b_r(q)\), proved in Section 2,
makes every Fourier coefficient nonzero.

For a scope example in (1), let \(P=[0,1]\),
\(F(x)=|2x-1|\), and give weight \(1-2/(3q)\) at
\(x=1/2\) and weight one elsewhere. Here \(d=0\),
\(h=0\), \(e=2\); all weights have limit one.
For even \(L\) the normal gap \(|2a-L|\) runs through
even nonnegative values, twice when positive.
For odd \(L\) it runs twice through the positive odd
values. Thus
\[
       b_0(q)=\frac{1+q^{-2}}{1-q^{-2}}-\frac{2}{3q},
                     \qquad
       b_1(q)=\frac{2q^{-1}}{1-q^{-2}}.
\]
They coincide at \(q=2\), so the negative phase
has no pole there, though it is present for large \(q\).
This example concerns the general positive weight model,
not an assertion about a cancellation for a graph mask.


The exclusion of extra phases in Theorem 1 is genuinely
a highest-order statement. For example put
\(P=[0,1]\times[0,1/3]\), \(F(x,y)=|2x-1|\), and all
weights one. The normal layer is the same as in the
previous example without its exceptional weight, but
the tangential factor is exactly \(\lfloor L/3\rfloor+1\).
Thus \(h=0,d=1,e=2\), and the order-two poles are
at \(1,-1\). There is also an order-one pole at either
primitive cube root (and in particular an order-one
phase not covered by \(e\)). The exponentially small
tails from cutting off \(x\) do not affect these
poles. To see the order-one residue, write the
product as \((L/3)b_{L\bmod 2}\) plus
\((1-(L\bmod 3)/3)b_{L\bmod 2}\).
At a primitive cube root the first summand is
regular, while the Fourier coefficient of the
second factors, by the coprimality of two and
three, into a nonzero Fourier coefficient of
\((1,2/3,1/3)\) and the positive mean of
\((b_0,b_1)\). This is another abstract example,
not a claim of such lower phases for (15).

## 4. The ordinary primitive-column mask

Condition on the primitive anchor \(U\), and send it
to \(e_1\) by an integral invertible change of basis.
This preserves the other independent Haar laws and all
determinant depths. Write \(w_v\in O^2\) for the last
two coordinates of \(Z_v\) in this basis. The family
of conditions (3) is exactly \(v\det(w_u,w_v)\ge L\).
Relative to unconditioned additive Haar on \(O^2\),
the projection \(w_v\) has density
\[
 \frac{1}{1-q^{-3}}
       \begin{cases}
         1,&w_v\notin\pi O^2,\\
         1-q^{-1},&w_v\in\pi O^2 .
       \end{cases}                                                \tag{13}
\]
Indeed primitivity of \(Z_v\) merely requires its first
coordinate to be a unit in the second case; its
unconditional primitivity probability is \(1-q^{-3}\).
This formula does not condition \(w_v\) itself to be
primitive and holds even for the zero residue at length \(L\).
The conditional law of the whole mask does not depend
on the chosen anchor.

Let \(a_v\in[0,L]\cap\mathbb Z\) be the minimum
valuation of \(w_v\bmod\pi^L\), setting \(a_v=L\)
for its zero residue. At a nonzero vertex divide out
the radial factor to obtain a primitive vector in two
coordinates of length \(L-a_v\). Its direction is a
point of the projective line over that finite chain ring,
with \(q+1\) first-level values and exactly \(q\) lifts
per subsequent level. Each direction of length \(D>0\)
has \((q-1)q^{D-1}\) primitive vector representatives.
A positive edge depth
\(\tau_{uv}= (L-a_u-a_v)_+\) forces equality of the two
directions to that depth. Indeed one unit axis in a
primitive vector reduces a vanishing determinant to
proportionality by a unit. Always \(\tau_{uv}\le
\min(L-a_u,L-a_v)\).

For \(j\ge1\) let \(c_j\) count the components of the
graph on \(L-a_v\ge j\) with edges \(\tau_{uv}\ge j\),
including isolates. Every component at the next
level lies in one old component and independently
lifts its direction. If \(s=\#\{v:a_v<L\}\),
the number of ambient two-row tuples in the stratum is
\[
   (q-1)^s(q+1)^{c_1}
       q^{\sum_v(L-a_v)-s+\sum_{j=2}^L c_j}.                   \tag{14}
\]
A maximum-weight forest for edge weights \(\tau_e\)
has total weight
\(\sum_{j=1}^L (\#\{v:L-a_v\ge j\}-c_j)\).
Descending greedy selection of edges proves this by
attaining the ordinary graphic forest rank at each
threshold. Negative weights are never needed, so the
same maximum is obtained with weights \(L-a_u-a_v\)
in place of \(\tau_e\). Dividing (14) by \(q^{2nL}\)
and applying (13), the exact stratum probability is
\[
 \underbrace{(1-q^{-3})^{-n}
       (1-q^{-1})^{\#\{v:a_v>0\}+s}(1+q^{-1})^{c_1}}_{W(a,L;q)}
  q^{-\,\left[2\sum_v a_v+
           \max_{B\ {\rm forest}}\sum_{uv\in B}(L-a_u-a_v)\right]}.
                                                                    \tag{15}
\]
This is (1) with (4). The prefactor depends only on
the three kinds of affine signs \(x_v,\ 1-x_v,\ 1-x_u-x_v\).
It tends to one uniformly over the finitely many
possible sign patterns. In particular no \(q\)-power
has been lost at \(a_v=0\) or \(a_v=L\).
Another consequence of (15) is that the distribution
depends only on \(q,L,G\), not on ramification or on
the characteristic of \(O\).

Put \(U\) in every bag of any tree decomposition
of \(G\). The resulting bags cover the primal graph
of the marked triples, and still have the running
intersection property. This proves the claimed width
bound without any assumption on rigidity of directions.
Isolated vertices can be omitted. If \(G\) has no
edges the event is automatic and \(Z_q(T)=T/(1-T)\),
also consistent with (4).

### A sparse-cell exponential upper bound

For this common-anchor graph model, not for arbitrary
three-column masks, every pole of (1) is a root of a
binomial
\[
          1-q^{-s}T^t,\qquad s\in\mathbb Z,\quad 1\le t\le 2^n .
                                                                    \tag{15a}
\]
In particular its radial exponent has reduced denominator
at most \(2^n\), and its phase is a root of unity of order
at most \(2^n\). For integer \(q\) its algebraic degree
over \(\mathbb Q\) is also at most \(2^n\).
On any fixed circle there are therefore at most
\(\sum_{t\le2^n}t\) possible phases.
Here \(n\) counts the graph vertices other than the
anchor. The linear-size examples in Section 6 show that
exponential growth in this size bound really occurs.

To get sparse defining rows use a different chamber
description than comparing all the dense forest sums.
For a fixed forest \(B\) write \(w_{uv}=1-x_u-x_v\).
Then \(B\) maximizes the sum of these weights if and
only if all three conditions hold:
\[
 \begin{array}{ll}
 w_f\ge0 & (f\in B),\\
 w_e\le0 & (e\notin B\text{ joins different components of }B),\\
 w_e\le w_f & (e\notin B\text{ has endpoints in the same component},
                  \ f\text{ on their unique }B\text{-path}).
 \end{array}                                                       \tag{15b}
\]
The three necessary conditions come respectively from
deleting \(f\), adding \(e\), and exchanging \(f\) for \(e\).
For sufficiency, at any positive real threshold \(c\)
the subforest of \(B\) restricted to \(w_f\ge c\)
has the same components as the full graph restricted
to \(w_e\ge c\): each omitted edge at that threshold
is replaced by its \(B\)-path entirely at or above the
threshold. This includes isolates, and omitted edges
across components cannot have positive weight.
Consequently \(B\) attains the maximal graphic rank
at every positive threshold. Integrating these ranks,
and using nonnegativity on \(B\), proves optimality
over all forests. Zero-weight edges may be retained
or omitted; no strictness at zero is imposed by (15b).

On the common-refinement cells use the cube, the
weak constraints (15b) and the signs of the three
kinds of probes in (15). Sum on the union of all
forest cells by inclusion–exclusion: when several
forests are simultaneously optimal their cost on
the intersection is the same. Thus only unions
of the sparse constraints are needed, not inequalities
between two arbitrary forest totals. Incorporate a
strict sign by taking the corresponding weak cell
and subtracting its zero face, with the assigned
weight of the original cell. Intersections and zero
faces of these inequalities or, equivalently, the
closure of any nonempty such strict part, keep the
same row types. All constants are integral.
The row vectors for the cube, the sign probes and
(15b) have only \(0,\pm1\) entries and Euclidean
norm at most two, since an edge difference contains
at most four distinct endpoints and coefficients on
a shared endpoint cancel. A vertex of any nonempty
bounded cell is fixed by \(n\) independent tight rows
also if the cell lies in a proper affine space:
otherwise a small two-sided shift along their common
kernel would contradict extremality.
Cramer's rule and Hadamard's inequality give a
common coordinate denominator dividing the determinant
of these rows, whose absolute value is at most \(2^n\).
Homogenize and triangulate using the existing rays only
(a pulling triangulation on the scale-one section
suffices); subtracted faces require no extra rays.
The primitive height \(t\) of a ray is the least
denominator of its vertex, proving (15a).
The special families below use a second chamber
description to exclude even lower-order stray phases
on the first circle, not just to bound their orders.

## 5. A family with exactly every prescribed number of first-circle phases

We use the graphs in the already established
[unweighted threshold result, Section 6](https://github.com/mxym/math/blob/13070e2db5f3fe11a3a81f9dd5fa856e10bd9b11/research/euclidean-tensor-geometry/theoretical-cryptography/laclair-binomial-edge-ideal-thresholds/PROOF.md#6-a-simple-subcubic-graph-for-every-denominator).
Here we additionally determine the entire minimizing
face of (4), since the optimum value alone does not
give the phase assertion.

For \(k\ge2\) let \(G_k\) have core cycle with successive
segments \(L_i-R_i-C_i-L_{i+1}\), \(i=1,\ldots,k\) and
\(L_{k+1}=L_1\). For \(i<k\) add a path
\(R_i-A_i-B_i-L_{i+1}\) and a distinct leaf at each of
\(A_i,B_i\). These graphs have treewidth at most two.
For a decomposition start with a width-two
decomposition of the cycle on \(L_i,R_i\) with the
temporary links \(R_iL_{i+1}\). Attach
\(\{R_i,L_{i+1},C_i\}\) at each such link.
For \(i<k\) also attach \(\{R_i,L_{i+1},B_i\}\)
to that link, then \(\{R_i,B_i,A_i\}\) to this new
bag and the two leaf bags at the latter.
Removing the temporary links leaves a valid
decomposition. The core and all positive-support
weights below refer to the original graph.

Write \(t=1/k\) and \(s_0=1-t\).
The forest mixture used in the threshold result can
be recalled directly. For \(j=1,\ldots,k\), form a
forest \(B_j\) by deleting just \(L_jR_j\) from the core
cycle, keeping the two leaves of every bypass, and
retaining, on each bypass, its middle edge when
\(j<k\) and its two outer edges when \(j=k\).
The outer edges do not connect their two core
endpoints to each other without the middle edge,
and the middle edge alone has no core endpoint.
Thus every \(B_j\) really is a forest.
Their empirical mean \(y\) has degree at most
two at each vertex: the horizontal core edges have
weight \(s_0\), the other core and leaf edges weight
one, and each bypass weighs \((t,s_0,t)\).
Its total is \(6k-3-t\).
For \(x\in[0,1]^V\), write the forest edge weights as
\(W_{uv}=1-x_u-x_v\). Then
\[
  F(x)\ \ge\ 2\sum_v x_v+\sum_e W_e y_e
        \ =\ 6k-3-t+\sum_v (2-\deg_y v)x_v.                   \tag{16}
\]
The only slack vertices of \(y\) are the leaves
and the core vertices \(L_1,R_k\).
Equality in the lower bound \(F(x)\ge6k-3-t\)
requires zero coordinates there and that *each*
\(B_j\) be a maximizing forest, since their weights
average to \(y\)'s objective.

We derive the necessary equations for such equality.
The horizontal omissions can be exchanged without
changing any bypass schedule: for any one of
the schedules already in use the resulting core
minus one edge is a tree and the bypass pieces
are still forests. Comparing from each \(B_j\)
shows all horizontal edge weights are equal,
say to \(t'\). All bypass weights must be zero.
Indeed, for any \(j<k\), one can add either outer
edge to the middle-only bypass of \(B_j\) without
creating a cycle. Thus both outer weights are
\(\le0\), and their presence in \(B_k\) makes them
\(\ge0\) by single-edge deletion.
From \(B_k\), replace either outer edge by the
middle edge, also without creating a cycle,
which gives middle weight \(\le0\). Its presence
in \(B_j\), \(j<k\), yields the reverse.
Hence for \(i<k\)
\[
 x_{R_i}+x_{A_i}=1,\qquad x_{A_i}+x_{B_i}=1,\qquad
                         x_{B_i}+x_{L_{i+1}}=1 .
\]
Together with \(1-x_{L_i}-x_{R_i}=t'\) this gives
\(x_{L_{i+1}}=x_{L_i}+t'\).
Since \(x_{L_1}=x_{R_k}=0\), it follows that
\(1=(k-1)t'+t'\), hence \(t'=t\).
The complete fixed coordinates are
\[
 x_{L_i}=(i-1)t,\quad x_{R_i}=1-it,\quad
 x_{A_i}=it,\quad x_{B_i}=1-it,\qquad
                         x_{\rm leaves}=0 .                   \tag{17}
\]
The \(A_i,B_i\) formulas use \(i<k\).
Exchanging a horizontal omission for either
incident \(C\)-edge shows that each \(C\)-edge must
weigh at least \(t\). With (17), their conditions
become
\[
 \begin{split}
 0\le x_{C_i}&\le\min((i-1)t,\,1-(i+1)t)\quad(i<k),\\
 0\le x_{C_k}&\le 1-t .
 \end{split}                                                    \tag{18}
\]
Conversely any choices (17)–(18) have zero bypass
weights, positive leaf weights and positive core
weights, the latter at least \(t\). The maximum forest
weight is exactly the weight of all the leaves
and the core except one minimum horizontal edge:
one must omit an edge of the core cycle; adding
zero-weight edges can never increase the objective.
Every \(B_j\) attains that weight, and (17) vanishes
at all slack vertices. Thus (16) is equality.
This proves (17)–(18) give the *entire* minimizing face.

The intervals in (18) have positive length only at
\(C_k\) and at \(2\le i\le k-2\), so
\(d=1+\max(0,k-3)\).
The affine index is \(e=k\): all fixed coordinates
have denominator dividing \(k\) and \(x_{L_2}=1/k\)
is fixed. The free coordinate axes are actual
coordinate directions. Each vertex of the box also
has denominator exactly \(k\).
This proves the stated radius, order and at least
the asserted largest-order phases for the one-copy
example. For \(k\) disjoint copies of \(G_k\), use
the *same* primitive anchor for all copies.
The additive forest optimization splits and its
minimizing face is the product of the \(k\) boxes.
The affine index is still \(k\), its dimension is
multiplied by \(k\), and the rate becomes
\(k(6k-3)-1\). Treewidth stays at most three
after putting the common anchor in the bags of
all components and connecting the decompositions.

Finally, for these two special families there are
no extra phases of smaller order on the first
circle. To verify this rather than assuming it
from the leading term, use the rational cone
construction of Section 3. On each chamber choose
one maximizing branch by a fixed tie order,
rather than recording comparisons of branches
which are not maximal. The maximizing regions
do not subdivide \(M\) except by excluding or
including it as a whole at their top dimensions:
each \(B\)-branch attaining \(h\) at any relative
interior point of \(M\) is tight all across \(M\),
and if tight only on the boundary its equality
on \(M\) cuts out a face. More explicitly, on
\(M\) the inequalities imposing that the chosen
branch is maximal are precisely equality of that
branch to \(h\), with any strict tie exclusions
removing some faces. The closure of a chamber
can be specified by making its strict linear
inequalities weak, and intersects \(M\) in a face
or the empty set. For the sign walls in (15)
this is checked separately: on \(M\) every
\(1-x_u-x_v\) is either positive everywhere or
identically zero, and the only nonconstant
endpoint sign restrictions for \(x_v,1-x_v\)
can impose \(x_{C_i}=0\), already a box face.
Thus every nonempty intersection of a chamber
closure with \(M\) is a box face (including the
whole box). The minimizing set within a closed
chamber is a face of that chamber because its
cost there is affine. Its vertices are therefore
vertices of that chamber, and conversely a chamber
vertex at minimum is a vertex of that minimizing
face.

For a cone over a closed chamber, triangulate
without adding rays (for instance, use a pulling
triangulation of the bounded cross-section).
The face subtractions for open chambers also use
old rays. Any denominator with pole on the
first circle must now come from a ray whose
normalized vertex is a minimizing vertex:
all chamber costs are at least \(h\).
That vertex belongs to a box face just
described, and its primitive integral ray has
height exactly \(k\), since its vertex denominator
is \(k\). The denominator factor is
\(1-q^{-kh}T^k\), with no other phase on the
circle. The strict noncancellation already
proved in (12) therefore shows that for
large \(q\) these are exactly the \(k\)
first-circle poles and all have the same
maximal order. This conclusion uses the face
structure of the example; Theorem 1 does not
claim it for arbitrary sign walls and polytopes.

## 6. Exponentially many first-circle phases with a linear-size mask

There is a more efficient graph construction than the
preceding family when the desired number of phases is a
power of two. It uses the same short bypass as Section 5
but places its two-port relations across a chain of
different core blocks. The resulting clock is not a
disjoint collection of independent denominators.

Fix \(m\ge1\). Use \(m\) disjoint core cycles, called
blocks \(j=1,\ldots,m\). On each block designate two
horizontal edges \(H_{j,1},H_{j,2}\), and for \(j\ge2\)
a third \(H_{j,0}\). Each horizontal edge \(H\) has its
own left and right endpoints \(L(H),R(H)\).
In each block take the cyclic order \((1,2,0)\), omitting
\(0\) on block 1. Between \(R(H)\) and the left endpoint
of the next horizontal edge insert a fresh intermediate
vertex \(C\), with the two incident core edges. Thus a
block has a cycle of length six or nine.

The horizontal edges occur exactly once in the following
ordered paths of labels:
\[
 \begin{cases}
 (H_{i,1},H_{i,2},H_{i+1,0}),&1\le i<m,\\
 (H_{m,1},H_{m,2}),& i=m .
 \end{cases}                                                    \tag{19}
\]
Between each successive pair \((H,H')\) in a path add
one bypass from \(R(H)\) to \(L(H')\) of length three,
with new internal vertices \(A,B\) and one distinct leaf
at both \(A\) and \(B\). Every horizontal endpoint has
at most one such attached bypass, and the first left and
last right endpoints of each path have none. Denote the
graph by \(D_m\).

All graphs are simple and subcubic. The first bypass
of each path is local to its block and lies parallel
to a two-edge core segment, as in Section 5. Use the
same width-two bags for each block and its local bypass.
There is only one path between any consecutive blocks,
the second bypass of (19) when \(i<m\); connect the
two block decompositions along two-vertex bags covering
that path and its two leaves. The graph of blocks is
a path, so this gives a tree decomposition of width
at most two, with no additional links. There are \(3m-1\)
horizontal edges with three core vertices apiece and
\(2m-1\) bypasses with four new vertices apiece.
Thus \(D_m\) has \(17m-7\) vertices, and the common-anchor
mask of (3) uses exactly \(17m-6\) primitive columns.

### The joint primal witness

Set \(\beta_0=0\), and
\[
               2\beta_i+\beta_{i-1}=1\quad(1\le i\le m),
         \qquad \beta_i=\frac{1-(-1/2)^i}{3}.                 \tag{20}
\]
For each core block omit exactly one horizontal
edge: an edge occurring in path \(i\) of (19) is
omitted with probability \(\beta_i\).
These probabilities sum to one on each block by
(20), because block \(j\) has two edges in path \(j\)
and one in path \(j-1\) if \(j\ge2\). The block choices
are independent. In each bypass on path \(i\), use just
its two outer edges with probability \(\beta_i\), and
just its middle edge otherwise, independently of all
other choices. Include all the leaves in both cases.
These are actual forests for *every* outcome. Each
core is cut to a tree by its omission. The outer pair
attaches two separate internal vertices to their own
core endpoints, but never connects those endpoints;
the middle edge attaches neither to any core. With
the leaves each separate piece remains a tree. This
argument covers the interblock bypasses: they, too,
never join their two endpoint cores in a forest of
the mixture.

Let \(y\) be the mean edge vector. Each core connector
has degree two; its two adjacent core edges are included
always. A horizontal endpoint of path \(i\) has expected
core degree \(2-\beta_i\) and gains exactly \(\beta_i\)
if it has a bypass. The internal vertices of a bypass
have degree \(1+\beta_i+(1-\beta_i)=2\), and every leaf
has degree one. Thus \(\deg_y\le2\) everywhere,
with strict inequalities exactly at leaves and the
unattached ends of the paths in (19). The expected
forest size is
\[
 \begin{split}
 y(E(D_m))
   &=(8m-3)+3(2m-1)+
             2\sum_{i<m}\beta_i+\beta_m\\
   &=15m-6-\sum_{i=1}^m\beta_i
     =\frac{44m}{3}-\frac{55}{9}
                                  +\frac{(-1/2)^m}{9}
      =:h_m .                                                  \tag{21}
 \end{split}
\]
The first term is the number of core edges remaining
after the \(m\) omissions. A bypass contributes
\(2+(\beta_i\cdot2+(1-\beta_i)\cdot1)=3+\beta_i\).
Summing the block omission equations gives
\(3\sum_{i<m}\beta_i+2\beta_m=m\), which proves the
second line. The denominator of \(h_m\) in lowest terms
is \(2^m\): each \(\beta_i\) in (20) has denominator
\(2^i\), with odd numerator \((2^i-(-1)^i)/3\).
Only the last summand has the largest denominator.

### Exact complementary slackness on all blocks

For any \(x\in[0,1]^{V(D_m)}\) equation (16), with
the new \(y\), gives \(F(x)\ge h_m\), and equality
requires \(x=0\) at each strict-degree vertex and
every forest in the mixture to be maximizing for
weights \(W_{uv}=1-x_u-x_v\).
All omission and bypass schedules have positive probability
since \(0<\beta_i<1\). Varying the single omission
in any one block while keeping all other choices
fixed then forces a common horizontal weight \(t_j\)
on that block. Holding the rest of the mixture fixed
and varying only one bypass forces all three of its
weights to be zero, exactly by single-edge additions,
deletions and replacements. In detail a middle-only
bypass can also include either one outer edge without
a cycle, so both outer weights are \(\le0\), and their
presence in the outer-pair forest makes them \(\ge0\).
Replacing either outer by the middle is acyclic, so
the middle weight is \(\le0\), and its presence in its
own forest gives the reverse. These modifications
never use all three bypass edges; the acyclicity
argument holds equally for local and interblock bypasses.

Zero weights on a bypass imply
\(x_{R(H)}+x_{L(H')}=1\) by alternating through its
three edges. A horizontal edge of weight \(t_j\)
implies \(x_R=1-t_j-x_L\). Beginning at \(x_L=0\)
on a path in (19), successively increment \(x_L\)
by the horizontal weight whenever moving through
its bypass to the next edge. The final right
endpoint is zero and therefore the horizontal
weights along the path sum to one. Hence
\[
                  2t_i+t_{i+1}=1\ (i<m),\qquad 2t_m=1.      \tag{22}
\]
This is a nonsingular triangular system, so every
minimizer must have \(t_i=\beta_{m+1-i}\).
In particular \(0<t_i\le1/2\).
The endpoint coordinates of all horizontal edges
are now fixed; each bypass's two coordinates are
fixed by its three zero weights, and all leaves
are zero. The fixed values really lie in \([0,1]\):
the left coordinates in each path are the partial
sums before its edges, and the right coordinates
are one minus the sums including their edge.
The bypass \(A,B\) values are complementary copies
of its endpoints' coordinates.

For the two-edge core segment through a connector
\(C\), the two weights must be at least its block's \(t_j\):
replace an omitted horizontal edge by omitting one
of these two edges, retaining the entire bypass
schedule. This preserves acyclicity in the full
graph, and any smaller weight would improve the
forest. Thus \(C\) is free on the interval from zero
to \(1-t_j\) minus the larger of the two neighboring
horizontal-endpoint coordinates.
All upper bounds are nonnegative because each
individual endpoint is at most \(1-t_j\).
Conversely when these bounds hold, the core weights
are positive and all at least their local \(t_j\).
Leaf weights are positive (wired bypass internal
coordinates are strictly less than one, because
the path weights remaining before and after each
wire are positive), and all other edges are the
zero-weight bypass edges. Any forest must omit
one edge of each original core cycle, so no forest
can exceed the sum of all positive weights minus
\(\sum_j t_j\). Every forest of the chosen mixture
attains that bound, and the zero slack coordinates
give equality in (16). In particular \(C=0\)
always attains the optimum, so \(h_m\) in (21)
is exactly the rate, not simply a lower bound.

For dimension and lattice index, the interval
through the local segment \(R(H_{j,1})\) to
\(L(H_{j,2})\) has upper bound zero, since the former
equals \(1-t_j\). In a block \(j\ge2\), the next
core segment from \(R(H_{j,2})\) to \(L(H_{j,0})\)
also has upper bound zero because the latter is
\(1-t_j\). The final segment from \(R(H_{j,0})=0\)
to \(L(H_{j,1})=0\) has upper bound \(1-t_j>0\).
In block 1 the returning segment instead runs from
\(R(H_{1,2})=1-2t_1\) to \(L(H_{1,1})=0\), with
upper bound \(t_1>0\); this includes \(m=1\).
Thus the entire minimizing set is a box in exactly
\(m\) free connector coordinates. Its affine index
is \(2^m\): all coordinates of its fixed part and
all interval endpoints have denominator dividing
\(2^m\), and the fixed coordinate \(L(H_{1,2})=t_1\)
has that exact denominator. All box vertices also
have denominator exactly \(2^m\).

### The ordinary first circle

Apply (3) to \(D_m\), with no other marks.
For every residue size the positive pole is the first
and its exponent \(h_m\) has denominator \(2^m\), with
order \(m+1\). For all sufficiently large residue sizes
there are exactly \(2^m\) poles on the whole first
circle, all of order \(m+1\). The exclusion of any
extra smaller-order phase repeats the geometric
criterion of Section 5: on the entire minimizing
box the core and leaf edge weights are positive
and the bypass edges have zero weight, and the
only probe walls that can cut the box are its
coordinate faces at zero. The maximizing-branch
chambers likewise restrict only to faces, so all
optimal rays used in the rational expression have
normalized vertices of denominator exactly \(2^m\).
For the single-copy mask, all \(2^m\)
phases are also present at any \(q=p^f\) with odd
\(f\), even small \(q\): (15) has rational
coefficients at fixed \(q\), and the conjugates
of \(q^{h_m}\) over \(\mathbb Q\) are precisely these
\(2^m\) roots, by coprimality of \(f(2^m h_m)\) to
\(2^m\), Bézout and Eisenstein for \(X^{2^m}-p\).

Finally for \(m\ge2\), take two disjoint copies of
\(D_m\) and one of \(D_{m-1}\), all with the same
primitive anchor in (3). The graph construction
remains of width at most three, with \(51m-37\)
columns. Its minimum in (4) is
\[
                      2h_m+h_{m-1}=44m-33,                 \tag{23}
\]
an integer. This is obtained by combining the
closed forms in (21): the two fractional
dyadic terms of one length cancel the one of the
previous length. Its optimizing box is the
product of the three boxes, of dimension \(3m-1\)
and affine index \(2^m\), and all its vertices
have denominator \(2^m\). The same chamber
argument excludes any other phases on the
first circle. Therefore a mask of linear size
with an integer power of \(q\) for the positive
radius can still have exactly \(2^m\) genuine
first-circle poles for all sufficiently large
residue sizes, each of order \(3m\).
The qualification for all odd \(f\) given for
\(D_m\) alone does not follow for (23) by Galois
conjugation.
