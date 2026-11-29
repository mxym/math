# Explicit short direction menus by finite-degree specialization

A generic direction theorem in finite-point tomography can be made
explicit without constructing algebraically independent real numbers.
Finite fiber patterns need only a bounded test of polynomial
nonvanishing. A deterministic menu whose entries are sums of square
roots of small primes passes every such test at once. We also give a
purely dyadic menu and, for each ambient dimension, a single effective
sequence whose appropriate prefixes determine every probability law
with a prescribed small atom cap even against arbitrary alternatives.

## 1. Exact statements and scope

Fix an ambient dimension \(d\ge 2\) and a list length \(m\ge 1\). The
linear view with normal \(v_i\ne 0\) is \(x\mapsto v_i\cdot x\). Write
\(\mathcal A_n\) for the probabilities on \(\mathbb R^d\) supported
on at most \(n\) points, allowing arbitrary positive real weights.
A menu is one-sided determining at cap \(n\) if equality of every
projected law between an element of \(\mathcal A_n\) and any
probability on \(\mathbb R^d\) implies equality of the laws.

Here are two deterministic finite menus, each with first coordinate
\(1\) in every direction. Order the \(s=m(d-1)\) remaining entries
by direction and then coordinate. Let \(b\ge2\) be a bound on the
number of labeled sites in the tests below, and \(p_1<p_2<\dots\)
be the primes. Set
\[
 r=\lceil\log_2 b\rceil,\qquad
 z_j=\sum_{\ell=1}^{r}\sqrt{p_{(j-1)r+\ell}},\quad 1\le j\le s.
 \tag{1}
\]
All roots are positive. Alternatively take
\[
 N=db,\quad B=2^{1+N\lceil\log_2(N+1)\rceil},\qquad
 z_j=B^{-b^{j-1}}.                                           \tag{2}
\]
Both menus have the same rank, in every linear fiber-pattern test
on at most \(b\) labeled sites and after any specified set of
coordinate equality rows is added, as a generic menu of the same
length. The tests are defined in §2. Here and below generic means
outside the zero set of a nonzero real polynomial on the full space
of direction entries. In particular:

* With \(b=2n\), both menus separate size-\(n\) multisets exactly
  when a generic menu of length \(m\) does.
* With \(b=n+1+m(n-1)\), both are one-sided determining at cap \(n\)
  exactly when a generic menu of length \(m\) is. In particular this
  proves a generic yes/no law for the one-sided question.

For high enough \(m\), the smaller bound \(b=2n\) also suffices for
one-sided determination. For each \(d\) there is a single explicitly
specified infinite sequence, either of the form (1) in blocks or of
the form (2) in blocks, such that for every \(n\) a prefix of
\(O(d\log(2n)\log\log(4n))\) directions is one-sided determining at
cap \(n\), with an absolute implicit constant. In the radical
sequence each nonfirst coordinate used in the certified prefix has
\(O(\log(2n))\) square-root summands, algebraic degree at most
\(2\max(2,n^2)\), and radicands of bit length
\(O(\log(2d)+\log\log(4n))\). The prefix of radical expressions is
constructible deterministically in time polynomial in \(d\) and
\(\log(2n)\). These are bounds for written lists of radical
expressions, not for exact computations in their entire compositum.
The dyadic output, when expanded into ordinary rational
numerator/denominator pairs, has quasipolynomial bit length for
fixed \(d\) at this choice of prefix length. Neither bound asserts
short ordinary rational directions or a small inverse condition
number.

This gives a simple explicit construction in the literal sense of
the direction-list question in [LS, §7]. It does not reduce the number
of directions to \(O(d\log n)\), resolve Holub's prescribed arithmetic
progression of slopes, or rule out exceptional successful menus
when generic ones fail.

## 2. Fiber patterns and their generic ranks

