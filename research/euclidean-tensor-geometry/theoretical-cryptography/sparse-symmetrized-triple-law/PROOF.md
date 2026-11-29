# Sharp TV and Wasserstein inversion of sparse symmetrized triple differences

Three independent samples give a useful inverse problem even when every
position is unknown and some masses are arbitrarily small. On a
torsion-free abelian group, the oriented pair of differences has a
uniform Lipschitz inverse in total variation, modulo translations, on
probabilities with bounded atom count. Discarding the simultaneous
sign gives a square-root inverse, modulo translations and inversion.
The sharper bound depends on distance to inversion symmetry. Neither
the constants nor that dependence can in general be omitted. On the
real line the unoriented observation is exactly the ordinary labeled
three-point distance-matrix law. For exact rational tables we also
obtain polynomial-bit recognition and reconstruction, including an
arithmetic characterization of the possible loss of rationality.
Section 7 proves equally sharp Wasserstein bounds under continuous
site motion, using one registration coherent across a hierarchy of
exact local equality patterns.

## 1. Observations and theorem

Let \(G\) be a torsion-free abelian group, written additively. The
statements about finitely supported probabilities require no topology.
For arbitrary probability measures, take \(G\) to be a standard
Borel group, with measurable addition and inversion; \(\mathbb R^d\)
with its Borel sets and any countable discrete \(G\) are examples.
Let \(\tau_t\) denote pushforward by \(x\mapsto x+t\) and \(I\)
pushforward by \(x\mapsto -x\), on either \(G\) or \(G^2\). Write
\[
 B_\mu=\mathcal L(X_2-X_1,X_3-X_1),\qquad
 S_\mu=(B_\mu+IB_\mu)/2,\qquad X_i\overset{\mathrm{iid}}{\sim}\mu .
\]
Here \(S_\mu\) is the observation without a choice of sign. For
probability measures use \(d_{\rm TV}(\mu,\nu)=\sup_A|\mu(A)-\nu(A)|\);
for signed measures \(\|\cdot\|\) is the total-variation norm, so
\(\|\mu-\nu\|=2d_{\rm TV}(\mu,\nu)\). Define
\[
 d_+(\mu,\nu)=\inf_t d_{\rm TV}(\mu,\tau_t\nu),\qquad
 d_\pm(\mu,\nu)=\min\{d_+(\mu,\nu),d_+(\mu,I\nu)\},\qquad
 a(\mu)=d_+(\mu,I\mu).
\]
Thus \(a\) measures asymmetry up to translation, not asymmetry about a
fixed origin.

**Theorem.** For each \(N\ge1\) there is \(C_N<\infty\) depending only
on \(N\). For every \(\mu\) on at most \(N\) points and every comparator
\(\nu\) as above,
\[
 \tag{1} d_+(\mu,\nu)\le C_N d_{\rm TV}(B_\mu,B_\nu).
\]
Writing \(d=d_\pm(\mu,\nu)\) and
\(\epsilon=d_{\rm TV}(S_\mu,S_\nu)\), one has
\[
 \tag{2} d\,\max\{d,a(\mu),a(\nu)\}\le C_N\epsilon .
\]
Forward bounds in (1) and in the unstratified comparison \(d\mapsto
\epsilon\) are \(3d_+\) and \(3d\), respectively. In particular (2)
gives a uniform \(O_N(\sqrt\epsilon)\) inverse, and a linear inverse
with constant \(C_N/a(\mu)\) whenever the target is asymmetric.
The square-root exponent is sharp for \(N\ge2\), and the blow-up of
the linear constant as \(a\) vanishes is also sharp. The constants
in general depend on \(N\), even for oriented data on \(\mathbb Z\).
No spatial minimum separation, diameter bound, lower bound on
positive masses, or cardinality bound on \(\nu\) is assumed.

For the two statements with exact observations, a target of finite
support is determined amongst *all* comparators up to the stated
actions. The exact directed triple correlation for finite sets and
several exact versions for compactly supported functions are classical
[RS, BLW, YI, JK]. The claims here are the uniform strong-norm inverse,
its symmetry-dependent refinement, and the recognition and field
statements below, not the original exact phase result.

**Line interpretation.** On \(\mathbb R\), the three labeled
distances for the anchored differences \(u,v\) are
\((|u|,|v|,|u-v|)\). They determine \((u,v)\) up to simultaneous
negation: choose \(u>0\) if \(u\ne0\), and use the third distance to
choose the sign of \(v\) when \(v\ne0\); if \(u=0\) choose \(v\ge0\).
The choice is Borel, including repeated sites. The distance law
is a pushforward of \(S_\mu\); conversely the latter is obtained from
the distance law by splitting equally between the two signs, or by
putting all mass at \((0,0)\) for the singleton. Both operations
contract TV, so they preserve TV between observations. In several
dimensions our data remain simultaneous-sign differences, **not**
ordinary Euclidean distance matrices modulo all orthogonal maps.

## 2. Directed inversion, including a uniform linearization

In finite-support algebra write \(P=\sum_x\mu(x)[x]\), with
\([x][y]=[x+y]\). Use two copies \(U,V\) of the variables for \(G^2\).
For example \(P(UV)=\sum_x\mu(x)[(x,x)]\). The anchored-difference
law and its first marginal are
\[
 \tag{3} B_P(U,V)=P(U)P(V)P((UV)^{-1}),\qquad
 H_P(U)=P(U)P(U^{-1}).
\]
The involution \(I\) on the algebra sends every exponent to its
negative. Each finitely generated subgroup of \(G\) is free abelian
of finite rank. A lexicographic order after choosing a basis is a
translation-invariant total order. We may use any such order
containing the finitely many points at hand; there is no need to
choose one globally.

