# Finite ultrametric sampling: exact orders, positive denominators, and a sharp inverse exponent

Let \(X\) be a nonempty finite ultrametric space. Each leaf \(a\) carries mass
\(w_a>0\). Write \(D_k(X,w)\) for the push-forward of \(w^{\otimes k}\) by the
labelled \(k\)-point distance matrix. When the masses sum to one this is a
probability law. A **pattern** is the orbit of a distance matrix under
simultaneous permutations of rows and columns. Write \(H_k(X,w;P)\) for the
total mass of pattern \(P\). The labelled laws are exchangeable, so the
histograms \(H_k\) and the labelled laws contain the same information and
give the same total-variation distance. A pattern records repetitions
(zero distances) and the actual distance labels, not just the unweighted
tree shape of its distinct sites.

Put \(n=|X|\), \(G_X=\operatorname{Isom}(X)\), and
\[
 E(X)=\max_{a\in X}|G_Xa|,\qquad
 d_X(w,w')=\min_{g\in G_X}\max_{a\in X}|w_a-w'_{ga}|.
\]
Our claims are as follows.

* On the class of positive probability spaces with ultrametric support
  of size at most \(N\), order \(N\) determines the weighted space up to
  isometry. No smaller order works uniformly. Against arbitrary
  probability comparators on separable metric spaces, order \(N+1\)
  suffices and is uniformly necessary.
* For a fixed \(X\), write \(h(w)\) for the vector of all pattern
  coordinates through \(n\). Every polynomial
  \(f\in\mathbb Q[w_a:a\in X]^{G_X}\) is \(p(h(w))/q(h(w))\) for rational
  polynomials \(p,q\) with \(q(h(w))>0\) on the entire strictly positive
  weight cone. In particular every fixed higher-order law is a Lipschitz
  function of \(D_n\) on the simplex \(w_a\geq\alpha>0\).
* On that simplex,
  \[
  d_X(w,w')\leq C_{X,\alpha}\,
       \|D_n(X,w)-D_n(X,w')\|_{\rm TV}^{1/E(X)}.                 \tag{1}
  \]
  If \(n\geq2\) and \(0<\alpha<1/n\), the exponent cannot be increased,
  even using any other fixed number of samples. For arbitrary metric
  comparators, the same exponent holds after deleting \(O(\varepsilon)\)
  comparator mass when the order-\((n+1)\) total-variation error is
  \(\varepsilon\); the retained support is exactly isometric to \(X\).
* For rational weights there is deterministic exact inversion in bit
  time polynomial in \(N\) and the binary length of the **explicit
  unlabelled histogram** of order \(N\), on the positive model class.
  The distance labels may be rational or exact ordered tokens. The
  algorithm does not enumerate labelled samples, assignments of weights
  to leaves, or all weight-invariant polynomial expressions.

The exponent is a property of the fixed underlying geometry, not an
assertion that its least identifying sample order equals \(E(X)\).
For example, a nontrivial fixed space with trivial automorphism group
needs more than order one for probability weights.

## 1. The graded root product

Let \(R=\operatorname{diam}X>0\). The relation \(d(a,b)<R\) defines the
children \(X_1,\ldots,X_\ell\) of the root. Every cross-child distance
equals \(R\); no child has an internal distance \(R\). This last
property is essential. An observed nonempty pattern has a unique
multiset of nonempty blocks at threshold \(R\), including a single block
if its diameter is less than \(R\). Denote the pattern of a block by
\(P\), its number of draws (including repetitions) by \(|P|\), and give
the variable \(z_P\) weight \(|P|\). Thus every monomial in block variables
has one associated pattern obtained by inserting distance \(R\) between
blocks. This is a bijection, with the empty monomial assigned order zero.
Write \(H_d(X;Q)=H_d(X,w;Q)\), and for a subtree \(X_i\) use the
restricted masses without normalization.

Through any order \(K\), the observable power series, written in root
block variables, is
\[
 {\cal P}_{X,R}(z)=
 \prod_{i=1}^\ell
 \left(1+\sum_{1\le |P|\le K}
     \frac{H_{|P|}(X_i;P)}{|P|!}z_P\right)
                  \pmod{\text{weight}>K}.                    \tag{2}
\]
The coefficient of the monomial corresponding to the order-\(d\)
root pattern \(Q\) is \(H_d(X;Q)/d!\).
Indeed, assign a nonempty block, or no block, to each indexed child.
If the numbers of draws in the occupied children are \(s_i\), the set
of ordered trial indices can be allocated to these indexed children
in \(d!/\prod_i s_i!\) ways. Conditional on such an allocation the raw
mass is the product of the within-child pattern masses. The coefficient
in (2) sums precisely over these assignments. There is no further
factor when some blocks have the same pattern: children, not a list of
duplicated formal blocks, index the assignments. If a union contains
only one child, the same formula at the original fixed threshold \(R\)
still represents its law, with one factor. The empty union is the
constant \(1\).

Here is the first identification argument, in a form independent of the
subsequent explicit inversion. Suppose two positive \(n\)-site weighted
spaces have the same histograms through \(n\). The largest number of
positive-distance sites in a positive row is \(n\), and every order-\(n\)
all-distinct row is the full metric. Its probability mass is positive.
Thus the unweighted metrics (hence \(R\) and the number of children)
agree. The same observations determine \(n\) if only an upper bound
\(N\) is given; for probability laws, lower marginals follow by deletion.
Argue inductively on \(n\), including unnormalized masses whenever
the lower histograms are given. The one-site case is given by \(H_1\).

For each child make a scalar polynomial
\[
 F_i(t)=\sum_{1\le |P|\le n}
       z_P\,t^{|P|}H_{|P|}(X_i;P)/|P|!,
\]
where the \(z_P\) are algebraically independent over \(\mathbb R\);
we can work over the fraction field of their polynomial ring. The
graded coefficients in (2), separated by the usual number of factors
chosen, give the coefficients of \(\prod_i(Y-F_i(t))\) modulo
\(t^{n+1}\), coefficientwise in \(Y\). Cancel every weighted-isometric
child pair from opposite sides. Cancellation is valid in
\((\mathbb R(z)[t]/(t^{n+1}))[Y]\), since multiplication by a monic
polynomial is injective over any commutative ring. If anything remains,
choose on either side a child \(i\) with the smallest support \(a\) among
all remaining children, and interchange the sides if necessary. For
any opposite remaining child \(j\) with support \(b\geq a\), the first
differing histogram is at an order at most \(b\): if \(b>a\), use the
all-distinct event at order \(a+1\); if \(b=a\), use induction
(\(a<n\)) since the weighted children are not isometric.
Independence of the \(z_P\) gives
\(\operatorname{ord}_t(F_i-F'_j)\leq b\).
Evaluating the remaining products at \(Y=F_i(t)\) makes one product zero
but the other has order at most the sum of the opposite remaining
support sizes, at most \(n\), a contradiction. We used only the
separating-order bound between children and an additive degree budget;
no assumption about extensibility of partial isometries was used.

## 2. Saturation by full children and positive rational denominators

For the constructive steps fix the unweighted metric \(X\), obtainable
from its full-distinct row. Denote the largest child support size by
\(M\), the number of children of that size by \(c\), and the total
size of the other children by \(s=n-cM\). Let \(S\) be their union
with the inherited metric and masses. In (2) replace *all* variables
for all-distinct patterns \(|P|=M\) by one marker \(u\) of weight \(M\).
A size-\(M\) child contributes exactly \(a_i u\) to its factor, where
\(a_i=\prod_{a\in X_i}w_a\). This is because its full-distinct histogram
has just the one positive pattern, with mass \(M!a_i\). No smaller
child contributes \(u\). Consequently
\[
       [u^c]{\cal P}_{X,R}
       =\left(\prod_{\lvert X_i\rvert=M}a_i\right){\cal P}_{S,R}
         \pmod{\text{remaining weight}>s}.                    \tag{3}
\]
Here and below unused variables not marked are retained, and the
constant in the remaining variables is \(\prod a_i>0\).
The full observations on \(S\) through its own support size follow
by division. This includes the case that \(S\) has only one root
child, or no leaves at all.

We now prove the assertion about rational functions by induction on
\(n\). At \(n=1\) the coordinate \(H_1=w_a\) suffices. We may write
\({\cal P}_{S,R}\) through degree \(n\) as rational functions of
order-\(\le s\) observations of \(S\) with positive denominators:
each required observation is itself an invariant polynomial on \(S\),
so the induction hypothesis applies, and (3) supplies its input
coordinates. A quotient of expressions with positive denominators
whose evaluated divisor is strictly positive can again be represented
with positive denominator. This follows by clearing the individual
positive denominators, which makes the new scalar denominator a
product of positive evaluated polynomials. The empty union needs no
such step. A graded formal quotient with constant term one then gives
\[
 {\cal P}_{\rm big}
     ={\cal P}_{X,R}/{\cal P}_{S,R}
            \pmod{\text{weight}>n}.
\]
On setting variables of weight \(>M\) to zero, this is the **entire**
product of \(c\) affine-linear child factors restricted to weights
\(\le M\): even the largest possible monomial has weight \(cM\le n\).

We can also recover rationally the full product \(Q_\theta\) of all
affine factors in any specified unweighted isometry type \(\theta\)
among the largest children. Mark by one variable \(v\) all the
full-distinct \(M\)-point patterns of the *other* types. The \(\theta\)
factors do not contain those coordinates. Every other factor
contributes \(a_i v\) plus a term independent of \(v\).
The coefficient of \(v^{c-c_\theta}\), divided by its strictly
positive constant in the unmarked variables, is \(Q_\theta\).
The similar operation is trivial when all largest children have
type \(\theta\).

Choose isometric coordinatizations of the \(c_\theta\) copies of
\(\theta\). Their symmetry group is the product of independent
within-child isometries extended by arbitrary permutations of the
copies. Different types never mix. The group on the smaller union
is exactly its intrinsic group: if there are at least two small
root children their original root distances are still \(R\), and
if only one remains its intrinsic automorphisms are precisely those
free automorphisms allowed inside it. Thus
\(G_X\) is the product of this smaller-union group and the large
type groups.

For completeness, if \(v_i=(v_{i1},\ldots,v_{id})\) are \(b\) rows,
the coefficients of \(\prod_i(1+\sum_j v_{ij}z_j)\) generate their
row-permutation invariant polynomial ring over \(\mathbb Q\).
Indeed, for any nonzero multi-index \(\beta\) of sum \(m\), the
coefficient of \(z^\beta\) in the formal logarithm of that product
equals
\[
 \frac{(-1)^{m+1}}{m}\binom m\beta \sum_i v_i^\beta .
\]
Any row-orbit monomial sum is a rational multiple of a sum over
distinct row indices of products of monomials from individual rows.
Subtracting the coincidences by induction on the number of rows
expresses this sum as a polynomial in the displayed power sums.
This is the elementary multisymmetric identity [V], not a new
invariant-theory generation theorem.

Apply this identity to the rows of child observations
\(v_i=(H_d(X_i;P)/d!)_{d\le M,P}\) within type \(\theta\).
Every invariant polynomial on the whole type group is a symmetric
polynomial combination of within-child invariant polynomials. For
instance, average monomials first under the independent within-child
groups and then under the permutation of the copies.
By induction the within-child invariant polynomials become rational
functions of the respective row \(v_i\), with positive denominators.
Use the product, over all copies, of sufficiently high powers of all
the appearing denominators to clear them symmetrically. The resulting
numerator and denominator are row-permutation invariant polynomials
in the \(v_i\). Both are polynomials in the coefficients of
\(Q_\theta\); the denominator is positive on actual weights. For
the independent smaller-union group use the induction from (3), and
for several independent groups again average monomials separately.
This proves the claim for every invariant of \(G_X\).
The converse inclusion, that each observation is invariant, is
immediate from its definition. The claim does not state equality
of the two unlocalized polynomial rings.

On a compact positive mass region, the observations are bounded,
and any denominator supplied above has a positive minimum.
Polynomials are Lipschitz on a bounded box; taking the difference
of two quotients shows that \(p/q\) is Lipschitz on the data image,
without needing \(q\) to be nonzero on the intervening segment.
Hence any fixed higher order, and every coefficient of each
same-type root product obtained above, is Lipschitz in the low-order
observations. On the probability simplex the latter are marginals
of \(D_n\), so their coordinate differences are at most its
total-variation difference. The same assertion holds if the
nonnegative measures are not normalized and all orders through
\(n\) are supplied, for example on a box of masses in
\([\alpha,1]\).

## 3. The sharp metric estimate

We use the following elementary consequence of scalar root matching.
If two multisets of \(b\) real vectors in a fixed bounded box in
\(\mathbb R^d\) have their full products
\(\prod_i(1+v_i\cdot z)\) within \(\eta\) in coefficient maximum
norm, the vectors can be matched in \(L^\infty\) within
\(C_{b,d}\eta^{1/b}\), with the constant also depending on the box.
Here is one argument. Choose \(J>\binom{2b}{2}(d-1)\) distinct real
numbers \(t\) and consider directions \((1,t,\ldots,t^{d-1})\).
For any prescribed list of at most \(\binom{2b}{2}\) nonzero vectors
there is one direction nonorthogonal to every member, since a
nonzero polynomial of degree at most \(d-1\) vanishes at at most
\(d-1\) of these numbers. Applying this to unit difference vectors
and using compactness for their finite list gives a uniform
positive lower bound for the minimum absolute projected difference
relative to its norm, for a direction chosen from this same finite
family. Lists shorter than the maximum nonzero length may be padded
by repetition; if there are no differences the conclusion is
immediate. Thus for the pair of multisets we can use one of these
directions to control every vector difference by the corresponding
scalar difference.

In any such direction the coefficients of the two scalar **monic**
root polynomials are within \(C\eta\), by substituting
\(z_j=t_j u\) in the full products and using their elementary
coefficients with alternating signs. Their roots are in a fixed
bounded interval. For sufficiently small positive \(\eta\), if the first polynomial is \(A\), take the
union of disks of radius \(L\eta^{1/b}\) around its roots, adjusting
the radius by an arbitrarily small positive factor if needed.
On its boundary \(|A|\geq L^b\eta\); with fixed sufficiently large
\(L\), \(|A-B|\) is strictly smaller for the second polynomial \(B\).
The homotopy from \(A\) to \(B\) has no boundary root; thus each
connected component contains equal numbers with multiplicities.
Equivalently this is the usual Ostrowski matching estimate [B].
The diameter of a connected cluster is at most \(2b\) disk radii.
Match roots within their clusters, then use the selected direction
to get the stated vector estimate. At \(\eta=0\) equality of
factor lists follows by unique factorization (zero vectors can be
counted using \(b\)); for \(\eta\) bounded away from zero a larger
constant is immediate.

Prove (1) on a box of positive masses by induction, replacing the
right-hand data norm in this induction by maximum pattern error
through the support size. In each large type \(\theta\), the
coefficients of \(Q_\theta\) are Lipschitz by the positive-denominator
argument. Match its \(c_\theta\) child observation vectors with
error \(O(\eta^{1/c_\theta})\) using the matching estimate. Apply
induction to each matched child, giving errors
\(O(\eta^{1/(c_\theta E(\theta))})\) in their individual masses up
to isometry. The smaller union's observations through \(s\) are
Lipschitz by (3), and induction gives error \(O(\eta^{1/E(S)})\)
when that union is nonempty. Each match combines into an actual
isometry, since root cross-distances are constant. The largest
orbit size is exactly the maximum of \(c_\theta E(\theta)\) over
large types and \(E(S)\) for the smaller union. This follows
from the independent group structure above; for a one-site space
the bound holds with exponent \(1\). The argument proves (1) by
taking \(\eta\) no larger than the probability-law error.

To show sharpness for \(n\geq2\), select a largest leaf orbit
\({\cal O}\) of size \(e=E(X)\). The group induced on this orbit is
a uniform iterated wreath product of full symmetric groups. Indeed,
at the root \({\cal O}\) visits the \(c\) copies of a single child
type and consists of the same child orbit in each copy, where the
internal actions are independent. Repeat this argument inside the
chosen orbit. Factors of multiplicity one are harmless.

For such an orbit of size \(e\) construct an interval-indexed real
family \(x(u)\in\mathbb R^e\) with two properties:
every invariant polynomial of total degree at most \(j\) restricts
on the family to a polynomial in \(u\) of degree at most
\(\lfloor j/e\rfloor\); and some homogeneous invariant of degree
\(e\) restricts to an affine polynomial in \(u\) with nonzero slope.
For a singleton take \(x(u)=(u)\).
Suppose the smaller orbit has size \(e_0\) and take \(c\) copies.
Choose \(c\) distinct points in the smaller family's interval.
Vary the last elementary symmetric function of their monic root
polynomial near its initial value, keeping all the earlier ones
fixed. The resulting \(c\) real roots \(u_1,\ldots,u_c\) remain
distinct and in the interval, for instance by sign changes at
fixed disjoint neighborhoods of the simple roots. Use the tuple
of profiles \(x(u_1),\ldots,x(u_c)\) for the new \(x(u)\), with
\(u=e_c(u_1,\ldots,u_c)\). When \(c=1\) this just reuses the smaller
family. An invariant of degree at most \(j\), averaged separately
over each child's group, yields a polynomial in the \(u_i\) of
total degree at most \(\lfloor j/e_0\rfloor\). It is symmetric
in the \(u_i\), so it is a polynomial in their elementary functions
with weighted degree at most that number. Only the width-\(c\)
elementary coordinate varies; the degree in \(u\) is at most
\(\lfloor j/(c e_0)\rfloor\). The product of the degree-\(e_0\)
child invariants with nonzero affine slope has degree \(ce_0\).
Its value is affine in \(e_c\) with nonzero coefficient, and
establishes the second property.

Choose different parameters giving two nonisometric profiles
\(x,y\). If \(e>1\), their coordinate sums agree because the
sum is a degree-one invariant. Subtract the same mean from
both profiles. This preserves their inequivalence and equality
of all invariants of degree \(<e\). Extend the profiles by zero
outside the orbit. For sufficiently small positive \(\delta\),
the probability masses \(1/n+\delta x\) and \(1/n+\delta y\)
are at least \(\alpha\). Their distance up to isometry is a
strictly positive constant times \(\delta\).
A pattern mass at any fixed order \(k\) is an invariant polynomial
in the leaf masses. Its coefficient at \(\delta^j\) after the
uniform-base substitution is a homogeneous invariant of degree
\(j\) on the orbit, since the base is itself invariant. All such
coefficients agree for \(j<e\). Thus the two laws agree *exactly*
for every \(k<e\), and their total-variation difference is
\(O_k(\delta^e)\) for every fixed \(k\). No higher exponent
can hold uniformly. If \(e=1\), the group is trivial; perturb
two sites with opposite mass increments from the uniform base
and compare to the base. The polynomial observation map varies
by at most \(O_k(\delta)\), proving the corresponding sharpness.
No sharpness claim is needed when the only allowed weight vector
is a point (in particular \(n=1\) on the simplex).

## 4. Support bounds and unconstrained comparators

For an equilateral \(N\)-site space, \(E=N\), so the preceding
lower construction proves that no order below \(N\) suffices
uniformly on the capped class. Another description, useful for the
uncapped lower bound, is that the law through order \(k\) on an
equilateral space is exactly the same as the first \(k\) power sums
of its weight multiset. The all-zero pattern gives the individual
power sum. Conversely an equality pattern with block sizes
\(a_1,\ldots,a_t\) has mass for a specified allocation of trial
indices equal to the sum of \(\prod_{i=1}^t w_{j_i}^{a_i}\)
over distinct indices \(j_i\). Removing coincidences expresses
it in power sums of degrees at most \(\sum_i a_i\).
This holds for finite spaces of different cardinalities as well.

For the uncapped obstruction take \(N\) distinct strictly positive
weights with sum one. The map
\((w_1,\ldots,w_N)\mapsto (\sum_i w_i^j)_{1\le j\le N}\)
has invertible Jacobian at this point: its rows are Vandermonde
rows multiplied by \(j\). Add a new small mass \(t>0\) and adjust
the previous weights by the inverse-function theorem so that their
power sums become the previous ones minus \(t^j\) for \(1\le j\le N\).
The first constraint maintains total mass one; all adjusted
weights remain positive. Both equilateral spaces have the same
\(D_N\) but different support sizes. When \(N=1\), the same
argument is the elementary splitting of mass one into two.

For an upper bound, even a TV perturbation of \(D_{n+1}\) permits
a finite support reduction. Let the target be \((X,w)\) and
\(\nu\) any probability measure on a separable metric space.
Suppose \(\varepsilon=\|D_{n+1}(X,w)-D_{n+1}(\nu)\|_{\rm TV}\).
Let \(A\) be the event that the first \(n\) draws give the full
all-distinct unlabelled pattern of \(X\).
Its target probability is \(\gamma=n!\prod_a w_a>0\);
the comparator probability is at least \(\gamma-\varepsilon\).
On this event the target's next site is always an earlier one.
Consequently the conditional average comparator mass outside
the \(n\)-tuple of sampled sites is at most
\(\varepsilon/(\gamma-\varepsilon)\) for
\(\varepsilon<\gamma\): integrate the indicator of an extra
distinct draw against the first \(n\) draws. Choose one such
tuple \(B\), isometric to \(X\), with outside mass at most
twice this bound (or zero when the conditional average is zero).
Replace \(\nu\) by its normalized restriction \(\widehat{\nu}\)
to \(B\); sampling \(n\) times changes its law by at most
\(n\,\nu(B^{\rm c})\), by the product coupling bound.
Therefore \(D_n(\widehat{\nu})\) is within \(O_{n,\gamma}(\varepsilon)\)
of the target law. For sufficiently small \(\varepsilon\), its
probability of the same full pattern is at least \(\gamma/2\).
This forces each of its \(n\) masses to be at least
\(\gamma/(2n!)\), since their product is at least that value
and every mass is at most one. Identifying \(B\) with \(X\),
apply (1) using the smaller of the resulting and original
positive bounds. This proves the claimed \(O(\varepsilon)\)
mass deletion and \(O(\varepsilon^{1/E(X)})\) mass estimate.
It does not claim a small error in the unknown external metric
of the deleted sites. For \(\varepsilon=0\) we get exact
measure-preserving isometry of supports. For a target with
\(n\le N\), equality of \(D_{N+1}\) includes this case by
marginalization. No assumption of ultrametricity on the
comparator was used.

## 5. Deterministic inverse from an explicit unlabelled table

This section is a bit-complexity claim for positive rational weights
and rational distance labels (or a supplied exact ordering of the
finitely many labels). The input is a table of positive pattern
rows of the probability law at order \(N\). Missing rows have zero
mass. Its actual support size is at most \(N\) but need not be given.
The complexity is polynomial in the tabular bit length and \(N\).
No complexity in \(\log N\) alone is asserted if the rows themselves
use binary multiplicities.

First canonically encode a pattern by identifying its zero-distance
classes, assigning each such site its positive multiplicity, then
sorting the child codes of the resulting ultrametric tree bottom-up
with the actual internal distance labels. There is a unique rooted
hierarchy with no unary nodes, by successive partitions at diameter
thresholds. This encoding, or an explicit matrix for the same code,
has polynomial length and is combinable in polynomial time. To
marginalize a row by one draw, remove each of its \(d\) trial slots
in turn, weighting the resulting rows by \(1/d\). Exchangeability
makes this the right deletion histogram; repeated slots may be
counted via their multiplicities. This obtains all lower orders
without lifting to labelled rows.

Write \(L_0\) for the number of input rows. At any fixed order
\(1\le d<N\) the number of positive rows is at most \(L_0\).
In each lower row repeat a site of maximal multiplicity \(N-d\)
more times. This produces a positive order-\(N\) row with one
uniquely maximal-multiplicity site. Removing these extra repeats
from that uniquely maximal site recovers the first row. A tie
for the initial maximal site can be resolved by the canonical
encoding; even arbitrary tie choices give the injectivity.
Every nonempty induced subspace with inherited positive masses
has its positive rows among those of the full space at each
order, so the same bound applies there. Thus the deletion table
and all inherited histogram tables have at most \(O(NL_0)\) rows.

From the order-\(n\) full-distinct row determine the unweighted
metric and \(n\), as in §1. The order-\(j\) all-zero probabilities
are the power sums of the leaf masses for \(1\le j\le n\).
Compute the monic polynomial of the entire multiset by Newton's
identities and factor it over \(\mathbb Q\) by [LLL, Thm. (3.6)],
after clearing denominators. Its rational roots are exactly the
masses, without assignment to sites. Let \(D\) be a common
denominator of all these roots. Computing the roots here serves
only to give a common denominator with polynomial bit length.
For example, if \(B\) is the product of the denominators of the
initial power sums, the order-\(j\) elementary coefficient has
denominator dividing \(j!B^j\), directly by Newton's recurrence.
The rational roots and their common denominator therefore have
polynomial bit length. This common \(D\) serves every recursive
subproblem, since restriction does not renormalize.

For a subproblem with \(m\geq2\) leaves its input is its
raw histograms through order \(m\). Its full-distinct row gives its
root threshold and the sizes of the root children. Read the
graded dictionary (2) from those histograms through degree \(m\).
Find the smaller union by (3) and recursively reconstruct it
first, unless it is empty. Its raw law through order \(m\) can
now be computed from its reconstructed rational masses using
(2) at each of its own internal thresholds: start from the
one-site coefficients \(w_a^d/d!\). Translate the output back
into the original root coordinate dictionary. These are only
positive sparse convolutions. Every positive intermediate
monomial in a partial product at a root is still positive in
the final product there, as the other factors have constant
term one. Mapping via (2) bounds the number of such monomials
by the corresponding histogram support. This also applies to
a union with one or zero original children.

Divide the two root products, truncated in weighted degree
at \(m\). This is sparse and recursive in the positively
weighted monomial order. If \(A\) is the recovered small
product and \(C\) is the observed product, the required
quotient \(U\) has constant term one and
\[
 U_{\beta}=C_{\beta}
     -\sum_{0\ne\alpha\le \beta} A_\alpha U_{\beta-\alpha}.
\]
Only monomials in the support of \(C\) can occur in the true
quotient, since \(C=AU\) with all coefficients nonnegative.
Thus on the promised inputs compute in this support and put
the other coefficients to zero. Weighted truncation merely
ignores coefficients never used by the recurrence. At most
\(O(NL_0)\) nonnegative, explicitly represented terms occur at
a stage of this computation.

Drop all variables of weight \(>M\), where \(M\) is this
subproblem's maximum child support size. The product of the
remaining large child factor profiles is now exactly known,
with no truncation. List its variables, all of weight at
most \(M\), as \(z_0,\ldots,z_{q-1}\).
Each coordinate of a large child's row is a nonnegative
rational at most one, with denominator dividing
\(\Delta=D^M M!\). Substitute \(z_j=(\Delta+1)^j Z\).
The resulting univariate polynomial is
\(\prod_{i=1}^c(1+\lambda_i Z)\), with positive rational
\(\lambda_i\). Factor it over \(\mathbb Q\). In base
\(\Delta+1\) the integer \(\Delta\lambda_i\) has as its digits
precisely the \(q\) bounded integers \(\Delta(v_i)_j\).
The normalization of each factor at constant one is unique;
retain all multiplicities of equal factors. This yields each
raw child histogram through \(M\), including the child's
unlabelled geometry, so recurse on these children. Pairing
their recovered weighted isometry classes with input root
branches requires only the unweighted type; copies of the
same type are interchangeable.

At each nontrivial call the successor leaf subsets are
disjoint and partition the current subset, with at least
two nonempty pieces (the smaller union, if nonempty, and
each largest child). There are at most \(2n-1\) calls.
On the promised inputs all raw coefficients of order \(d\)
have denominators dividing \(d!D^d\). In a product at fixed
order \(d\), the product of the factorial denominators of
the pieces divides \(d!\). Anchor constants are products
of at most \(n\) masses. These facts, the sparse support
cap, and the polynomial number of summands control the
bit lengths of intermediate exact rational operations.
The univariate specialization has at most \(c\leq n\)
degree and bit lengths polynomial in the table and \(N\):
the largest substituted weight has bit length
\(O(q\log(\Delta+1))\), and each monomial uses at most \(c\)
variables with multiplicity. LLL factorization and all
remaining digit decoding are therefore polynomial in the
stated input size. This proves inversion on the specified
positive class, not a guarantee for a compressed moment
oracle or for arbitrary real weights represented by approximations.

## 6. What the mechanism uses

The root-product comparison in §1 works for a more abstract
graded profile: the law of a disjoint family of children gives
the elementary factor product to a budget, each child has a
positive integer capacity, and every unequal pair separates in
degree at most the larger capacity. Comparing residual products
at a minimum-capacity factor shows that the sum of capacities
suffices to identify the factor multiset. The stronger rational
and metric conclusions in §§2–3 use two facts particular to the
present hierarchy: a positive availability marker at the full
capacity, and separate permutability of copies of identical
geometry. A general finite metric need not expose an intrinsic
root partition in a sampled submatrix, so (2) cannot be taken
as its law. The sharpness examples rely on repetitions in iid
samples and are distinct from reconstruction using all labelled
subsets without replacement.

The exact replay panels include two different maximal children of the
same size but unequal geometries, removal of a nonempty smaller union,
and coincident child types. For the exponent examples, two copies of
cherries use amplitudes (1,8) and (4,7); three copies use amplitudes
(1,11,12) and (4,9,13). The squared amplitudes
have matching power sums through one below the respective copy count;
each cherry itself uses opposite increments. The same examples embedded
beside a fixed outer singleton show why the largest orbit, not total
support size, is the relevant stability parameter.