For sites labeled \(1,\ldots,t\), with \(t\le b\), let a fiber
pattern be one partition \(\mathcal P_i\) of the labels for each
view \(i\). A realization imposes
\[
 v_i\cdot(x_a-x_c)=0\quad
       \text{whenever \(a,c\) are in the same block of \(\mathcal P_i\)}.
 \tag{3}
\]
There is no inequality between different blocks. For each block
use only the equations from a designated center label to its other
labels. These equations imply all of (3) and give at most \(t-1\)
rows for each direction. Also allow arbitrary extra, fixed
coordinate equality rows \(x_{a,h}-x_{c,h}=0\), with \(1\le h\le d\).
Every entry of the resulting matrix is \(0,\pm1\) or a signed
direction variable. For any square minor the determinant is a
polynomial with integer coefficients, separately homogeneous in
each direction's coordinates, of degree in that direction equal
to the number of its rows used (when the polynomial is nonzero).
In particular this direction's degree is at most \(b-1\).
The sum of absolute coefficients is at most \((db)!\) by the
determinant expansion. Setting the first coordinate of every
direction to \(1\) cannot turn a nonzero such minor into the zero
polynomial: its degree in that direction is fixed, so the discarded
exponent is recovered uniquely from the exponents of the remaining
coordinates. Thus every nonzero minor in the normalized chart is
a nonzero integer polynomial of coordinatewise degree at most
\(b-1\) and with the same coefficient bound. Constant rows cause
neither a loss of homogeneity nor an additional degree.

There are finitely many row patterns and minors. The maximum possible
rank for each pattern is attained off the zero set of the product
of all its nonzero minors; doing this for all patterns gives a single
generic set, not just a separate probability-one event for each
geometric input. It suffices for our construction to make every
nonzero normalized minor nonzero.

We will also use the identical observation for ordinary multiset
matching equations. At each of \(m\) directions, equality of the
sorted projections of \(n\) points with another \(n\) points permits
one permutation matching the projected labels. Its matching edges
are disjoint pairs among \(2n\) labels, hence a special case of (3).
For a fixed tuple of permutations its kernel consists of all pairs
of labeled configurations that agree in these chosen matches.
The pair represents the same multiset precisely in the union,
over all global matchings, of the coordinate equality subspaces
of those matchings. A linear space over an infinite field is
contained in a finite union of linear subspaces if and only if
one of them contains it. For example, when none contains it,
choose on the given space a nonzero linear form vanishing on
each intersection; their product cannot vanish on the entire
space. Containment in any one matching subspace is tested by
whether adding its coordinate equality rows leaves the rank
unchanged. This is the criterion of [LS, Lemma 2.7], which here
uses only matrices covered by the same finite bounds. It allows
repeated sites within a multiset.

## 3. Explicit evaluation of every bounded minor

### 3.1. Independent small-prime square-root blocks

For distinct rational primes \(p_1,\ldots,p_u\), the multiquadratic
field generated by their positive square roots has the rational
basis
\[
 \left\{\prod_{a\in S}\sqrt{p_a}:S\subseteq\{1,\ldots,u\}\right\},
 \tag{4}
\]
and all sign changes of the radicals are field automorphisms.
Here is an induction. Assume this for \(u-1\), and suppose
\(\sqrt{p_u}\) is already in the previous field. Every previous sign
change sends it to either itself or its negative, because its square
is \(p_u\). The simultaneous eigenspaces of the sign changes are
the distinct one-dimensional lines spanned by the basis (4) for
the earlier primes: comparison of coefficients under each generator
proves this immediately. So \(\sqrt{p_u}\) is a rational multiple
of a product of previous radicals. Squaring contradicts the odd
\(p_u\)-valuation of \(p_u\). Thus the quadratic extension doubles
the degree. In the representation \(a+b\sqrt{p_u}\), the old
automorphisms extend by acting on \(a,b\) and fixing \(\sqrt{p_u}\);
one may also change the sign of the new root. This proves the claim.

The \(2^r\) signed sums in any single block in (1) are distinct by
linear independence of the individual radicals. The automorphisms
of that block give \(2^r\) distinct conjugates of \(z_j\); its field
has degree \(2^r\). Consequently \(z_j\) generates the block field
and \(1,z_j,\ldots,z_j^{2^r-1}\) is a rational basis for it. Products
of the individual bases across the disjoint blocks form a basis of
the full field: using (4), multiplication of the separate block
bases is the tensor product of invertible rational changes of basis,
with no overlap of prime indices. In particular the monomials in
\(z_1,\ldots,z_s\) of coordinatewise degree \(<b\) are independent
over \(\mathbb Q\). Formula (1) therefore preserves **all** the
nonzero minors simultaneously. This is finite-degree independence,
not algebraic independence of the \(z_j\).

The radical menu may be placed in any given open box of normalized
coordinates without losing this conclusion. If \((a_j,c_j)\) are
rational intervals and \(P\) is the largest prime in the list, choose
\[
 z'_j=a_j+\frac{c_j-a_j}{2rP}\,z_j .
\]
Since \(0<z_j\le r\sqrt P\), the new coordinates lie in the box.
The change is an invertible rational affine change in each
coordinate, which preserves nonzero polynomials and their individual
degree bounds. This freedom is not a quantitative distortion claim.