For a nonnegative mass-one \(P\), the largest first coordinate of
a nonzero term of \(B_P\) is
\(g=\max\operatorname{supp}P-\min\operatorname{supp}P\).
The ordered pair attaining this difference is unique, including the
one-atom case. At first coordinate \(g\), the second-coordinate
measure is
\(\mu(x_{\min})\mu(x_{\max})\tau_{-x_{\min}}\mu\).
Its normalization recovers a translate of \(\mu\). In particular an
oriented exact fibre on finite supports is one translation orbit.
This is the positive-weight version of the diameter slice for finite
sets [RS].

That slice alone is not a uniform inverse estimate: the endpoint
masses can tend to zero. We instead linearize the entire law.
Let \(P\) be any finite probability, and let \(W\) be any finite
set containing its support. The derivative \(L_P\) of \(P\mapsto B_P\)
is injective on real signed perturbations \(J\) supported on \(W\),
**even if \(P\) vanishes at some of the points of \(W\)**.
To see this, place all the exponents in a free abelian subgroup and
use Laurent polynomial variables. If \(L_PJ=0\), divide the product
rule by the nonzero product (3), and put \(F=J/P\) as a rational
function. Then
\[
 F(U)+F(V)+F((UV)^{-1})=0 .
\]
The value at identity is well defined since \(P(1)=1\). First both
arguments equal identity give \(F(1)=0\); next \(V=1\) gives inversion
oddness. Consequently \(F(UV)=F(U)+F(V)\). Differentiate in \(V_j\)
at identity to get \(U_j\partial_j F(U)=c_j\) for a constant \(c_j\).
The derivative of a rational function written as a formal Laurent
series in \(U_j\) over the field in the other variables has
zero coefficient at \(U_j^{-1}\). Thus \(c_j=0\). In characteristic
zero all partials zero imply \(F\) constant, and its value at identity
gives \(F=0\). In rank zero the initial identity already suffices.

We give the uniformization explicitly. For two lists
\(x_1,\ldots,x_k\) and \(y_1,\ldots,y_l\), with \(k,l\le M\), record
the equality pattern of the following finite list:
zero, all within-list differences, and all cross differences
\(x_i-y_j\). Each within-list support has distinct slots. The pattern
determines which ordered triples collide into the same observed pair
of differences, even across the two lists. It also determines all
possible matches between slots under any translation (a translation
not named by a cross difference has no match). Consequently both the
oriented observation error and \(d_+\), as functions of nonnegative
slot weights, depend only on this pattern. There are only finitely
many patterns for \(k,l\le M\). Each realizable one can be represented
by integer locations on a line: choose a free abelian subgroup
containing the slots and an integer linear map to \(\mathbb Z\)
avoiding the finitely many forbidden equalities. Equivalently use
the linear equations for the prescribed equalities, and avoid the
finitely many proper hyperplanes for the inequalities. No bound
on the original positions enters.

Fix one representative. If a linear inverse bound failed on its two
closed probability simplices, there would be a sequence with
\(d_+>0\) and \(d_{\rm TV}(B_P,B_Q)/d_+\to0\). Taking a subsequence
gives limits \(P_*,Q_*\) and equality of their triple laws. By the
diameter slice, translate \(Q_*\) to \(P_*\) with a fixed shift \(t_*\).
Use this same shift on the whole sequence of \(Q\)'s, put their
supports and \(P\)'s into the fixed union \(W\), and denote the
shifted probabilities by \(\widetilde Q\). The injective derivative
on \(W\) has a positive minimum \(b_*\) on the unit sphere of signed
vectors in \(\ell^1(W)\). Polynomial differentiability (or the
integrated derivative along the straight segment) gives
\[
 \|B_P-B_{\widetilde Q}\|\ \ge\
  (b_*-o(1))\,\|P-\widetilde Q\|.
\]
The \(o(1)\) multiplies the difference norm, since the whole segment
tends to \(P_*\). Translation leaves the law unchanged and
\(\|P-\widetilde Q\|\ge2d_+\), a contradiction. Taking the maximum
over the finite collection gives a constant depending only on \(M\).
This proof yields (1) for two at-most-\(M\) probabilities; it uses
neither a nonvanishing endpoint mass nor a common support for the
original pair.

## 3. Sign erasure and the joint asymmetry bound

We will need a dimension-free statement on sparse convolution.
For every \(L\) there is \(b_L>0\) such that, for any torsion-free
abelian group and real signed \(F_1,F_2\) with at most \(L\) terms
each,
\[
 \tag{4} \|F_1 F_2\|\ge b_L\|F_1\|\,\|F_2\|.
\]
The zero cases are immediate. Normalize each coefficient vector to
have \(\ell^1\) norm one. Record the equality pattern of the finitely
many pair sums between the two supports. This determines multiplication
on the two coefficient lists; there are finitely many patterns.
For each realizable pattern choose a representative in its finitely
generated torsion-free subgroup. A product of two nonzero finite
polynomials there cannot vanish: in a translation-invariant total
order the sum of the greatest live exponents occurs only once.
Hence the product norm has a strictly positive minimum on the
product of the two compact unit spheres, permitting zero
coefficients in individual slots. This proves (4). A constant
computable as a function of \(L\) would also follow by enumerating
the equality patterns, testing linear realization over the
rationals, and using real-algebraic decision on the normalized
real coefficient vectors. No efficiency in \(L\) is asserted.

