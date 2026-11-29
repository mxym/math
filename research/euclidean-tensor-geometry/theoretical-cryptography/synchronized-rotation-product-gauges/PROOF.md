# Synchronized gap measures for products of rotation Cantor sets

Hausdorff and centered packing measures at critical logarithmic gauges
need not multiply even when the geometry is a full Cartesian product.
The same small metric radius observes all axes at one time. We identify
the resulting joint arithmetic constants, and give sharp measurements
of the synchronization defect for golden-tail continued fractions.

## 1. Setting and statements

For \(d\ge1\) take irrational rotation numbers
\(\alpha_1,\ldots,\alpha_d\in(0,1)\), each of bounded continued-fraction
type. Fix strictly positive summable weights \(w_j\), \(j\ge1\), common
to all axes, and write \(\tau_m=\sum_{j\ge m}w_j\). Define
\[
 F_i(t)=\sum_{\{j\alpha_i\}\le t}w_j,\quad
 K_i=\overline{F_i([0,1])},\quad
 \nu_i=(F_i)_*\operatorname{Leb}_{[0,1]},\quad
 K=\prod_i K_i,\quad \nu=\bigotimes_i\nu_i.
\]
This is the full product, not one orbit or a diagonal subset of a
torus coding. Let \(h\) be continuous nondecreasing with \(h(0)=0\)
and assume
\[
             n^dh(w_n)\longrightarrow\eta,\qquad
             n^dh(\tau_n)\longrightarrow\eta,\qquad 0<\eta<\infty .
                                                                    \tag{1}
\]
No weight monotonicity is assumed. For example, a common exponential
weight sequence with \(-\log w_j\sim \kappa j\) gives
\(h(r)=(\log(1/r))^{-d}\) near zero and \(\eta=\kappa^{-d}\).

For the \(i\)-th circle, let \(L_i(n)\) and \(S_i(n)\) be the largest
and smallest **full** circular gap lengths of the \(n\) cuts
\(\{j\alpha_i\}\), \(0\le j<n\). Put
\[
 D=\limsup_n n^d\prod_iL_i(n),\qquad
 s=\liminf_n n^d\prod_iS_i(n).
                                                                    \tag{2}
\]
Both are positive finite in this bounded-type setting. With costs
\(h\) of diameters and ordinary centered packing outer measure, for
every Borel \(E\subseteq K\),
\[
             \boxed{\ \mathcal H^h(E)=\eta\,\nu(E)/D,\qquad
                     \mathcal P^h(E)=\eta\,\nu(E)/s .\ }      \tag{3}
\]
One can use the Euclidean norm or maximum norm for these measures
with the same constants. We make no assertion here for unrestricted
unbounded-type products.

If the \(\alpha_i\) are quadratic, (2) is the upper and lower extremum
of explicit log-periodic gap functions on the closure of a joint
linear phase flow. For two quadratics from distinct real quadratic
fields the two phase coordinates are independent in this sense, and
the two measures in (3) on \(K\) equal the products of their
one-dimensional \(h^{1/2}\)-measures. For two quadratics in the
same field (2) can instead be computed by one finite common log-period.
In either case the angular constants for a pair are algebraic.

For the family of all \(d\)-tuples with continued fractions eventually
all ones, put \(\varphi=(1+\sqrt5)/2\) and use the same \(w,h\)
throughout. Relative to the products of the respective
one-dimensional \(h^{1/d}\)-measures, the sharp extreme ratios are
\[
 \sup \frac{\mathcal H^h(K)}{\prod_i\mathcal H^{h^{1/d}}(K_i)}
       =\varphi^{(d-1)/2},\qquad
 \inf \frac{\mathcal P^h(K)}{\prod_i\mathcal P^{h^{1/d}}(K_i)}
       =\varphi^{-(d-1)/2}.                                  \tag{4}
\]
Neither extremum is attained for \(d\ge2\), though both can be
approached by the same slope choices. Products do hold when all
log clocks align. For example, with
\(\alpha=[0;\overline{1}]\) and \(\beta=[0;3,\overline{1}]\),
the two ratios are strictly unequal to one and are exactly
\(\varphi^2/\sqrt5\) and \(\sqrt5/\varphi^2\), respectively.

