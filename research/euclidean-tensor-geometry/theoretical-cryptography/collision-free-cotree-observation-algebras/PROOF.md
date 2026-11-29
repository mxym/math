# Collision-free observations of symbolic cotrees: reconstruction and the observation algebra

A **symbolic cotree** is a finite, symmetric, pair-coloured set \(X\),
with a fixed colour attached to each pair of distinct sites, obtained
from an internally labelled rooted tree: the colour of a pair is
the label of its lowest common ancestor. Labels are observable and
are not themselves permuted. The tree can have all unary nodes
removed and equal-labelled adjacent internal nodes merged.
Ordinary finite ultrametrics give such trees, with strictly
decreasing distance labels down the branches. For two labels
this is exactly the usual union/join representation of cographs
[CD, BD]. In a two-colour metric with distances \(1,2\) the
result can be genuinely non-ultrametric.

Assign weights \(w_a\) to the sites of \(X\). For a nonempty unlabelled
pair-colour pattern \(P\), with \(d\) distinct vertices, put
\[
 J_X(P)=\sum_{\substack{S\subseteq X,\ |S|=d\\[S]\simeq P}}\prod_{a\in S}w_a.
                                                               \tag{1}
\]
We take the empty coefficient to be one. For positive probability
weights, \(d!J_X(P)\) is exactly the probability that \(d\) iid
draws are all distinct and have pattern \(P\). It is not the law
conditioned on distinctness. We use the table \(J_X\) through
orders \(1,\ldots,N\), where \(N\) bounds the number of sites; we
do not assume that the order-\(N\) injective table alone gives the
lower-order tables. The full order-\(N\) iid colour matrix law
with a visible equality token does give those tables by taking
marginals. In algebraic statements (1) is the definition over a
field, without dividing by \(d!\).

Here are the main conclusions.

* The table (1) determines the weighted symbolic cotree, up to
  colour-preserving isometry, after removing the zero-weight
  sites. This is valid for weights in **any** field. The bound
  \(N\) is sharp uniformly for positive weights.
* For exact rational positive weights one can perform the inverse
  deterministically in bit time polynomial in \(N\) and the
  explicit table length, using only rational univariate
  factorization. With real weights bounded above and below
  strictly away from zero and with fixed \(X\), the inverse
  Hölder exponent is exactly \(1/E(X)\), where \(E(X)\) is the
  largest leaf orbit of its colour automorphism group.
* For a fixed cotree, the weak normalization of the squarefree
  observation algebra in its fraction field is exactly the
  permutation-groupoid invariant ring of all partial
  colour isometries. In characteristic zero this is also
  the seminormalization. For ordinary ultrametrics in
  characteristic zero no normalization is needed: all repeated
  observations are uniform polynomials in the squarefree
  observations through \(N\). A four-vertex cograph shows strict
  failure of polynomial completion outside the monotone setting,
  even if the repeated observations through four are supplied.
* Among colour geometries with no rainbow triangle, symbolic cotrees
  are exactly those for which every induced subspace is identifiable
  for all positive real weights. An induced two-colour path on four
  sites is the obstruction; it separates positive weights in a
  subfield of the reals exactly when that field lacks the square root
  of five.

## 1. Canonical root decomposition

If a nontrivial cotree has root colour \(r\), make a graph on its
sites with an edge wherever the pair colour is **not** \(r\).
Its connected components are exactly the true root children.
Indeed, there are no edges across them, and every nonsingleton
child has a different root label and hence all the cross edges
of a nontrivial complete multipartite graph at its own root.
For any other proposed colour \(q\ne r\), the non-\(q\) graph
contains all the original \(r\)-cross edges, and hence is connected.
Therefore \(r\) and the children are recovered canonically by
testing the labels present in the abstract pattern. In particular
the hierarchy and isometry types can be encoded by sorting
labelled rooted child codes. Recursion and this encoding take
polynomial time on a table of explicit finite patterns. Restriction
to a subset is again a symbolic cotree (remove vacant branches,
then unary and adjacent equal-labelled nodes).

We use “non-\(r\)-connected” to mean connected in the graph whose
edges have colour different from \(r\).
The induced non-\(r\) components of a sampled subset need not be
different true children. For instance a connected child may
split when some of its sites were omitted. The factorization
argument below allows precisely this effect.