### 3.2. A rational alternative and the limit of full-box tests

The substitution \(Z_j=B^{-b^{j-1}}\) sends a monomial with exponent
vector \(\beta\in\{0,\ldots,b-1\}^s\) to \(B^{-\sum_j\beta_j b^{j-1}}\).
The base-\(b\) encoding distinguishes the exponents. For a nonzero
integer polynomial \(F\) in this box let \(e_0\) be the smallest
coded exponent with nonzero coefficient. After multiplying the
evaluation by \(B^{e_0}\) the constant term has absolute value at
least \(1\), and the sum of absolute values of all other terms is
at most \(\lVert F\rVert_1/B\), where \(\lVert F\rVert_1\) is the
sum of absolute coefficients. For every minor this is \(<1\)
because \(B>(db)!\). Thus (2) is exact, with no search for a good
sample. As a formula its powers can be stored in binary; the largest
expanded denominator has \(1+b^{s-1}\log_2 B\) bits. This is the
classical Kronecker coding of exponents and a leading-term domination
argument, applied only after bounding the relevant minors.

There is a reason not to promise an ordinary polynomial-height
rational menu by preserving *every* polynomial in the degree box,
even if the coefficients are restricted to \(\{0,\pm1\}\). Suppose
all rational coordinates have numerator and positive denominator
of absolute value at most \(2^H\), and put \(L=b^s\). After multiplying
by the single denominator \(\prod_j b_j^{\,b-1}\) (where \(b_j\)
denotes the \(j\)-th denominator), the \(L\) monomial evaluations
are integers of absolute value at most \(2^{H s(b-1)}\). If every
nonzero \(\{0,\pm1\}\)-coefficient polynomial in the box were
nonzero, then all \(2^L\) subset sums of these integers would be
distinct. They lie in an interval of length at most
\(2L\,2^{H s(b-1)}\). Thus
\[
 H\ \ge\ \frac{L-\log_2 L-2}{s(b-1)}.                       \tag{5}
\]
Likewise any algebraic tuple with no rational polynomial relation
in the box requires a joint field of degree at least \(b^s\),
just by linear independence of the monomials. These are obstructions
for the full-box evaluation strategy, **not** lower bounds for
direction menus or for these particular determinant polynomials.

## 4. Arbitrary weights and arbitrary competitors

Fix finite positive and negative label counts \(a,c\ge1\). A
weighted witness for failure with distinct sites is equivalent to
two independent conditions on a pattern (3). The geometric condition
is that its kernel is not contained in any of the pairwise collision
subspaces \(x_u=x_v\), \(u\ne v\); equivalently a realization with all
sites distinct exists. This is decided by the rank tests in §2,
adding the \(d\) coordinate equalities for that pair. The mass
condition is that there are positive weights on the designated
positive and negative labels, with both total weights \(1\), such
that the positive and negative weight totals in each block agree. Those equations
have only rational coefficients, independent of the directions.
If feasible over the reals, they have a rational solution with
strictly positive weights: rational points are dense in their
nonempty rational affine solution space, and positivity is open
there. For the reverse implication, different blocks may acquire
the same projected value in the geometric realization, but merging
their zero-net-weight sums preserves zero. This is why no strict
comparisons between distinct blocks are needed. For algebraic or
rational directions a distinct realization, when it exists, can
also be taken in the field of the directions, using the same
finite-union argument in the solution space over that infinite field.