## 2. Synchronized depth and metric transfers

Ordering the jumps as in [G], every point of \(K_i\) is a right
value of \(F_i\) or a left limit at an orbit cut, with the usual
endpoint conventions. On axis \(i\), label the two sides of
jump \(w_j\) by bits. The bits are monotone in the spatial
coordinate and recover it by summing the selected weights. If two
product points first differ at index \(m\) on any axis, their
maximum-norm distance is between \(w_m\) and \(\tau_m\).
Indeed their distance on an axis first separated at \(m\) is at
least \(w_m\), and no coordinate can disagree at an earlier cut.
The reciprocal first-separator metric \(d_0\) equals \(1/m\).

For any set with at least two points, the least first separator
among its pairs is attained, since it is an integer. Its diameter
in \(d_0\) is the reciprocal of that least index, and its
maximum-norm diameter satisfies the same lower and upper bounds.
Thus (1) gives \(\mathcal H^h=\eta\,\mathcal H^d_{d_0}\),
using arbitrary sufficiently fine covers and diameter costs
\((\operatorname{diam}_{d_0})^d\) for the latter. Singletons
have zero cost. Fineness in the two metrics is equivalent
uniformly: use \(\tau_m\to0\) in one direction and the
positive minimum of any finite list of \(w_j\) in the other.

A synchronized depth-\(n\) cylinder \(C_n\) fixes bits of indices
\(1,\ldots,n-1\) on every axis. It is a product of angular arc
cylinders for the \(n\) cuts including zero, with clopen endpoint
copies in \(K\). Its mass is the product of the full angular
lengths. The cylinder has \(d_0\)-diameter at most \(1/n\).
For packing, define the depth premeasure at cutoff \(N\) using
disjoint cylinders of selected depths \(n\ge N\) meeting the
given set, with costs \(n^{-d}\). After passing to the limit and
taking countable-cover outerization call the result
\(\mathcal P_{\mathrm{dep}}\). A cylinder that persists for
several depths can have different costs; its selected depth is
used here, not its actual diameter.

The one-dimensional slow-variation proof in [G, §7] applies
to \(g=h^{1/d}\): its assumptions \(n g(w_n), n g(\tau_n)
\to\eta^{1/d}\) follow from (1). In particular \(h(cr)/h(r)\to1\)
for each fixed \(c>0\). For completeness, choosing \(1<B<A\),
all \(m\le j\le Bm\) have \(g(w_j)>g(\tau_{\lfloor Am\rfloor})\)
eventually, so \(\tau_{\lfloor Am\rfloor}/\tau_m=O_A(1/m)\).
Squeezing \(r\in(\tau_{m+1},\tau_m]\) and \(cr\) between tails
at \((1\pm\epsilon)m\) proves the slow variation and
\(m^dh(2r)\to\eta\).