## 2. The component polynomial and irreducible full-child markers

Fix a root colour \(r\). For any unlabelled subset pattern \(P\),
let \(m_r(P)\) be the monomial in variables \(z_Q\) for the
nonempty non-\(r\)-connected patterns \(Q\), recording the
multiset of connected components of the non-\(r\) graph of \(P\).
The variable \(z_Q\) has weight \(|Q|\). The complete pair-colour
pattern \(P\) is uniquely determined by \(m_r(P)\), because every
cross-component colour is \(r\). The empty pattern corresponds to
\(1\). Define
\[
 {\cal F}_{Y,r}(z)=\sum_P J_Y(P)m_r(P)
   =\sum_{S\subseteq Y}\left(\prod_{a\in S}w_a\right)m_r([S]).
                                                               \tag{2}
\]
This makes sense for a subset or weighted submodel \(Y\) even
if \(r\) is not its own root colour. All sums are finite.
If \(X_i\) are the root children at \(r\), (2) gives an **exact**
ordinary product
\[
                    {\cal F}_{X,r}=\prod_i{\cal F}_{X_i,r}.    \tag{3}
\]
A subset of \(X\) is a unique union of its intersections with the
children, and the observed non-\(r\) components concatenate
without joining across children. This proves (3) without assuming
that an induced subset of any child stays connected. The
multiplicativity specializes to familiar component-count
polynomials [TAM], but the individual, full connected types are
needed below.

Remove zero-weight sites first. If none remain, all nonconstant
coordinates are zero. Otherwise the highest nonzero observed
order \(n\) gives the number of remaining sites: at that order
there is the sole full pattern, with nonzero coefficient
\(\prod_{a\in X}w_a\). Thus the unweighted geometry and its
unique \(r\) are known. If \(n=1\), the weight is \(J_1\).
For a true child \(X_i\) of size \(s_i\), let \(Q_i\) be its full
pattern, which is non-\(r\)-connected by §1. Only the full subset can
use \(z_{Q_i}\) in its factor. Consequently
\[
 {\cal F}_{X_i,r}=a_i z_{Q_i}+B_i,\qquad
      a_i=\prod_{a\in X_i} w_a\ne0,                            \tag{4}
\]
where \(B_i\) does not involve \(z_{Q_i}\) and has constant term one.
It is important that the observed degree is a genuine subset size:
that variable cannot appear multiplied by another component.
The factor is primitive and affine in the marker variable with
nonzero scalar leading coefficient. It is irreducible in the
polynomial ring over the field, for it stays linear over the
fraction field of the other variables and its coefficients have
gcd one. This holds over every field extension. Unique
factorization of (3), normalization of each factor at constant
one, and inverse relabelling by \(m_r\) recover all child tables,
with multiplicities. They have strictly smaller sizes, so induction
recovers the complete weighted geometry. Over an arbitrary field
the dictionary can include all formal patterns of size at most \(N\)
over the finite colour set; zero coefficients caused by cancellation
need not be dropped.

A one-colour \(N\)-site geometry reduces (1) to the elementary
symmetric functions of its \(N\) weights. Starting from distinct
positive weights of sum one, perturb only the last coefficient
of the monic polynomial with those roots. Its distinct roots
stay positive and real locally and all earlier elementary
coefficients are unchanged. This proves sharpness through
order \(N-1\) when \(N\ge2\); order one is tautologically necessary
for arbitrary raw one-site weight. An exact probabilistic
corollary needs no iid batches: independently retain each
site with unknown probability \(p_a\in(0,1)\) and observe the
complete unlabelled induced-subset law. Dividing each pattern
probability by the probability of the empty pattern gives
exactly (1) with odds \(w_a=p_a/(1-p_a)\).
This determines all the individual retention probabilities up
to a colour isometry. It is a theorem about an exact law,
not the number of random traces needed to estimate it.

## 3. Marker saturation, exact bit inversion, and metric stability