Let \(D_P=(B_P-IB_P)/2\) be the discarded odd part. The oriented
marginal \(H_P\) in (3) is already inversion symmetric, so it is
the first marginal of \(S_P\). In the commutative group algebra,
\[
 \tag{5} D_P^2
 = S_P^2-H_P(U)H_P(V)H_P(UV).
\]
Suppose first that both \(P,Q\) have at most \(M\) atoms, and write
\(\epsilon=d_{\rm TV}(S_P,S_Q)\). All unsigned laws in (5) are
probabilities. By submultiplicativity of \(\ell^1\) convolution and
contraction of the marginal, the difference of the right sides is
at most \(10\epsilon\) in signed norm: \(4\epsilon\) for the first
product and \(6\epsilon\) for the second. Factor \(D_P^2-D_Q^2\)
and use (4), here with at most \(4M^3\) terms per factor. With
\[
 s=\min\{\|D_P-D_Q\|,\|D_P+D_Q\|\},\qquad
 l=\max\{\|D_P-D_Q\|,\|D_P+D_Q\|\},
\]
we have \(sl\le C_M\epsilon\). Also \(0\le s\le l\le2\), and \(l\)
dominates both \(\|D_P\|\) and \(\|D_Q\|\) by the triangle inequality.
Either \(B_Q\) or \(IB_Q\) is within \(2\epsilon+s\) of \(B_P\).
The oriented inverse just proved gives
\[
 d_\pm(P,Q)\le C_M(2\epsilon+s),\qquad
 a(P)\le C_M\|D_P\|,\qquad a(Q)\le C_M\|D_Q\|.
\]
Thus the left side of (2) is bounded by a constant times
\((\epsilon+s)(\epsilon+l)\), which is \(O_M(\epsilon)\) because
\(sl\le C_M\epsilon\), \(s,l\le2\), and \(\epsilon\le1\). This proves
the joint bound on finite supports and identifies why division by a
small asymmetry is unnecessary. The algebraic sign recovery in (5) is the counterpart of classical
real-bispectrum phase recovery [G, Sh]; the product estimate is
what gives a uniform strong-norm statement.

## 4. No sparsity hypothesis on the comparator