A maximum-norm open ball of radius \(\tau_{m+1}<r\le\tau_m\)
contains its center's depth-\((m+2)\) cylinder. A fine disjoint
centered packing of balls thus gives a depth packing with
costs asymptotic to \(h(2r)/\eta\). Conversely choose one center
in each depth cylinder meeting the set and radius
\(r_n=\min_{j<n}w_j/3\). Disjoint cylinders at depths \(n,n'\)
have center bits differing at some index \(j<\min(n,n')\) on
an axis, so their maximum-norm balls are disjoint: both radii
are at most \(w_j/3\) and center distance at least \(w_j\).
By (1), \(n^dh(\min_{j<n}w_j)\to\eta\): use \(j=n-1\) for the
upper bound, and the uniform lower bound
\(h(w_j)\ge(\eta-\epsilon)/n^d\) for all sufficiently large
\(j<n\), handling the finitely many remaining weights by their
strictly positive gauge values. These radii tend to zero, and
slow variation yields the exact asymptotic cost. Both
comparisons hold for every subset, including outerized covers,
so \(\mathcal P^h=\eta\,\mathcal P_{\mathrm{dep}}\).
Changing between Euclidean and maximum norms requires only
fixed dilations of diameters and, for disjoint centered balls,
shrinking the new radii by a fixed comparison factor.
Slow variation makes each resulting comparison exact in the
limit.

## 3. Almost every rectangle sees both synchronized extrema

Bounded type yields constants \(0<c_i\le C_i<\infty\) with
\(c_i/n\le |I|\le C_i/n\) for all axis-\(i\) gaps \(I\) at
depth \(n\). For \(q\le n<Q\) consecutive convergent
denominators, the minimum spacing bound is \(1/(q+Q)\);
the first \(q\) orbit points are displacements of the
\(1/q\) mesh by less than \(1/Q\), so the maximum gap
is at most \(1/q+2/Q\). The uniform bound on \(Q/q\)
gives the claim.

Write \(F_n(t)=n^d\prod_i |I_i(n,t_i)|\) for the product of
normalized gaps containing an angular point \(t\), off the
two-sided cut orbits. Translating just coordinate \(i\) by
\(\alpha_i\) changes its level-\(n\) length to the original
level-\((n-1)\) length, eventually: the displaced gap avoids
the one added cut at zero. Other coordinates keep their
level-\(n\) lengths. By monotonicity of the successive gaps,
\[
 F_n(t)\le F_n(t+\alpha_i e_i)
                \le (n/(n-1))^d F_{n-1}(t)
\]
eventually. Thus both limiting extrema are invariant under
each coordinate rotation. Irrational rotations are ergodic,
so the two functions are almost everywhere constant, by
applying ergodicity in each coordinate (or orthogonality
of Fourier coefficients). No rational independence of the
slopes is needed for this product action.

To find the upper value choose depths where
\(n^d\prod_i L_i(n)\to D\). Fix small \(\delta>0\),
\(v=\lfloor\delta n\rfloor\). On axis \(i\), take a largest
gap and translate it by \(-j\alpha_i\) for \(0\le j<v\).
These arcs lie inside angular gaps at level \(n-v\), since
translating any cut back would give a cut of level \(n\).
Their start spacings are at least \(c_i/v>C_i/n\) for
all small enough fixed \(\delta\), so they are disjoint.
The product of their unions has mass
\(v^d\prod_i L_i(n)\ge(v/n)^d\), bounded away from zero
along the subsequence. At depth \(n-v\) all points
in this product see normalized mass at least
\((n-v)^d\prod_i L_i(n)\).
The limsup of these products has positive measure, without
requiring independence across depths. Thus the almost-everywhere
constant is at least \((1-\delta)^d D\). Let \(\delta\downarrow0\).
The reverse bound follows directly from (2).

For the lower value use depths realizing the liminf of the
smallest product, and on each axis translate a smallest
gap by \(+j\alpha_i\), \(0\le j<v\). The start spacings are
at least \(S_i(n)\) because these differences already
occur among the \(n\) cuts. The open translated arcs are
disjoint. Both endpoints are cuts at level \(n+v\); its
cells within the arcs may split but have lengths at most
\(S_i(n)\). The product of the unions has mass at least
\((v/n)^d\prod_i c_i\), again bounded away from zero.
The same positive-measure limsup and coordinate ergodicity
give the lower density at most \((1+\delta)^d s\). The
opposite inequality follows from (2); let \(\delta\downarrow0\).

## 4. From densities to the full Borel measures

For the Hausdorff lower bound, a set of \(d_0\)-diameter
\(1/m\) is contained in one depth-\(m\) cylinder, so has outer mass
at most \((D+\epsilon)/m^d\) at all sufficiently large \(m\).
Taking arbitrary covers gives
\(\mathcal H^d_{d_0}(E)\ge\nu(E)/(D+\epsilon)\).
A \(\nu\)-null subset has zero Hausdorff measure: cover it
inside an open set \(U\) by the maximal cylinders of
depth at least \(N\) contained in \(U\). They are disjoint
and their \(d_0\)-diameter costs are at most their masses
divided by \(\prod c_i\). Let \(\nu(U)\downarrow0\) and
\(N\to\infty\). On the remaining typical points there
are arbitrarily fine cylinders with \(n^d\nu(C_n)>D-\epsilon\).
Choose the inclusion-maximal cylinders among these
contained in an open \(U\supseteq E\) at depth at least
\(N\). They cover the typical part, are disjoint, and
their total cost is at most \(\nu(U)/(D-\epsilon)\).
Outer regularity and the zero measure of the exceptional
set yield the upper bound. This proves the first equality
of (3) using §2.

For packing, every sufficiently fine depth-\(n\) cylinder
has \(n^d\nu(C_n)\ge s-\epsilon\). The depth premeasure of a
clopen cylinder is thus at most its mass divided by
\(s-\epsilon\): from some cutoff onward every cylinder
meeting it lies inside it. Any open \(U\subseteq K\)
decomposes into countably many disjoint maximal
cylinders. Covering by these gives the upper bound
\(\mathcal P_{\mathrm{dep}}(E)\le\nu(E)/(s-\epsilon)\)
by outer regularity. For the lower bound, even for an
arbitrary subset \(A\), discard the Borel \(\nu\)-null
atypical set. The remaining points have arbitrarily fine
cylinders with \(n^d\nu(C_n)<s+\epsilon\). At each cutoff
choose a maximal disjoint cover by such cylinders
meeting those points. The sum of costs is at least
\(\nu^*(A)/(s+\epsilon)\), where \(\nu^*\) is the outer
mass. The same bound survives taking countable-cover
outerization. Let \(\epsilon\to0\) and apply §2. These
arguments use only common depths and independent angular
coordinates, not a factorization of either outer measure.

## 5. Quadratic log clocks and endpoints

For an eventually periodic continued fraction choose a
period \(l\) and let \(\lambda>1\) be the Perron multiplier
of the associated period recurrence for denominators.
For each residue \(r\bmod l\),
\[
 q_{nl+r}=C_r\lambda^n+O(\lambda^{-n}),\qquad
 \varepsilon_{nl+r}=E_r\lambda^{-n}\quad(n\text{ large}),      \tag{5}
\]
where \(\varepsilon_k=|q_k\alpha-p_k|\) and \(C_r,E_r>0\).
This follows by diagonalizing the two-by-two period
matrix of determinant \(\pm1\): consecutive denominators
grow with the unstable root, while the signed errors
obey the same recurrence and tend to zero, so have no
unstable part. The possible alternating sign of the
stable root disappears in absolute values. Constants
for indices just before a period are interpreted by
shifting powers of \(\lambda\). The multiplier is a unit
in \(\mathbb Q(\alpha)\): the Möbius product over a period
fixes the periodic complete quotient \(\beta\) and has
positive eigenvector \((\beta,1)\), with eigenvalue in
\(\mathbb Q(\beta)=\mathbb Q(\alpha)\). Its factors are the
symmetric one-step continued-fraction matrices, so reversing
their order gives the transposed denominator monodromy with
the same eigenvalues.

For min gaps, \(S(n)=\varepsilon_k\) for
\(q_k<n\le q_{k+1}\). For max gaps, the Slater three-gap
formula [Sl] yields the length
\(\varepsilon_{k-1}-j\varepsilon_k\) on the integer block
\[
 (j+1)q_k+q_{k-1}\le n<(j+2)q_k+q_{k-1},
                  \qquad 0\le j<a_{k+1}.                    \tag{6}
\]
Here \(n\) counts all cuts including zero. At the right
endpoint the old longest gap is exhausted; the new block
begins at its endpoint, including the next convergent
block after the last \(j\). To see the left endpoint
explicitly in the usual formula with cut count \(n-1\),
use the immediately preceding block with remainder
\(q_k-1\); its longest length has multiplicity zero,
so the maximum is the larger of the two remaining
lengths, exactly the first length in (6). The same
calculation across a convergent transition uses
\(\varepsilon_{k-1}=a_{k+1}\varepsilon_k+\varepsilon_{k+1}\).

Replace each block threshold \(q_k+1\) for min gaps
or \((j+1)q_k+q_{k-1}\) for max gaps by its leading
term from (5). Keep the exact block lengths, again
from (5), and write \(G_-(x),G_+(x)\) for the resulting
decreasing step functions of positive real depth \(x\)
(say for all sufficiently large \(x\)). Then
\[
       f_\pm(t)=e^tG_\pm(e^t)
\]
are periodic in log-depth with period \(\ell=\log\lambda\).
Each is an exponential increase on finitely many
phases, with jumps at their endpoints. The exact
thresholds have vanishing relative error. For every
fixed \(\delta>0\), for all sufficiently large integer
\(n\) and either choice of sign, the corresponding
actual length \(\ell_\pm(n)\in\{S(n),L(n)\}\) satisfies
\[
     G_\pm(ne^{\delta})\le\ell_\pm(n)\le G_\pm(ne^{-\delta}).
                                                                    \tag{7}
\]
Indeed each actual threshold lies within a factor
\(e^{\pm\delta}\) of its ideal threshold, and both
sequences use the same successive lengths. This
comparison, rather than substituting pointwise
at a discontinuity, handles simultaneous switches.

For the product, the ideal phase vector lies in the
closure \(H\) of the flow \(t\mapsto(t\bmod\ell_i)_i\)
on \(\prod_i\mathbb R/\ell_i\mathbb Z\).
The two extrema in (2) are respectively the
supremum of \(\prod_i f_{i,+}\) and infimum of
\(\prod_i f_{i,-}\) on the points of \(H\) where
all relevant phases are continuous. By (7),
taking products at the two displaced log times
squeezes every upper or lower envelope within
factors \(e^{\pm d\delta}\). The right-continuous
ideal thresholds take their limiting values from
positive flow shifts even when several switch at
once, so bounds on the continuity points also
bound these values. Conversely any point of \(H\)
of joint continuity is approached by arbitrarily
large flow times, by recurrence of a linear
flow on a compact torus. Replacing those times by
the logs of nearest positive integers to their
exponentials has vanishing error, and continuity
and (7) then realize the associated value.
Finally take \(\delta\downarrow0\).

For two axes the closure is the entire torus if
\(\ell_1/\ell_2\notin\mathbb Q\). In distinct quadratic
fields their positive multipliers are units in those
fields. A rational log ratio would make positive
powers equal, an algebraic unit in their intersection
\(\mathbb Q\), hence 1, impossible. Independent
choice of continuity phases therefore gives products
of the one-axis extrema, proving the factorization
statement. If both fields coincide, both multipliers
are powers of one real quadratic unit, so the phase
flow has a finite period. One then takes the left or
right limiting values on the finitely many intervals
of the merged period, all given by (5)--(6). In each phase
interval the normalized product is increasing and its endpoint
value is an algebraic threshold depth raised to the \(d\)-th
power times the product of its block lengths. Thus the finite
period formula, or the product of single-axis extrema in the
distinct-field case, gives algebraic angular constants for
any pair. No bound on the cost of the finite-period enumeration
is asserted. For \(d\ge3\) the general criterion is the subgroup
generated by the frequency vector
\((1/\log\lambda_i)_i\); independence of the *logs*
does not justify independence of their reciprocals.

## 6. Golden-tail sharp synchronization

For an eventually all-one tail the multiplier is
\(\varphi\), and \(\varepsilon_{k+1}=\varepsilon_k/\varphi\)
eventually. The determinant identity gives
\(q_k\varepsilon_k\to1/\sqrt5\).
Away from thresholds, putting \(y=n/q_k\) in the
ideal interval \(1<y<\varphi\) makes
\(f_-(\log n)=y/\sqrt5\) and
\(f_+(\log n)=y\varphi^2/\sqrt5\).
Indeed for \(q_k<n<q_{k+1}\), the min is
\(\varepsilon_k\), and (6) starts its current max block
at \(q_k=q_{k-1}+q_{k-2}\) with length
\(\varepsilon_{k-2}=\varphi^2\varepsilon_k\).
The same limiting expressions apply at appropriate
one-sided endpoints by §5.

Thus let \(\ell=\log\varphi\) and let
\(A(t)\) be the sum of the \(d\) phases in \([0,\ell)\)
with their respective rotations of the logarithmic
origin (so their factors \(y\) are \(e^{\text{phase}}\)).
On the common period the sum \(A(t)\) has slope \(d\)
between its \(d\) reset times counted with multiplicity;
it loses \(\ell\) at each individual reset. Its
average is \(d\ell/2\). If \(g_j\ge0\) are the \(d\)
successive gaps between resets including zero gaps,
their sum is \(\ell\). On each positive gap the
average of \(A\) is at most its period supremum
minus \(dg_j/2\), and at least its period infimum
plus that quantity. Consequently
\[
 \sup A \ge \frac{d\ell}{2}
              +\frac{d}{2\ell}\sum_j g_j^2
           \ge \frac{(d+1)\ell}{2},
 \qquad
 \inf A \le \frac{d\ell}{2}
              -\frac{d}{2\ell}\sum_j g_j^2
           \le \frac{(d-1)\ell}{2}.                           \tag{8}
\]
Either extremal equality requires all gaps equal by
Cauchy--Schwarz. Conversely evenly spaced resets give
both equalities, since the increase and drop over
each such gap are both \(\ell\). These are exact
extrema in joint phase, not limits taken in
separate coordinates. When all clocks instead
align, the supremum is \(d\ell\) and infimum zero.
The ratios of product-space measures to products
of one-axis measures are, from (3) and the
one-axis values, respectively
\(\exp(d\ell-\sup A)\) and \(\exp(-\inf A)\).
This proves the bounds in (4).

The clock origins are leading constants in the
denominator recurrences, modulo powers of \(\varphi\).
Already \([0;m,\overline1]\), \(m\ge1\), has
ratio to the all-one reference
\(1+(m-1)/\varphi\) in its leading constant:
\(q_k=F_{k+1}+(m-1)F_k\) for this family, with
\(F_0=0,F_1=1\). The scaled constants divided
by \(\varphi^N\) in \([1,\varphi)\) form ever
finer meshes as \(N\to\infty\). Thus independently
chosen slopes have phase origins dense on the
common circle and can approach the evenly
spaced resets. The supremum and infimum of
\(A\) approach their evenly spaced values:
for small changes about distinct resets,
evaluate just before and after each reset,
where the other coordinates' phases vary
continuously. This proves sharpness in (4)
for both ratios at once.

All leading constants for eventual all-one
recurrences lie in \(\mathbb Q(\sqrt5)\), by
the Fibonacci characteristic roots. Exact
equal reset spacing for \(d\ge2\) would require
the ratio of two leading constants, after
multiplication by a power of \(\varphi\), to
equal \(x=\varphi^{1/d}\) in that field.
Such an \(x\) would be an algebraic integer
unit since \(x^d=\varphi\) is a unit (apply
integrality also to \(x^{-1}\)). Its quadratic
conjugate would be \(\pm 1/x\), and its
integer trace would be in \((0,1)\) if that
sign is negative, or in \((2,\sqrt5)\) if
positive, since \(1<x<\varphi\).
Neither is possible. Hence neither sharp
endpoint is attained.

For the explicit pair in §1 the leading ratio
is \(\sqrt5\), equivalent modulo powers of
\(\varphi\) to \(r=\sqrt5/\varphi\in(1,\varphi)\).
With one phase factor \(y\in[1,\varphi)\), the
other equals \(\varphi y/r\) for \(y<r\),
and \(y/r\) for \(y>r\). Their product has
infimum \(\min(r,\varphi/r)=\varphi^2/\sqrt5\)
and supremum
\(\varphi\max(r,\varphi/r)=\varphi^2/\min(r,\varphi/r)\).
Thus both strict ratios in §1 hold, in the
opposite directions for Hausdorff and packing
measures. This is the effect of synchronizing
depth, even though every individual slope in
this example has the same one-axis constants.