For either computation or stability, fix one input root of
size \(m\). Let \(M\) be the largest child size, \(c\) the number
of children with that size, and \(s=m-cM\). Replace all
non-\(r\)-connected pattern variables of weight \(M\) by
one marker \(u\); variables of higher weight never occur in
the factors of (3). Every largest child contributes
\(a_i u\) plus a term independent of \(u\), and every smaller
child is independent of \(u\). Therefore the coefficient of
\(u^c\), divided by its constant in the other variables, is the
full product of the smaller factors. It has weight at most
\(s\), even before the division. Equivalently it gives the
complete table of the smaller union \(S\) at the original
root colour \(r\), including when there is just one smaller
child. Divide this product out of the original (3). Similarly,
for any specified full unweighted type \(\theta\) of the largest
children, mark by \(v\) all weight-\(M\) variables that represent
the other largest types. Its top coefficient, divided by the
corresponding nonzero scalar product, isolates the whole
product \(Q_\theta\) of that type. If there are no such other
types, this last step does nothing. This isolates a group with
\(b\) factors, each of the form (4) with the same \(z_\theta\).

**Deterministic bit inversion.** On the positive rational model,
the complete pattern table is explicit; let \(T\) be its number
of rows, including empty. All distinct patterns on each actual
induced subset occur in the original table. At any product
calculation, intermediate partial products and true quotients
have nonnegative coefficients and the factors have constant
one. Thus each nonzero monomial of a partial product or quotient
occurs in the respective whole product. The injective pattern
encoding \(m_r\) bounds all those support sizes by \(T\).
Marker extraction only groups existing monomials. Division
by the known smaller product, in increasing positive weighted
degree starting at constant one, uses only the support of the
observed product: the usual relation for an unknown quotient
coefficient subtracts contributions from lower-degree
coefficients, with missing ones zero. This avoids enumerating
all subsets or all monomials in the ambient ring.

To recover the \(b\) individual factors of \(Q_\theta\) we use an
exact sparse specialization. Omit \(z_\theta\) at first and let
\(U\) consist of all exponent vectors in the supports of the
\(B_i\)'s, with the zero vector included. We do not know \(U\),
but a valid superset is the support of the coefficient of
\(z_\theta^0\) in \(Q_\theta\): it is \(\prod_i B_i\) with
nonnegative coefficients and constant one. Use this superset
in what follows. If there are \(q\) remaining variables, choose
nonnegative integers \(h_j\) so \(\alpha\cdot h\) is distinct
for its distinct exponent vectors. We can take all \(h_j\)
polynomially bounded. Pick a prime
\(p>\max\{N,(q-1)\binom{T}{2},1\}\), of at most twice a
polynomial bound by Bertrand's postulate. Trial division in
that polynomial-size interval suffices. For \(h_j=t^j\bmod p\),
\(0\le j<q\), each collision mod \(p\) excludes at most \(q-1\)
values of \(t\): two different exponent vectors have at least
one difference coordinate nonzero mod \(p\) since their
degrees are at most \(N\). Exhaust the at most \(p\) choices
until none is excluded. The resulting integer dot products
are distinct and bounded by \(Np\). If there are no remaining
variables, just use the constant coefficient.

The totals in (1) at order \(j\) give the elementary symmetric
functions of the original weight multiset. Factor its monic
polynomial over \(\mathbb Q\) by [LLL]. Compute a common
denominator \(D\) of its roots, remembering the positive
integers \(M_a=Dw_a\) with multiplicities but **not** assigning
them to sites. Let \(\Delta=\prod_a M_a\).
In (4) a coefficient of weight \(d\le M\) in \(B_i\) has
denominator dividing \(D^d\), whereas
\(a_i=(\prod_{a\in X_i} M_a)/D^M\). Thus the coefficients of
\(\Delta B_i/a_i\) are nonnegative integers. Each is at most
\(\Delta D^N S_0^N\), where \(S_0\) is the ceiling of
\(\max(1,\sum_a w_a)\), since each weight-\(d\) subset sum
coefficient is at most \(S_0^d\), and \(a_i\ge D^{-M}\).
Substitute \(z_j=B^{h_j}\) for an integer base
\(B>\Delta D^N S_0^N\), leaving \(z_\theta\) variable.
After monic normalization the univariate polynomial is
\(\prod_i(z_\theta+\lambda_i)\) with
\(\lambda_i=(B_i/a_i)(B^{h_0},\ldots,B^{h_{q-1}})\).
Rational univariate factorization determines these slopes,
including multiplicities. The base-\(B\) digits of
\(\Delta\lambda_i\), at the distinct positions \(\alpha\cdot h\),
give all coefficients of \(B_i/a_i\). In particular its
constant is \(1/a_i\), since the original constant is one.
The original affine factor is then reconstructed exactly,
even if several identical factors occur.