To reduce an arbitrary alternative to finite label counts, if the
stacked observation map is not injective, two distinct Dirac laws
already witness failure. Otherwise, for fixed \(\mu\in\mathcal A_n\)
put \(S_i=\operatorname{supp}((v_i\cdot)_\#\mu)\).
Any probability with the same observations is supported on the
finite set of sites with all coordinates in the corresponding
\(S_i\), because the stacked map is injective and there are only
finitely many such coordinate tuples. The feasible nonnegative
masses there form a compact polytope. Its equality matrix has
rank at most \(1+\sum_i(|S_i|-1)\le M:=1+m(n-1)\): the sum of
the incidence rows for each view is normalization. An extreme
point has at most \(M\) positive coordinates, since otherwise its
positive columns have a nonzero linear dependence that gives a
two-sided feasible perturbation. If the polytope contains a
different law from \(\mu\), then some extreme point is different
from \(\mu\). Cancel the common mass between these two finite laws,
and normalize the two remaining equal, positive total masses.
They now have disjoint supports, one of size at most \(n\), the
other of size at most \(M\), and the same observations. Conversely
any such pair witnesses failure against an arbitrary competitor.
Together with the pattern test this proves the one-sided yes/no
law and the exact finite specialization with \(b=n+M\), including
the common-kernel case. It gives no efficient enumeration of all
patterns.

## 5. A single certified sequence in each dimension

The pinning theorem in [O, §§3–4] provides the following more
economical input for the large-\(m\) regime. If
\[
 m\ge 2d\,\Big\lceil 4\log(2n)\log(4\log_2(2n))\Big\rceil,
 \tag{6}
\]
where the unmarked logarithms are natural, then a menu that avoids the
nonzero pinning determinants on at most \(2n\) vertices is one-sided
determining at cap \(n\). The stack is injective by the two-site rank test, so any exact
competitor is finite as in §4. To explain the \(2n\), an alternative
with at least \(n\) sites outside the target's support allows us
to take \(n\) such sites and all target sites; each resulting
partition uses at most as many classes as there are target sites,
so at least half the labels are lost by merging. If there are fewer
outside sites, cancel common mass and use the nonzero signed support,
on which no projection fiber is a singleton. Both cases give
partitions on at most \(2n\) labels, with at least half lost to
merging for every color. [O, §3] finds \(d\) spanning trees on a
common subset using disjoint sets of colors. The square geometry
system makes their sites coincide whenever its determinant is
nonzero. The determinant is not identically zero because one can
assign the colors of the \(h\)-th tree to the \(h\)-th coordinate
vector, giving a block diagonal spanning-tree system after fixing
one site. This is the Hair–Sahai/Lester–Sørensen pinning argument,
with partitions as in [O]. In any one color, the used edges lie in a single tree and therefore
form a forest, with at most one fewer rows than vertices. The degree
and coefficient argument of §2 applies verbatim to these forest
rows instead of block-center rows, and to the injective stack test
on two sites. Deleting a fixed vertex's columns does not change
the bounds. In particular §§2–3 preserve every required nonzero
determinant.
No arbitrary-competitor label bound larger than \(2n\) is used in
this construction.

Use stages \(j=0,1,2,\ldots\), with capacity \(n_j=2^{2^j}\).
At stage \(j\) take
\[
     b_j=2n_j,\qquad  m_j=2^{j+4}d(j+3).
\]
Use (1) with the next unused consecutive primes for this stage's
nonfirst coordinates, or separately use (2) with the stage's
parameters. The length \(m_j\) is at least the right side of (6) at
\(n_j\): use
\(\log(2n_j)<2^{j+1}\) and
\(\log(4\log_2(2n_j))<j+3\), and the integer bound
\(2^{j+3}(j+3)\) on the ceiling. The block for this stage is
one-sided determining on its own at cap \(n_j\). Let \(j(n)\)
be the least \(j\) with \(n_j\ge n\). For \(n\ge1\) the prefix
through \(j(n)\) works because containing a determining block
suffices. Its length is at most \(2^{j(n)+5}d(j(n)+3)\) by summing
a geometric series. When \(j(n)>0\), \(n_{j(n)}=n_{j(n)-1}^2<n^2\);
when \(j(n)=0\) the capacity is \(2\). This gives the claimed
prefix and individual degree bounds; for (1) the degree is exactly
\(2^{r_j}=2n_j\) with \(r_j=1+2^j\).

The prefix uses \(O(d^2\log^2(2n)\log\log(4n))\) primes, since each
stage uses \(m_j(d-1)r_j\) of them. From the elementary prime bounds,
for example [RS, (3.13)], the first \(u\) primes are \(\le C(1+u)^2\)
with an absolute constant. A sieve thus writes all radicands and
all radical expressions in time polynomial in \(d\) and
\(\log(2n)\); this is a complexity bound for generating the list
itself, not for reconstructing sites or doing arithmetic on
arbitrary expressions in the full field. For the dyadic sequence
the expanded bit size on a stage is at most \(m_j d\) times
\(1+(b_j)^{m_j(d-1)-1}\log_2 B_j\), with \(B_j\) from (2).
Summing up through \(j(n)\) has, for fixed \(d\), logarithm
\(O_d((\log(2n))^2\log\log(4n))\). In particular this is an explicit
rational construction, but with only a quasipolynomial bound on its
ordinary output length.

The statements are about real linear directions and exact
projections. For unique one-sided menus, [O] additionally gives a
Wasserstein comparison with some finite constant uniform over all
exponents; no useful bound on that constant for these menus is
implied here. All that has been transferred is the finite rank
profile needed for exact uniqueness.