This step applies to the oriented and the unoriented observation.
Let \(E=\operatorname{supp}P-\operatorname{supp}P\). It has at most
\(N(N-1)+1\) elements. If \(\epsilon\) is the corresponding observation
TV error, marginal contraction gives \(H_Q(E)\ge1-\epsilon\). By
Fubini,
\[
 H_Q(E)=\int Q(y+E)\,dQ(y).
\]
There is a \(y\) with \(Q(y+E)\ge1-\epsilon\): if every value in a
full-measure set were strictly smaller, the integral would be
strictly smaller. If \(\epsilon<1\), condition \(Q\) on this finite
set to obtain \(Q'\), with \(d_{\rm TV}(Q,Q')\le\epsilon\).
For either triple law the change is at most \(3\epsilon\) by the
product TV bound. Apply the finite versions to \(P,Q'\) with
\(M=\max\{N,N(N-1)+1\}\) and error at most \(4\epsilon\).
The function \(d_+\) or \(d_\pm\), with the first argument fixed, is
1-Lipschitz in the second TV argument, and \(a\) is 2-Lipschitz in
TV. Since all these distances are at most one, replacing \(Q'\)
by \(Q\) in the claimed bounds costs \(O(\epsilon)\), including
in the product in (2). At \(\epsilon=1\) the assertion is trivial
after increasing the constant. This proves the theorem and all
forward bounds by the product TV inequality. At zero error both laws
are finite by the same reduction, and a zero infimum is an attained
zero distance: a shift with any overlap is drawn from the finite list
of cross differences.

## 5. Sharpness and the necessary dependence on atom count

The joint form (2) is sharp already on two fixed sites. Put
\(\mu_t=(\tfrac12+t)\delta_0+(\tfrac12-t)\delta_1\) for
\(0\le t\le1/16\). The best dihedral matching for \(\mu_t,\mu_u\)
is the identity when \(t,u\ge0\): the full-support reflection
has discrepancy \(t+u\), and a partial matching has TV at least
\(7/16\). Thus \(d_\pm=|t-u|\) and \(a(\mu_t)=2t\).
The symmetrized law is an even polynomial of degree at most
three, so it has form \(S_{\mu_t}=S_{\mu_0}+t^2K\);
\(K\ne0\) because its first marginal changes (the mass at the
nonzero first difference is \(\tfrac14-t^2\)). Hence
\(d_{\rm TV}(S_{\mu_t},S_{\mu_u})=c\,|t-u|(t+u)\) with \(c>0\).
Taking \(u=0\) proves optimal exponent \(1/2\).
Taking \(0<|t-u|\ll t\) and \(t\downarrow0\) proves the necessary
order \(1/a(\mu_t)\) of the linear inverse constant. This does
not assert all small perturbations around every symmetric target
have quadratic loss.

Two samples do not universally suffice even on three sites.
Convolve two positive Bernoulli measures on \(\{0,1\}\) with
parameters \(1/3,1/4\), then flip just the second parameter
to \(3/4\). Each autocorrelation of the factors is unchanged,
so the two positive laws on \(\{0,1,2\}\) have identical pair
distance distributions. Their ordered weights are
\((1/2,5/12,1/12)\) and \((1/6,7/12,1/4)\), neither equal
nor reversed. This uses the classical homometric \(A+B\) versus
\(A-B\) operation, not a new pair ambiguity.

For lack of a constant independent of atom count, on the
four-element cyclic group take the strictly positive vectors
\[
 p=(3/8,1/4,1/8,1/4),\qquad
 q=(13/40,7/20,7/40,3/20).
\]
Both nonconstant Fourier supports are exactly the odd residues,
and their Fourier magnitudes coincide. In a zero-sum triple
of these live Fourier indices and zero, either all are zero
or exactly two are opposite odd residues. Hence the oriented
cyclic triple laws are identical by (3) and finite Fourier
inversion. But the vectors are not dihedral-equivalent, as
their coordinate multisets differ.

For \(M\ge1\), lift the vectors to \(\mathbb Z\) by giving
\(4i+r\) weight \(p_r/M\) or \(q_r/M\), for \(0\le i<M\),
\(0\le r<4\). A real translation with nonempty overlap on the
integer supports must be integral, and similarly for a reflected
one. For a fixed such match each residue has at most \(M\)
overlap sites. The total sum of pointwise minima is thus at most
\(\sum_r\min(p_r,q_{\pm r+b})\). So \(d_\pm\) stays bounded
away from zero over all \(M\).

For three sampled sites, denote independent coarse block indices
by \(i_1,i_2,i_3\) and their residue labels by \(r_1,r_2,r_3\).
In each coordinate of the difference pair take its residue in
\(\{0,1,2,3\}\) and the quotient upon division by \(4\).
Conditionally on the residue labels, the quotient pair has the
law of \((i_2-i_1,i_3-i_1)\) shifted by a carry pair in
\(\{-1,0\}^2\). Its TV distance from the unshifted coarse pair
is at most \(2/M\): translate \(i_2,i_3\) individually, using
the TV of a uniform interval and a unit translate, then apply
contraction for differences. The residue-pair law is the same
for both lifts, by the cyclic exact collision. Both oriented
lifted laws are therefore within \(2/M\) of the same law
obtained by attaching the unshifted coarse pair independently
of the residues. In particular their oriented error is
\(O(1/M)\), even though \(d_\pm\), hence also \(d_+\), is bounded
below. This shows \(C_{4M}\gg M\) along these sizes in both
the oriented and unoriented inequalities; no upper order in
\(N\) is claimed.

## 6. Exact rational tables, recognition, and field of reconstruction

An input here is a sparse rational probability table on
\(\mathbb Z^d\times\mathbb Z^d\) representing \(S\), with signed
coordinates in binary and variable \(d\). One may equivalently
give a rational law on simultaneous-sign orbits and split
each orbit as in Section 1. For the line, a rational distance
table has this form after deleting zero entries, validating
the line triples, lifting their signs and clearing the common
coordinate denominator. Each positive row must be a valid line
triple with the original ordering of the coordinate labels.
Clearing denominators of rational coordinates has bit length
at most their total encoded bit length.

**Exact algorithm.** In deterministic bit time polynomial in
the sparse input length, either reject if the table is not the
unoriented triple law of any probability, or give a complete
reconstruction up to translation and inversion. The output
locations can be taken in the input lattice and all weights are
in one real quadratic extension of \(\mathbb Q\) at most.
The claim includes inputs with no representation, unknown
atom count, and genuinely irrational weights. This is an exact
algorithm on exact rational tables, not a noisy reconstruction
algorithm.

Check nonnegativity, total mass one and invariance under simultaneous
sign. Form the first marginal \(H\) and
\(T=S^2-H(U)H(V)H(UV)\) in the Laurent algebra. On a valid input
with \(m=|\operatorname{supp}H|\), a representing law has at most
\(m\) atoms: the averaging argument of Section 4, here with
pair mass one on the finite \(\operatorname{supp}H\), puts
all its mass in one of its translates. All differences between
occupied atoms then belong to \(\operatorname{supp}H\). This also
justifies recognition of a real-space law from a lattice table:
no translate class outside the lattice is missed. A genuine
\(D\) has at most \(2m^3\) live terms and satisfies \(T=D^2\).

If \(T=0\), the only root is zero. Otherwise take the greatest
exponent \(e\) of \(T\) in lexicographic order, and its positive
leading coefficient \(c\); reject if \(c\le0\) or any coordinate
of \(e\) is odd. A real root must start with either sign of
\(\sqrt c[\,e/2\,]\). Put \(R=T/c\); compute the prospective
root of \(R\) with leading coefficient one by repeated residual
correction, beginning with \([e/2]\). If the known partial root
is \(A\), form the exact difference \(R-A^2\). If it is zero,
stop. Otherwise for its leading term \(u[h]\), append
\((u/2)[h-e/2]\); reject if the new exponent is not strictly
below the preceding exponent or if the count would exceed \(2m^3\). A true root with this leading coefficient has this
expansion because in \(2A(R^{1/2}-A)+(R^{1/2}-A)^2\) the first
missing exponent gives the unique largest term via the leading
term of \(A\); its square has strictly smaller exponent.
Thus all its coefficients are rational and forced, even
though the original root of \(T\) can be irrational.
Finally the reconstructed square is checked exactly.

Here are polynomial bit bounds, including for rejections.
For a rational Laurent polynomial \(F\), let \(\mathrm{den}(F)\)
be the least positive common denominator. Then
\(\mathrm{den}(F^2)=\mathrm{den}(F)^2\). Indeed, if \(bF=A\)
with \(b=\mathrm{den}(F)\), then at any prime dividing \(b\)
some coefficient of \(A\) is a unit. Reduction modulo that
prime leaves \(A^2\ne0\) in a Laurent integral domain. This
prohibits cancellation at every such prime. For a true
rational root \(F^2=R\), each coefficient also satisfies
\[
 |F_j|^2 \le \sum_i |F_i|^2
     =\int_{(\mathbb S^1)^{2d}} |F|^2
     =\int_{(\mathbb S^1)^{2d}} |R|
     \le\|R\|_1 .
\]
Set \(b_R=\mathrm{den}(R)\) and \(M_R=\max(1,\|R\|_1)\).
At each step one can reject if a reduced denominator exceeds
\(b_R\) or the magnitude exceeds \(M_R\). No genuine root is
discarded. Input and \(R\) have polynomially many terms and
polynomial coefficient bit length, since the products just used
have fixed arity. The bounds for allowed coefficients give
polynomial bit length before each next residual computation;
that computation has polynomially many rational operations
and one multiplication layer. Exponent operations are sums
and differences of two vectors, so their bit length grows
at most linearly in the polynomially bounded number of steps.
This proves the bit bound. Bounded-sparsity perfect-power
extraction itself is known [GR]; the cap used here is certified
by a marginal of the observation, not by a general assertion
that sparse squares have sparse roots.

From \(D=\sqrt c F\) form \(B=S+D\). For \(T=0\) use \(B=S\).
If \(T\ne0\) check \(ID=-D\); both signs of a genuine \(D\)
just give reflections. Require \(B\) nonnegative of mass one,
take its greatest first-coordinate slice and normalize it to a
probability, and check its exact oriented law is \(B\) and
its exact unoriented law is \(S\). Then return that measure.
A valid input always passes, by (3), (5), the exact root
calculation and the diameter slice. Acceptance gives an
actual positive law; all other realizations give the same
translation/inversion class by (2). All remaining calculations
are fixed-arity sparse products, sparse summations, and exact
arithmetic and sign tests in \(\mathbb Q(\sqrt c)\). For
\(c\) a rational square use \(\mathbb Q\); otherwise ordered
sign tests reduce to comparing the rational squares and
knowing the signs of the two summands. Every multiplication
and division in this last stage involves polynomial-length
rational words and the total denominator bit length of any
sum is bounded by the sum of the individual bit lengths.
The spanning dimension and exponents are not treated as
unary. One may also reject precisely the truly irrational
outputs if a rational-weight realization is requested.

**Arithmetic interpretation.** For an exact rational \(S\),
a normalized arithmetic realization (least occupied site
zero in the chosen order) has rational weights, or the
nontrivial real quadratic conjugation maps it to its reflection
about half its greatest occupied site. Indeed if \(c\) is
nonsquare then conjugation fixes \(S\) and \(F\) and negates
\(\sqrt c\), hence takes \(B\) to \(IB\). The oriented
normalizing slice has the same first-coordinate index \(g\):
the first marginal is the same and has largest first
coordinate \(g\). Conjugation commutes with this normalization.
For a normalized law, the normalized reflected law is
\(x\mapsto g-x\); hence the support must be centrally symmetric
and the conjugate weights there are positive. In particular
non-centrally symmetric supports force rational weights.
Conversely a normalized quadratic positive law whose coefficient
conjugation is its reflection has rational \(S\) by (3).
Both field possibilities genuinely occur. For any positive
nonsquare integer \(q\), choose small rational \(t>0\) with
\(t\sqrt q<1/2\) and take the two masses \(1/2\pm t\sqrt q\)
at sites \(0,1\); they are conjugate reflections. There is
no alternative rational-weight realization since orientation
and translation cannot change their multiset.

## 7. Wasserstein stability by coherent registration across scales

Total variation of a table can be large when all its masses are
unchanged and the sites move slightly. Nevertheless, on
\(\mathbb R^d\) both the directed linear inverse and the sharp
sign-erasure inverse hold when both sides use Wasserstein distance.
The proof is not obtained by optimizing one global rounding radius:
the registration at sufficiently fine scale fixes a shift coherent
with all coarser scales.

Use the \(\ell^1\) metric on \(\mathbb R^d\) and on the concatenation
\(\mathbb R^{2d}\) (any fixed Euclidean norm is equivalent). For
\(1\le p<\infty\) let \(d_{+,p},d_{\pm,p},a_p\) have the definitions
in Section 1 but with \(W_p\) replacing \(d_{\rm TV}\). Put
\(e_p^+=W_p(B_\mu,B_\nu)\), \(e_p=W_p(S_\mu,S_\nu)\), and
\(R=\operatorname{diam}(\operatorname{supp}\mu)\).
Then for \(\mu\) with at most \(N\) atoms and any comparator \(\nu\)
of finite \(p\)-th moment,
\[
 \tag{6}
 \begin{split}
 d_{+,p}(\mu,\nu)&\le C_{N,d,p}\,e_p^+ ,\\
 d_{\pm,p}(\mu,\nu)
 \max\{d_{\pm,p}(\mu,\nu),a_p(\mu),a_p(\nu)\}
 &\le C_{N,d,p}\,(R+e_p)e_p .
 \end{split}
\]
Thus the unoriented estimate is \(O_{N,d,p}(\sqrt{R e_p}+e_p)\).
For the endpoint \(p=\infty\), also
\[
 \tag{7}
 d_{+,\infty}(\mu,\nu)\le C_{N,d}\,e_\infty^+,\qquad
 d_{\pm,\infty}(\mu,\nu)\le C_{N,d}\,e_\infty
\]
when the corresponding observation distance is finite.
For the Hilbert norm all assertions hold in any separable real
Hilbert space with constants depending only on the atom bound and
\(p\), not the ambient dimension (also at the endpoint).
The linear bounds are homogeneous of degree one in the units of
location; both sides of the joint bound scale quadratically.
In particular nothing assumes fixed atom positions, a minimum
distance between atoms, or a minimum atom mass. The first line
and (7) have inverse constants independent of diameter.

### 7.1. A finite hierarchy made from the actual joint positions

First both \(P,Q\) have at most \(M\) atoms. Give every atom a
separate slot even when two laws occupy the same site, and let
\(z=(x_1,\ldots,x_k,y_1,\ldots,y_l)\) be the joint list of the vector
locations. The masses stay attached to their slots. Define a fixed
family of formal linear forms on the slot coordinate space.
Start with the list \(\mathcal A\) consisting of zero and every
ordered difference within either list, \(x_i-x_j,y_i-y_j\).
Let \(\mathcal F=\{f-g:f,g\in\mathcal A\}\). These are scalar
forms in \(\mathbb R^{k+l}\) when applied to any coordinate
of \(z\); the family is finite and depends on slot counts only.
It contains both signs of the differences from either list
and their pairwise comparisons. This includes all equations
needed to compare two signed triple outputs, and all equations
needed to compare two input positions after shifting by a
specified cross difference.

For every \(r>0\) and spatial coordinate \(j\), let \(V_r^j\)
be the common kernel of the forms \(\ell\in\mathcal F\) for which
\(\big|\ell(z^j)\big|\le r\). These are nested decreasing linear
subspaces as \(r\) grows. Choose a point \(z_r^j\) in \(V_r^j\)
with
\[
 \tag{8} \|z_r^j-z^j\|_\infty\le C_M r
\]
such that a form in \(\mathcal F\) vanishes at \(z_r^j\) if
and only if it vanishes identically on \(V_r^j\).
For (8), retain independent rows of the active linear system,
take orthogonal projection onto its kernel, and use that only
finitely many independent row matrices can occur. The nonzero
least singular value of each such matrix is a fixed positive
number; rows have residual at most \(r\) on \(z^j\). If
there are no independent rows, the projection is the identity.
Finally perturb within the kernel by at most \(r\) to avoid the
finitely many proper hyperplanes induced there by unforced forms.
If the kernel is zero or all forms vanish identically there,
there are no hyperplanes to avoid. This is the elementary
linear-equations instance of a Hoffman-type error bound [Hf].
The perturbation only ensures that the **combinatorial**
equalities are nested: every equality between the relevant
formal expressions at one radius persists at all larger
radii. It need not keep numerical projected coordinates
constant within a range of radii.

Let \(P_r,Q_r\) be the laws on the moved slots, coalescing their
masses at coincident positions. Observation tables at each radius
use the same product masses on the same formal triple labels;
only their partition into equal observations changes. Those
partitions coarsen with increasing \(r\), both within and
across the two laws, and also within and across signed copies.
For either \(\sigma\in\{+1,-1\}\) write
\[
 E_\sigma(r)=d_{\rm TV}(B_{P_r},B_{\sigma Q_r}),
 \qquad
 \eta(r)=d_{\rm TV}(S_{P_r},S_{Q_r}),
\]
where \(-Q_r=IQ_r\). The functions \(E_\sigma\) are
nonincreasing. All these quantities depend only on the
partitions, not their numerical coordinates, and are constant
between threshold changes. The number of possible changes
is bounded in terms of \(M,d\): they occur only at one of
the finitely many numbers \(|\ell(z^j)|\). For
\(r\ge R_0=2\max(\operatorname{diam}P,\operatorname{diam}Q)\)
all forms are active, both lists collapse to single sites,
and \(E_\sigma(r)=\eta(r)=0\).

If two original observation vectors in the same comparison
are within distance \(r\), each coordinate of their difference
is a form in \(\mathcal F\) with residual at most \(r\).
Their two moved observation vectors are exactly equal. More
formally each original law can be lifted to its finite formal
triple labels by using their conditional masses at a given
observation; for \(S\) include independent equiprobable signs.
A coupling of the two original observations thus induces
a coupling of the moved observations that agrees whenever
the original pair is within distance \(r\). Markov's
inequality now gives
\[
 \tag{9}
 E_+(r)\le (W_p(B_P,B_Q)/r)^p,\qquad
 \eta(r)\le (W_p(S_P,S_Q)/r)^p .
\]
For \(p=\infty\) the corresponding quantities are zero for
\(r\) strictly above the relevant distance. It is important
that projection does not *add* an error of order \(r\) on
the right side of (9): the close pairs agree exactly after the
projection, even in the presence of several overlapping
near equalities.

### 7.2. A single shift across all good radii

For \(p<\infty\) set \(A_\sigma=\sup_{r>0}r^pE_\sigma(r)\).
We show
\[
 \tag{10} d_{+,p}(P,\sigma Q)^p\le C_{M,d,p}\,A_\sigma.
\]
The case \(A_\sigma=0\) follows from exact directed
identification: at all sufficiently small positive radii
the original partitions are unchanged, since the active
rows are just those whose values on \(z\) are already zero.
Here is the proof for \(A_\sigma>0\).

A finite probability with at most \(M\) atoms has TV distance
at least \(1/M\) from any of its nonzero translates in
\(\mathbb R^d\). Indeed, on the coset of \(\mathbb Z t\)
containing an atom of largest mass, the sequence of masses
along this chain is finitely supported. Its difference with
a unit shift has \(\ell^1\) norm at least twice that largest
mass, by telescoping from zero to the peak and back to zero.
Thus there is at most one translation of \(\sigma Q_r\)
within TV strictly less than \(1/(3M)\) of \(P_r\).

Let \(C_M^{\rm TV}\) be the two-finite-list directed inverse
constant from Section 2, and choose
\(0<\gamma<1/(3M C_M^{\rm TV})\).
At \(r_*=(2A_\sigma/\gamma)^{1/p}\) one has
\(E_\sigma(r_*)\le\gamma/2\). The directed TV inverse yields an
attained shift with TV less than \(1/(3M)\). Because there
is positive overlap, it is the cross difference
\(x_i(r_*)-\sigma y_j(r_*)\) for a pair of original slot
indices \(i,j\). Keep *these same two indices* at every
coarser scale: define \(t_r=x_i(r)-\sigma y_j(r)\) for
every \(r\ge r_*\), and define \(t=x_i-\sigma y_j\) on the
original sites. The partition of the first list and the
shifted second list into coincident classes at radius \(r\)
is again coarsening, since for a cross pair the equality
is exactly
\[
 x_a(r)-x_i(r)-\sigma(y_b(r)-y_j(r))=0 ;
\]
it is tested coordinatewise by forms in \(\mathcal F\).
Within-side equalities are tested there as well. Thus the
TV discrepancy \(\delta(r)\) for this specific \(t_r\)
never increases, and stays below \(1/(3M)\). It is the
*optimal* TV discrepancy at each such radius: any better
shift would also be within \(1/(3M)\) and uniqueness would
force it to be the same shift. The directed inverse gives
\[
 \tag{11} \delta(r)\le C_M^{\rm TV}E_\sigma(r)
             \quad(r\ge r_*).
\]

Use those partitions of the original labeled slots to construct
one coupling of \(P\) and \(\tau_t(\sigma Q)\). At \(r_*\)
match as much mass as possible inside each coincidence class,
retaining the two unpaired residual margin lists at their
original labels. Whenever classes merge, continue matching
only previously unpaired mass inside the new classes. At
each layer each class has then only one sign of residual
mass, with magnitude the absolute difference of its original
two total masses: matching has removed equal amounts from
both sides using no slots outside the class. Consequently the
total unmatched mass **on each side** after radius \(r\)
is \(1-\sum_C\min(P(C),Q(C))=\delta(r)\), where \(C\)
runs over that radius's classes in the union of labels.
All classes ultimately merge for the fixed cross-shift, so
this is a full coupling with the original margins. This is
tree mass balancing, as in the standard tree transport
formula [EM], here on a hierarchy of induced equality
classes rather than a preassigned geometry.

By (8) every pair assigned at radius \(r\) has raw
transport distance at most \(C_{M,d}r\), since the pair
and the fixed anchor pair coincide under the projected
shift. At most mass one is assigned at \(r_*\), and at
a later change point \(r_j\) at most \(\delta(r_j^-)\)
is assigned. The left limit refers to the preceding
constant combinatorial range; a jump at \(r_*\) is
counted only in the first term. The \(p\)-th power of
the transport cost is therefore at most
\[
 C_{M,d}^{p}\left(r_*^p+\sum_{r_j>r_*}r_j^p\delta(r_j^-)\right)
 \ \le C_{M,d,p} A_\sigma ,
\]
by (11), the definition of \(A_\sigma\) (taking left limits),
and the uniform bound on the number of radii. This proves (10).
In particular the first line of (6) is immediate from (9)
on two finite lists. A bound on the costs of separately
chosen, possibly inconsistent optimal translations would not
justify this conclusion.

### 7.3. The sign choice over all scales

The proof of Section 3, before applying the directed TV
inverse, already gives
\(E_+(r)E_-(r)\le C_M\eta(r)\): the two signed norm
upper bounds for the directed differences are
\(2\eta(r)+s\) and \(2\eta(r)+l\), with \(sl\le C_M\eta(r)\).
It follows by (9) that \(r^p E_+(r)E_-(r)\le C_M e_p^p\).
Because each of \(E_\pm\) is nonincreasing,
for any \(r\le u<R_0\) one has
\[
 \big(r^p E_+(r)\big)\big(u^p E_-(u)\big)
 \le R_0^p\cdot r^p E_+(r)E_-(r) .
\]
The exchanged ordering is the same with the signs exchanged;
terms at \(u\ge R_0\) vanish. Taking the two independent suprema
gives \(A_+A_-\le C_M R_0^p e_p^p\).
By (10), \(d_{\pm,p}\le C\min(A_+^{1/p},A_-^{1/p})\).
The two asymmetries are each at most
\(d_{+,p}(P,Q)+d_{+,p}(P,IQ)\), by the triangle inequality
for translation-quotient distance and invariance under reflecting
both arguments. This sum is bounded by a constant times
\(\max(A_+^{1/p},A_-^{1/p})\). Thus the second line of
(6) follows on two finite lists, with \(R_0\) in place of
\(R+e_p\). In particular there is no need to decide which sign
is the better one at each successive radius.

For \(p=\infty\), take a radius \(r\) strictly greater than
the corresponding observation error. By (9) the directed TV
error is zero for the oriented comparison. For an unoriented
comparison \(\eta(r)=0\), so (5) with the integral-domain
property forces \(E_\sigma(r)=0\) for some sign. Choose the
exact shift at that radius and any cross pair representing
it. Matching the two entire masses in the coincidence
classes at that one radius gives \(W_\infty\) at most
\(C_{M,d}r\) on the original pair after the raw shift.
Let \(r\) decrease to the observation error to get (7)
on finite lists.

### 7.4. True arbitrary comparator, line law, and sharpness

For the general \(\nu\), let \(E=\operatorname{supp}\mu-
\operatorname{supp}\mu\) and let \(e\) denote either one of
the two corresponding observation distances \(e_p^+,e_p\).
The first-difference marginal of the reference is supported
on \(E\), and that of the comparator is the usual symmetric
pair-difference law, even in the sign-erased comparison.
Any \(W_p\) coupling of those marginals therefore gives
\[
 \int\!\!\int \operatorname{dist}(x-y,E)^p\,d\nu(x)\,d\nu(y)
 \le e^p.
\]
Choose \(y\) with inner integral at most \(e^p\), using
averaging as in Section 4. Push \(\nu\) to the nearest point
of \(y+E\) (resolve ties in a fixed finite order) to obtain
\(\nu'\) with \(W_p(\nu,\nu')\le e\) and at most \(|E|\)
atoms. For \(p=\infty\) use any \(e'>e\), obtaining a
center and snap moving almost surely by at most \(e'\)
by the same argument on the zero mass outside the
\(e'\)-neighborhood of \(E\).

The forward difference law is \(4\)-Lipschitz in \(W_p\):
couple the three original samples independently, use the
bound by \(2\|\Delta x_1\|+\|\Delta x_2\|+\|\Delta x_3\|\)
and Minkowski, and use a common sign after sampling for \(S\).
This includes \(p=\infty\). Hence the finite observed error
against \(\nu'\) is at most \(5e\) (or \(5e'\)). After
separate translations, \(\mu\) and \(\nu'\) have diameters
at most \(R\) and \(2R\). Thus their finite-list \(R_0\)
is at most \(4R\). Their translation-quotient distances
and asymmetries are \(O(R)\), by aligning one occupied
site of each and coupling in bounded sets. Undoing the
snap changes the distances by at most \(e\) and
\(a_p(\nu')\) by at most \(2e\). In the product in
the second line of (6) this adds \(O(R e+e^2)\).
For the linear bounds use just the triangle inequality
and, at \(p=\infty\), let \(e'\downarrow e\).
For \(R=0\) both finite snap targets are point masses,
so the same statements hold directly after undoing the
snap. This proves the theorem with a comparator of
arbitrary support.

For a separable real Hilbert space, the averaging and nearest-point
snap use only the Hilbert norm and remain unchanged. Translate the
two finite lists to have a common occupied site at zero: their joint
linear span has dimension at most \(N+|E|-2\), or at most \(2M-2\)
in the finite-list problem. Restricting both input laws and their
difference laws to this span leaves their ordinary Wasserstein
distances unchanged. In orthonormal coordinates compare the two
norms on this bounded dimension. The found within-span shifts give
upper bounds also in the Hilbert space. This proves the claimed
ambient-dimension-independent version.

The labeled ordinary distance law on the line can replace
\(S\) for the \(W_p\) statements, up to absolute constants,
including \(p=\infty\). The map is
\(z=(u,v)\mapsto (|u|,|v|,|u-v|)\).
It is Lipschitz, and its inverse on simultaneous-sign
orbits is Lipschitz too: choose for each of the three
linear forms the sign minimizing the scalar discrepancy
between two lists. At least two choose the same sign;
any two of the three forms are linearly independent,
so they control the full aligned difference of the two
lists. To transfer a coupling from ordinary distances,
select representatives Borel-measurably as in Section 1,
align the second by whichever sign minimizes distance,
and randomize the common sign to restore both symmetric
margins. The cost increases by at most that absolute
Lipschitz constant.

For finite \(p\), the two-site family of Section 5 also
shows sharpness of the square-root exponent in (6).
Its sign-erased difference table lies on a fixed finite
grid with positive minimum separation and bounded
diameter. On that grid \(W_p\) is comparable to
\(d_{\rm TV}^{1/p}\), by matching common masses and by the
minimum cost of any nonmatch. On the input, \(d_{\pm,p}\)
is comparable to \(|t-u|^{1/p}\): for a translation of
absolute size less than \(1/4\) from the full-support
alignment, at least the unmatched mass must move a
distance at least \(3/4\); for larger shifts all but
at most one site's mass pays a fixed positive price.
The same two-site estimates give \(a_p(\mu_t)\) comparable
to \(t^{1/p}\). This proves the sharp joint scaling
\(|t-u|^{1/p}(t+u)^{1/p}\), including the blow-up of the
linear bound near symmetry. The \(p=\infty\) metric charges
the distance of even arbitrarily small positive masses,
so this is not a half-power lower example at that endpoint.