Recursing on the smaller union and the extracted individual
largest children partitions the current leaf set into at least
two nonempty pieces at every nontrivial call; there are at most
\(2n-1\) calls. The unweighted full pattern shows the root colour,
sizes, and type counts at each call. The smaller table is
already complete through its own support size, so its missing
higher-order injective entries are zero. Thus no expansive
resampling is needed to divide its product out. The coefficients
of every actual weight-\(d\) table have denominator dividing
\(D^d\) and bounded numerators of polynomial bit size, since the
positive weight sum is bounded by \(S_0\). The same denominator
bound before cancellation holds for every term in exact
convolution at that weighted degree; anchor constants have at
most \(N\) weight factors. Actual weights have polynomial
encoding length by the first rational factorization, so
\(D,\Delta,B\) have polynomial bit length. The specialized
univariate degrees are at most \(N\), and even the maximum
digit position is polynomial. This proves the stated
bit bound on promised inputs. It is not a polynomial bound
for a succinctly represented observation oracle.

**Stability.** For fixed unweighted \(X\), compare two weights
in a compact box \([\alpha,A]^X\), \(0<\alpha\le A<\infty\).
Use maximum error \(\eta\) in the coordinates (1). The scalar
constants used in marker saturation are products of strictly
positive masses on prescribed sets, and hence are bounded
away from zero. Grouping coefficients, dividing by those
constants, and the finite constant-term-one division give
Lipschitz bounds for the smaller table and the full coefficients
of each \(Q_\theta\). No higher repeated observations of the
smaller union are needed: above its support its injective
table is identically zero.

For one group of size \(b\), divide \(Q_\theta\) by its leading
scalar \(\prod a_i\). Evaluate all variables other than
\(z_\theta\) at static test points, yielding monic univariate
polynomials with roots minus the corresponding evaluations
of \(B_i/a_i\). The scalar coefficients are Lipschitz in
\(\eta\). There is a finite fixed grid of evaluation points
with the following useful property. For any list of at most
\(\binom{2b}{2}\) nonzero differences of ratio polynomials
among the two lists, there is a point of the grid at which
every one has absolute value at least a constant times its
coefficient norm. Indeed, if the individual polynomial
degree in each coordinate is at most \(M\), their nonzero
product cannot vanish on an entire Cartesian grid with more
than \(M\binom{2b}{2}\) points per coordinate (apply
univariate interpolation in each coordinate).
After dividing the differences by their coefficient norms,
compactness of the finite product of unit spheres gives a
uniform positive bound for the best grid point. Shorter
lists can be padded by repetition. There is nothing to
prove when all differences are zero, and with no variables
one uses constant evaluation. This grid is a proof of a
norm estimate for a fixed geometry, not a running-time
claim for a growing geometry.

At the resulting point the ordinary scalar monic-polynomial
root estimate [B] gives a pairing within \(O(\eta^{1/b})\).
Every difference in that pairing is bounded below in the
chosen direction by a constant times its coefficient norm.
Thus the rows \(B_i/a_i\) match in coefficient maximum norm
within \(O(\eta^{1/b})\). Reading their constant \(1/a_i\),
whose reciprocal is uniformly Lipschitz on the bounded
actual range, gives the same exponent for the original
child tables. Induct down the tree. The automorphism group
allows independent isometries inside each child and
permutation precisely among copies of identical type.
Writing \(E(Y)\) for the largest orbit of a leaf of the
subspace \(Y\), the largest contribution from a type
with \(b\) copies is \(bE(\theta)\); the smaller union
contributes at most \(E(X)\). Hence the bottleneck error
in the isometrically matched weights is
\[
   \min_{g\in\operatorname{Isom}(X)}\max_{a\in X}
           |w_a-w'_{g(a)}|\ \le C_{X,\alpha,A}\eta^{1/E(X)}.   \tag{5}
\]

For clarity, the sharp lower mechanism is the wreath-product
one from [U, §3], and does not require monotonicity of labels.
On a largest orbit \(O\) the action successively consists
of independent copies of an inner orbit action, permuted by
a full symmetric group. At a singleton take a scalar parameter
\(u\). If the smaller orbit has size \(e\), and the next group
permutes \(b\) copies, use as child parameters the \(b\) real
simple roots \(u_i\) of a polynomial with fixed first
\(b-1\) elementary coefficients and varying final coefficient
\(u\). They can be kept in the child construction's parameter
interval by choosing simple interior initial roots.
Any degree-\(j\) invariant on this orbit restricts to a
symmetric polynomial of degree at most \(\lfloor j/e\rfloor\)
in the \(u_i\): average first inside each child and use
induction. Expressing this via elementary functions leaves
degree at most \(\lfloor j/(be)\rfloor\) in the last parameter.
The product of the degree-\(e\) affine witnesses from the
individual copies gives a degree-\(be\) witness of nonzero
affine slope, starting from degree one at a singleton.
This constructs distinct orbit profiles \(x,y\) agreeing on
every invariant of degree below \(|O|\).
For \(|O|>1\) their sums agree; subtract the same mean and
extend by zero to the other orbits. Around a positive constant
base vector, the small scaled perturbations \(\delta x,\delta y\)
have mass distance \(\Omega(\delta)\) modulo isometry but
coordinate differences \(O(\delta^{|O|})\), by expanding each
invariant polynomial around the constant base. This works
for every fixed collection of repeated or distinct observations,
and preserves total mass. For \(|O|=1\) the group is trivial;
a nonzero perturbation (zero-sum if \(n\ge2\) and weights are
normalized) gives the linear lower exponent. These lower
bounds apply to boxes containing a positive constant vector
in their interiors, or to the normalized simplex with
\(n\ge2\) and \(\alpha<1/n\). They do not assert that the
least order for each particular geometry equals \(E(X)\).

## 4. Normalization and partial-isometry gluing

Fix \(X\) of size \(n\) and a field \(k\). Let \(R=k[w_a:a\in X]\),
\(G=\operatorname{Isom}(X)\), and \(A=k[J_X(P):P]\subseteq R^G\).
Let \(C\) be the ring of polynomials whose restrictions to
coordinate subspaces agree along every partial colour isometry:
for each isometry \(\varphi:S\to T\) of induced subsets,
compare the restriction on the subspace supported in \(S\)
with the restriction supported in \(T\) after permuting
coordinates by \(\varphi\). In particular \(C\subseteq R^G\).
This is exactly the invariant ring of the partial-isometry
permutation groupoid in the sense of [PT, §3.2].
Indeed a coefficient of a monomial of positive support \(S'\)
is matched by every restriction rule exactly to its
multiplicity-labelled isometric copies. The rules impose
coefficient equality within, and no further relations across,
these orbits. In characteristic zero each ordinary repeated
pattern histogram is a nonzero scalar times the corresponding
monomial orbit sum, the scalar for multiplicities \(m_i\)
being \(d!/\prod_i m_i!\) at order \(d=\sum_i m_i\).
Thus these histograms linearly span \(C\); in positive
characteristic use the orbit sums themselves rather than
potentially vanishing factorial multiples.

The elementary symmetric functions \(e_1,\ldots,e_n\)
belong to \(A\) by summing (1) at each order. Thus \(R\)
is finite over \(A\), since each coordinate is a root of the
ordinary monic polynomial with these coefficients.
The algebra \(A\) is finitely generated over \(k\) and
Noetherian, so \(C,R^G\) are finite \(A\)-modules.
The two algebras \(C,R^G\) have the same fraction field:
if \(W=\prod_a w_a\), then \(W\in A\) and \(W R^G\subset C\).
Indeed these products vanish on every proper coordinate
subspace and agree under full automorphisms. In particular
\(C[1/W]=R^G[1/W]\).

For every algebraically closed extension \(L/k\), any
\(L\)-point of \(\operatorname{Spec}C\) lifts to an
\(L\)-point of \(\operatorname{Spec}R\) by finiteness and
lying-over (or by applying lying-over after base change).
If two such points of \(C\) agree on \(A\), choose lifts
to two weight vectors. Their tables agree, so §2 shows
that their nonzero supports with weights are colour isometric.
The restrictions defining \(C\) then give the same
values, so the points of \(C\) were identical.
The injectivity criterion [SP, Lemma 01S4] gives a universally
injective morphism \(\operatorname{Spec} C\to\operatorname{Spec} A\).
It is finite and surjective by integrality, hence a universal
homeomorphism.

In every characteristic the resulting fraction-field
extension is trivial. It is purely inseparable by universal
injectivity, but also separable since \(k(w_a)\) is separable
over \(k(e_1,\ldots,e_n)\): the generic polynomial with these
elementary coefficients has distinct roots \(w_a\), and its
splitting field is \(k(w_a)\). This splitting field contains
the fraction fields in question. Hence \(R^G\), finite over \(A\)
and normal (the invariants of an integrally closed domain
under a finite group are integrally closed in their
fraction field), is the normalization of \(A\).

Finally suppose \(A\subseteq C'\subseteq R^G\) is any
intermediate algebra whose spectrum is universally
homeomorphic over \(\operatorname{Spec}A\).
An isometry of induced coordinate subspaces makes their
\(L\)-point weights agree on all the squarefree observations.
Their evaluations on \(C'\) must be equal by universal
injectivity. Since \(\overline{k}\) is infinite, equality at
every such pair of points is the polynomial restriction
identity, so \(C'\subseteq C\). This shows that \(C\) is the
weak normalization inside \(R^G\) (the largest universal
homeomorphism intermediate ring, [SP, 0H3J and 0H3R]).
In characteristic zero residue extensions of a radicial
morphism are trivial, so the same conclusion holds for
the seminormalization. This statement includes boundary
zero weights; it is not a claim that an arbitrary partial
isometry extends to a full automorphism.

## 5. Monotone colours permit polynomial completion, but alternating colours need not

Fix a finite alphabet of ordered distances and a support bound \(N\).
For **ordinary ultrametrics** using this alphabet, all repeated
histogram coordinates at any fixed order are universal rational
polynomials in the coordinates (1) through \(N\). The same
polynomial works for every geometry in this class, including
arbitrary zero or signed weights. The polynomials are over
\(\mathbb Q\), so the algebra assertion holds over every
characteristic-zero field. Here is the induction on the number
of positive distances allowed.

With no such distances a model has at most one site, and all
repeated observations are powers of its single mass. For the
induction take \(r\) to be the largest allowed distance.
The classes of distance \(<r\) have no internal \(r\) at all;
if \(r\) is absent there is just one such class. In (3), the
injective table is now exactly the full elementary product
\[
                \prod_i \left(1+\sum_P J_{X_i}(P)z_P\right),
                                                               \tag{6}
\]
where \(P\) ranges over all possible nonempty injective child
patterns with the smaller alphabet and sizes up to \(N\).
Every degree above \(N\) in the weight grading is zero because
no more than \(N\) distinct sites can be chosen across the
factors. Pad the list of child rows \(v_i=(J_{X_i}(P))_P\)
with zero rows to length \(N\), so the polynomial identities
do not depend on the number of children. The coefficients of
(6) generate the symmetric polynomials in these \(N\) rows,
before or after evaluation. This is the ordinary elementary
multisymmetric identity [V]. One direct proof takes the formal
logarithm to get \(\sum_i v_i^\beta\) for each multi-index
\(\beta\ne0\), up to a nonzero rational scalar. Products and
subtraction of coincidences give all monomial orbit sums in
the rows.

For a repeated sample pattern, group its labelled draws by
the true child at threshold \(r\), or equivalently by distance
less than \(r\) in the pattern, including repetition. A nonempty
child pattern \(Q\) with \(d\) draws contributes its histogram
coefficient divided by \(d!\); summing allocations with fixed
pattern of all draws multiplies the product coefficient by the
factorial of the whole order. By induction each of these child
coefficients is a universal polynomial in \(v_i\). Its value
on the empty child is zero, so the padded rows cause no change.
The root coefficient is an ordinary symmetric polynomial in the
\(N\) rows, hence a polynomial in (6). This proves uniform
completion, including on vanishing weights. On any compact
weight range, every fixed higher repeated law is therefore
Lipschitz in the squarefree data with no lower mass bound.
In particular \(A=C\) in §4 for an ordinary ultrametric in
characteristic zero. Its partial-isometry invariant ring has
squarefree generators of degree at most \(n\), an improvement
over the general quadratic bound for permutation groupoids
[PT, Thm. 3.12 of arXiv v2]. The bound is sharp uniformly:
on an equilateral \(n\)-site model the last elementary
symmetric function is an independent generator.

In contrast, let \(X\) be the four-site cograph consisting of
an isolated vertex \(a\) and the path \(c-b-d\), where the symbols
also denote their independent weight variables. Give graph
edges distance \(2\) and other distinct pairs distance \(1\),
so this is a metric and a reduced two-colour cotree with
repeated root colour deeper in the tree. Put \(s=c+d\) and
\(u=cd\); \(a,b,s,u\) are algebraically independent, with
weights \(1,1,1,2\). The squarefree generators, grouped by
degree, are
\[
\begin{array}{c|l}
1 & x=a+b+s\\
2 & e=bs,\quad f=ab+as+u\\
3 & au,\quad abs,\quad bu\\
4 & abu .
\end{array}                                                    \tag{7}
\]
The path pattern with its centre duplicated has orbit sum
\(b^2u\). Its coefficient cannot be a polynomial in (7).
In fact the following degree-four linear functional (where
\([m]\) is extraction of a monomial coefficient in \(a,b,s,u\))
vanishes on
\(x^4,x^2 e,x^2 f,e^2,ef,f^2,xau,xabs,xbu,abu\), and is
\(1\) on \(b^2u\):
\[
 L_4=-[bs^3]-2[as^3]+[abs^2]+2[a^2s^2]-[a^2bs]-[bsu]+[b^2u].
\]
Those ten monomials span the degree-four subspace generated
by (7). All observations are homogeneous, so coefficients
of different degrees cannot rescue a polynomial expression.

Even supplying all repeated observations through four does
not yield a polynomial expression of the order-five centre
triplication \(b^3u\). For a short verification let \(B_d\)
denote the degree-\(d\) span of the pattern monomial orbit
sums for this graph. Its bases, obtained by grouping
multiplicity vectors by their induced coloured types, are:
\[
\begin{array}{c|l}
1 & x\\
2 & a^2+b^2+s^2-2u,\ f,\ e\\
3 & a^3+b^3+s^3-3su,\
    a^2b+a^2s+ab^2+as^2-2au+su,\
    b^2s+bs^2-2bu,\ bu,\ au,\ abs\\
4 & a^4+b^4+s^4-4s^2u+2u^2,\
    a^3b+a^3s+ab^3+as^3-3asu+s^2u-2u^2,\
    a^2b^2+a^2s^2-2a^2u+u^2,\\
  & b^3s+bs^3-3bsu,\ bsu,\ b^2s^2-2b^2u,\ b^2u,\
    a^2u+asu,\ ab^2s+abs^2-2abu,\ abu,\ a^2bs .
\end{array}
\]
One can obtain these lists by first deciding the number
of occupied vertices, then using the multiplicity partition
on that number of vertices; coefficients are one in the
original variables \(a,b,c,d\). The degree-five subspace
of the algebra generated through four is contained in
\(B_1 B_4+B_2 B_3\), since any homogeneous expression of
degree five in smaller generators can be split into degrees
\(1+4\) or \(2+3\) and each individual factor is already a
partial-isometry invariant. The linear functional
\[
 L_5=2[as^4]-[a^2s^3]+[b^3u]+[as^2u]-[ab^2u]
                  -[a^2su]+[a^2bu]+[bu^2]
\]
vanishes on the displayed \(1+4\) and \(2+3\) pair products
and takes the value \(1\) on \(b^3u\). These are direct
coefficient checks, also replayed independently.
Thus the squarefree algebra can be strictly smaller than
its weak normalization even for a two-colour cotree, and
finite exact point identification alone does not give
denominator-free polynomial completion. These obstructions
are identities on the raw weight cone with independent
variables, not claims about a localization or the relation
\(a+b+s=1\) on the probability simplex.

## 6. A sharp hereditary boundary and a field-dependent four-site obstruction

The conclusion is exact for hereditary classes with no rainbow
triangle. A pair-coloured set is a **Gallai colouring** here if
every triangle uses at most two colours. For such a set \(X\)
the following are equivalent:

1. \(X\) is a symbolic cotree.
2. Each of its induced subspaces is identifiable, for all
   strictly positive real weights, from the squarefree table
   through its support size.

In particular, among two-colour simple graphs the corresponding
hereditary class is exactly the cographs. Equivalently one may
fix the ambient geometry \(X\) and allow zero weights, asking
for identification of the nonzero weighted induced geometry.
The qualifier about induced subspaces or zero weights is
needed; a non-cotree with full positive weights is not ruled out
merely because it contains an obstruction on a proper subset.

Here is the new obstruction. Give an induced four-vertex path
one colour on its three path edges and a different colour on the
three nonedges, with positive weights \((a,b,c,d)\) in path order.
All elementary symmetric functions of the four weights are
known from the totals in (1). In addition to them the only
independent entries are the edge-pair and two-edge-triple sums
\[
                    ab+bc+cd,\qquad bc(a+d).
\]
Indeed, at order two there are just the edge and nonedge
patterns, and at order three there are two three-site
two-edge paths and two one-edge triples. Order four is the
single whole pattern.

Let
\[
 a=(T+x)^{-1},\quad d=(T-x)^{-1},\quad
 b=(T+y)^{-1},\quad c=(T-y)^{-1}.
\]
Compare \((a,b,c,d)\) to \((c,a,d,b)\). They have the same
multiset. Their connected-triple contributions agree by
\(1/a+1/d=1/b+1/c=2T\), since this is equivalent to
\(bc(a+d)=ad(b+c)\). The edge-pair difference is
\[
 (a-d)(b-c)+(bc-ad)
       = \frac{4xy+y^2-x^2}{(T^2-x^2)(T^2-y^2)}.               \tag{8}
\]
With \(y=1,\ x=2+\sqrt5,\ T=6\) all four weights are positive
and distinct, and the difference is zero. Dividing each
profile by their same total preserves all equalities.
The only path automorphisms are the identity and reversal;
neither carries these profiles to one another.
This is also a collision for the full exact unlabelled
Bernoulli induced-subset laws: the two equal weight
multisets, read as odds, give the same empty probability
\(\prod_i(1+w_i)^{-1}\).
No equality of all repeated iid observations is asserted.

This four-site obstruction has a precise dependence on the
field of allowed positive weights. Over any subfield
\(K\subseteq\mathbb R\), it occurs if and only if
\(\sqrt5\in K\).
For necessity, if two assignments have the same observations,
their weight multisets agree by the full elementary polynomial.
If their centre pairs as multisets agree, the only nontrivial
remaining arrangement up to reversal swaps one pair relative
to the other; the two edge sums differ by
\((a-d)(b-c)\). Equality forces a repeated endpoint or
centre weight and then the two paths are isometric.
If the two centre pairs differ but share one entry, name
the entries to compare centre pairs \((b,c)\) and \((a,c)\),
without loss of generality since only the centre pair matters here. The two connected-triple sums
differ by \(cd(b-a)\), so cannot agree. The remaining case
interchanges both pairs. Orient the new centres as \((a,d)\).
The new orders are \((b,a,d,c)\) and \((c,a,d,b)\).
The connected-triple equality in either case gives the common
reciprocal sum and hence the representation by \(T,x,y\)
above, in \(K\). In the first order edge equality reduces to
\(bc=ad\); the triple equality then gives \(a+d=b+c\), so the
centre pairs were the same multiset. In the second order
(8) forces \(x^2-4xy-y^2=0\). If \(y=0\) then \(x=0\) and
again the pairs coincide. Otherwise \(x/y=2\pm\sqrt5\).
Sufficiency is the positive example already given. Thus
rational point separation does not imply real point
separation, even in this smallest obstruction. There is not even
a uniformly continuous inverse on the positive rational probability
profiles for this geometry: approximate the four distinct real
weights in the collision by a normalized rational multiset, and
make the same two assignments. Their observations approach one
another, while their quotient weight distance stays bounded
away from zero.

To finish the hereditary assertion, the unweighted
Böcker–Dress criterion [BD, (U1)–(U2) and Theorem 2.1
in the cited exposition] says that a pair-colour geometry
admits a symbolic cotree exactly when there is no rainbow
triangle and no bichromatic four-point pattern with one
colour precisely on a path and the other on its nonedges.
The latter is exactly the displayed obstruction, which can
be used on its own induced subspace or by assigning zero to
all other sites. The positive direction is §2 and the
heredity of symbolic cotrees. This uses the classical
unweighted forbidden configuration; what changes is its
role as an exact squarefree weighted-law obstruction.
Without the no-rainbow hypothesis, the characterization
is not asserted: for example a rainbow triangle itself has
its three products separately visible and is identifiable
for positive weights.
