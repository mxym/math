# Weighted cyclotomic folding and the Amou–Väänänen independence test

## 1. Statement

Let \(b\ge2\) and \(\tau\ge1\) be integers. Write \(\phi\) for
the substitution \(\mathbf z\mapsto \mathbf z^b\), fixing the
coefficient field. Work in characteristic zero. A binomial label is
a finite signed product
\[
         A(\mathbf z)=\prod_\ell(1-\mathbf z^\ell)^{E_\ell},
   \qquad \ell\in\mathbb Z_{\ge0}^s\setminus\{0\},\
   E_\ell\in\mathbb Z ,
\]
as a written factor list. Its normalized weighted formal product is
\[
    F_A(\mathbf z)=\prod_{j\ge0}A(\mathbf z^{b^j})^{\tau^j},
         \qquad F_A=A\,\phi(F_A)^\tau .                        \tag{1}
\]
All labels have value 1 at the origin. The infinite product is
formal, defined in each finite degree; the displayed recurrence
also uniquely determines it by increasing total degree.

On each ray let \(\mathbf v\) be its primitive nonnegative vector.
Write each exponent as \(\mathbf v\,m\), and then \(m=s_0 b^h\)
with \(b\nmid s_0\). Form the following finite rational column:
\[
                  C_A(\mathbf v,s_0)
                         =\sum_{h\ge0}\tau^{-h} E_{\mathbf v s_0 b^h}.
                                                                  \tag{2}
\]
Missing exponents have coefficient zero, and terms that cancel
are removed. In particular there is no factorization of \(m\)
in this definition.

**Theorem A (weighted fold).** The kernel of (2) is exactly the
set of labels of the form \(R/\phi(R)^\tau\) for a rational
function \(R\) regular at the origin with \(R(0)=1\). The same
test works even if an arbitrary rational function over an
algebraic closure is offered without that normalization: it
admits a normalized solution of this form if it admits any
up to a constant factor. When the signature vanishes, the
normalized solution is a signed product of the same binomial
types with a polynomial-bit factor list. Among a collection of
products (1), algebraic independence is equivalent to rational
column independence of (2). More generally the kernel lattice
of this column matrix gives every Laurent binomial relation
(up to the computed rational factors), and those relations
generate the full Laurent defining ideal. All these calculations
take deterministic polynomial bit time on the written binomial
factor lists, including multiple variables and binary \(b,\tau\).

For the exact question in [AV], \(s=1\), with
\(A_{k,\ell}(z)=\Phi_\ell(z^k)\), taking \(\Phi_1(z)=1-z\).
The two finite index sets \(K_0,L_0\) consist of positive
integers. The original question after their Lemma 3.3 asks for
a necessary and sufficient criterion for their labels to be
multiplicatively independent modulo
\[
 \mathcal H_\tau=\{R(z)/R(z^b)^\tau:R\in\mathbb C(z),\ R(0)=1\}.
\]
Their sufficient condition assumes \(k,\ell\) all relatively prime
to \(b\) and distinct \(k\ell\). Their explicit example at
\(b=2\) is outside the former hypothesis. We allow all indices.

**Theorem B (exact cyclotomic test).** For the fixed \(b,\tau,K_0,L_0\)
define the column with rows \(s_0>0,\ b\nmid s_0\) by
\[
 C_{k,\ell}(s_0)=\sum_{\substack{a\mid\ell,\ h\ge0\\ ka=s_0b^h}}
                         \mu(\ell/a)\tau^{-h}.                 \tag{3}
\]
Then the answer to the Amou–Väänänen question is exactly
\(\operatorname{rank}_{\mathbb Q} C=|K_0||L_0|\).
Equivalently their weighted products have that full
transcendence degree over \(\mathbb C(z)\); for any
rank deficiency its integer kernel gives all multiplicative
relations with rational right sides. This holds at every
common positive integer weight, including when some products
\(k\ell\) coincide or indices share factors with the radix.
Given the prime factorizations of the entries of \(L_0\) only,
the rank and integer-kernel test is deterministic polynomial
bit time **without enumerating those divisors**. One can moreover
compute a single nonzero rational polynomial whose positive
reciprocal-integer roots are exactly the weights at which the
rank drops below its generic value. The fixed-weight criterion
requires no factorization of any \(k\) or \(b\); without supplied
factor lists it is still an exact finite criterion, not a claim
of unconditional polynomial time in the compressed integer
indices. We do not address algebraic specializations \(z=\alpha\)
or the separate quantitative question in [AV, §4].
Section 7 also gives the complete unstretched relation lattice
and resolves [BV, Problem 1.4].

## 2. Rational weighted telescoping

Over an algebraic closure in the Laurent polynomial ring,
a primitive binomial \(\mathbf z^\mathbf v-\zeta\), \(\zeta\ne0\),
is irreducible: an integral unimodular change of torus variables
makes \(\mathbf z^\mathbf v\) one variable. Distinct oriented
primitive directions give nonassociated primes. At a primitive
\(d\)-th root on this direction the valuation of a label is
\(\sum_{d\mid m}E_{\mathbf v m}\). This map from exponent lists
is injective, by picking the greatest index under divisibility
from a finite nonzero list and a root of that order.

Suppose \(A\) has the divisor of \(R/\phi(R)^\tau\) for some
nonzero arbitrary rational \(R\). Retain as eligible primes the
primitive binomials at roots of unity along the directions in
\(A\). The power-map pullback of an eligible prime has only
eligible factors. Conversely if \(\phi(U)\) has a factor
\(\mathbf z^\mathbf v-\zeta\) of this type, set the corresponding
torus coordinate to \(\zeta\). On the other variables the
power map is injective in the Laurent polynomial ring, so
\(U\) vanishes when the first variable is \(\zeta^b\). This
gives an eligible factor of \(U\). Thus factors outside those
directions or outside torsion cannot migrate into the eligible
sector or vice versa.

In the complement, remove all eligible primes from \(R\).
The remaining rational Laurent numerator/denominator, chosen
coprime, would have to have divisor equal to \(\tau\) times its
pulled-back divisor. Coprimality survives a finite torus map:
a common hypersurface would map to a hypersurface in the
original common zero locus, as finite maps preserve dimension
of the image of a closed subset. Consequently its numerator
and denominator each associate with their own pullback raised to
\(\tau\). The convex hull of monomial exponents scales by
\(b\tau\) in the latter operation and translates under association.
Since \(b\tau>1\), all widths must be zero and these are only
Laurent units. There was no complementary divisor.

On an eligible primitive direction write \(r(\zeta)\) for the
integer valuation of \(R\). The valuation of \(A\) at \(\zeta\)
is
\[
                         r(\zeta)-\tau r(\zeta^b).             \tag{4}
\]
It depends only on the order. Subtract this formula after any
automorphism of the torsion group: the difference \(D\) of the
\(r\)'s has finite support and satisfies
\(D(\zeta)=\tau D(\zeta^b)\).
For \(\tau>1\), following \(\zeta\mapsto\zeta^b\) in its finite
cyclic group eventually reaches a cycle. Integer multiplication
by \(\tau\) around that cycle forces zero, hence zero at the
original \(\zeta\). For \(\tau=1\) the iterated preimages of any
fixed root have unbounded cardinality, so a nonzero value
contradicts finite support. Automorphisms of the torsion
group are transitive on the primitive roots of each fixed
order. For example extend a unit modulo that order to units
in each primary root group. Thus \(r\) depends only on the order.

By descending inversion of the divisor sums over the finitely
many relevant orders and their divisors, that divisor is
written by integer exponents \(r_{\mathbf v,m}\) on the same
binomial types. This inversion is used only for existence;
the bit algorithm need not enumerate those divisors. The
resulting \(R_0\) has \(R_0(0)=1\). The only possible residual
unit in \(R/R_0\) is \(c\mathbf z^\gamma\), whose contribution
to the supposed quotient has coordinate valuations
\((1-b\tau)\gamma_i\). The label has zero such valuations,
so \(\gamma=0\). If the original gauge equation holds exactly,
its constant factor automatically has \(c^{1-\tau}=1\);
normalization gives the same label. More generally equality
of divisors gives equality of the normalized values at the
origin. This proves necessity of a normalized binomial gauge.

Since \(\phi\) multiplies the exponent index by \(b\), the
exact equality in the now injective binomial dictionary on
each chain is
\[
                     E_h=r_h-\tau r_{h-1},\qquad r_{-1}=0 .
\]
Prefix summation gives \(r_h=\sum_{j\le h}\tau^{h-j}E_j\).
Beyond the final nonzero \(E_H\), finite support is possible
exactly when \(r_H=0\), or (2) is zero. If so the prefix gives
the normalized rational gauge, proving sufficiency. These
rules are the weighted version of the split unweighted
binomial observability construction [F]. Dividing integers
successively by \(b\), and forming the relevant
\(O(\log m)\) powers of \(\tau\), are bit-polynomial,
including output sizes and binary signed multiplicities.
No rational-function expansion of the gauge is necessary.

## 3. Relations of formal products

If \(A=R/\phi(R)^\tau\) with normalized \(R\), then \(F_A=R\).
Indeed the normalized quotient \(F_A/R\) equals its pulled-back
\(\tau\)-th power. A lowest positive-degree nonconstant term,
if present, would have degree less than the least possible
nonconstant degree of that pullback. This is impossible.
Multiplicative products and quotients of (1) correspond exactly
to products and quotients of their labels, with the same
\(b,\tau\).

In one variable use [AV, Theorem 1 in the accepted version,
Theorem 1.1 in the published version]. It says that the products
(1) associated with rational unit labels are algebraically
independent if and only if the labels are multiplicatively
independent modulo the rational weighted gauges. This classical
qualitative reduction is imported, not proved anew.

For several variables the same implication on the label class
here follows by a generic monomial specialization. Fix a finite
set of labels under consideration and consider their written
exponent vectors \(\ell\ne0\). Put \(z_i=z^{w_i}\) for positive
integers \(w_i\) all in \([W,2W]\). Consider a possible
collision
\(\ell\cdot w=b^j\ell'\cdot w\) of two one-variable
exponents in the same chain. Interchanging \(\ell,\ell'\)
allows \(j\ge0\); the ratio is at most
\(2\|\ell\|_1/\|\ell'\|_1\), so only finitely many \(j\)'s
are relevant, independently of \(W\).
If \(\ell\ne b^j\ell'\), this collision is a proper linear
hyperplane in \(w\). Avoid all such hyperplanes. A chain
genuinely present before specialization maps to a distinct
one-variable chain and its weights align: writing
\((s_0\mathbf v)\cdot w=s'_0 b^d\) replaces every position
\(h\) by \(h+d\) in that chain, multiplying its signature row
by the nonzero factor \(\tau^{-d}\). Thus all column relations
are unchanged.

If a nontrivial polynomial relation over the multivariate
rational function field were present for signature-independent
products, clear its denominators. In addition to the above
hyperplanes, avoid the finite list that identifies two exponent
vectors of one specified nonzero coefficient polynomial of
the alleged relation. For sufficiently large \(W\) such an
integer tuple exists: each proper linear hyperplane meets an
\(s\)-dimensional integer box in \(O(W^{s-1})\) points, whereas
the box contains \((W+1)^s\). Specialization is well-defined on
formal series because the weights are positive and commutes
with the powering in (1). This would give a nontrivial
one-variable relation for independent signatures, contradicting
the one-variable theorem. This is a proof of existence of
a specialization, not an algorithm requiring the unknown
relation as input.

The column images for a finite set of labels generate a finite-rank
free abelian subgroup of a rational vector space. Choose a basis
and Laurent monomial lifts in the \(F_i\)'s. The lifts have independent
signatures, so are algebraically independent. Every other \(F_i\)
is a monomial in those lifts times the rational gauge obtained
from the difference of exponent vectors. In particular the
transcendence degree is the rational rank of the columns.
An integer relation lattice basis yields the corresponding
rational gauges by §2; these binomials identify all Laurent
monomials within a lattice coset. Monomials from distinct
cosets are linearly independent over the rational base
since they are distinct Laurent monomials in algebraically
independent lifts, multiplied by nonzero rational factors.
Thus a Laurent polynomial relation is generated by the
computed binomials. This requires the Laurent ring; for a
polynomial-only ideal one would have to saturate by the
variables before this assertion. Integer kernel bases are
computed from the rational matrix by clearing denominators
and standard polynomial-bit integer normal forms [KB].
The number of output terms and their written sizes are
polynomial for input as binomial factor lists.

## 4. The cyclotomic criterion

The normalized cyclotomic Möbius identity, including
\(\Phi_1(z)=1-z\), is
\[
                 \Phi_\ell(z^k)
                     =\prod_{a\mid\ell}(1-z^{ka})^{\mu(\ell/a)}.
\]
For \(\ell>1\) the signs in the usual identity cancel because
\(\sum_{a\mid\ell}\mu(\ell/a)=0\). For \(\ell=1\) this is
the stated normalization. Substitution into (2) is exactly (3).
An integer combination vanishes precisely when its product
is in \(\mathcal H_\tau\) by §2, so rational column
independence is the desired condition. In particular the
source example \(b=2,\ K_0=\{1\},\ L_0=\{1,2\}\) has the
two columns \(e_1,\ (\tau^{-1}-1)e_1\), giving the relation
with coefficients \((\tau-1,\tau)\). The condition does not
identify independence with distinct top products even in
the relatively prime case: \(b=5,\ K_0=L_0=\{2,3\}\) gives
the independent columns
\[
           e_4-e_2,\quad e_6-e_2,\quad e_6-e_3,\quad e_9-e_3,
\]
although top product 6 occurs twice. The weight can matter:
at \(b=2,\ K_0=\{1\},\ L_0=\{1,6\}\), the two columns are
\(e_1\) and \((1-\tau^{-1})(e_1-e_3)\). They are independent
exactly when \(\tau>1\). These examples are obtained directly
from the signature and do not rely on numerical evaluation of
the infinite products.

## 5. A Gram matrix with no divisor enumeration

For column indices \(i=(k_i,\ell_i)\), \(j=(k_j,\ell_j)\)
write \(M_i=k_i\ell_i\) and \(M_j=k_j\ell_j\). The references
\(L_0\) in what follows are the index set, not a degree
bound. We compute the Gram entry
\(\sum_{s_0}C_i(s_0)C_j(s_0)\) without listing the row set.
Allow all \(h,h'\ge0\) with \(b^h\mid M_i,\ b^{h'}\mid M_j\),
and set
\[
 x=M_i/b^h,\quad y=M_j/b^{h'},\quad
 g=\gcd(x,y),\quad \alpha=x/g,\quad\beta=y/g .
\]
For the corresponding pair of powers in (3), put
\(u=\ell_i/a\), \(v=\ell_j/a'\) for the two Möbius arguments.
They give the same core precisely when
\(x/u=y/v\) is an integer not divisible by \(b\).
Since \(\gcd(\alpha,\beta)=1\), equality says
\(u=\alpha w,\ v=\beta w\) for a positive integer \(w\),
and the core is \(g/w\).
This requires \(\alpha\mid\ell_i,\ \beta\mid\ell_j\) and
\[
           w\mid W=\gcd(\ell_i/\alpha,\ell_j/\beta,g),\qquad
           b\nmid g/w .
\]
If the divisibility on \(\alpha,\beta\) fails, or either
is not squarefree, the corresponding contribution is zero.

Otherwise
\(\mu(\alpha w)\mu(\beta w)=\mu(\alpha)\mu(\beta)\)
exactly when \(w\) is squarefree and coprime to \(\alpha\beta\),
and is zero in the other cases. For \(D\mid W\) let
\(D_\perp\) remove the prime factors dividing \(\alpha\beta\)
as well as their powers. There are \(2^{\omega(D_\perp)}\)
squarefree divisors left, since one chooses a subset of
the distinct primes. The condition \(b\nmid g/w\) excludes
precisely the divisors of \(g/b\) if \(b\mid g\), and excludes
none otherwise. Thus the contribution to the Gram entry from
\((h,h')\) is
\[
 \tau^{-(h+h')}\mu(\alpha)\mu(\beta)
    \left(2^{\omega(W_\perp)}
          -\mathbf1_{b\mid g}\,
                    2^{\omega(\gcd(W,g/b)_\perp)}\right),       \tag{4}
\]
omitting the second term when \(b\nmid g\).
Sum (4) over the listed powers. The formula counts ordered
pairs, including coinciding terms when \(i=j\).
It requires only given prime factors of \(\ell_i,\ell_j\),
since all squarefree and divisor tests after the raw gcds
concern divisors of these two integers. Neither \(k\) nor
\(b\) is factored. The number of \((h,h')\) pairs and every
binary size (including the power \(2^\omega\)) is polynomial
in the given indices. Rational rank and integer-kernel
calculations on the resulting finite Gram matrix recover the
same rank and kernel as \(C\): over the reals
\(v^{\mathsf T}C^{\mathsf T}Cv=\|Cv\|^2\), and the matrices
are rational. This compression computes the criterion and
named relation lattice. It does not assert that an explicit
list of binomial factors for every accompanying gauge remains
polynomial in the **compressed cyclotomic** input; §2's
output bound is in the written binomial factor lists.

## 6. Screening all weights at once

In (4) replace \(\tau^{-1}\) by an indeterminate \(X\).
This gives a polynomial Gram matrix \(G(X)\) with integer
coefficients and degree at most twice the largest chain height.
It has a polynomial-size representation from the same
compressed index factor lists. Let \(r\) be its generic
rank over \(\mathbb Q(X)\). Over that formally real field
sums of squares still do not cancel, so this is also the
generic rank of the direct folded columns. The coefficient
\(D_r(X)\) of \(Y^r\) in
\(\det(I+Y G(X))\) is the sum of the principal \(r\)-minors
of \(G(X)\). It is not identically zero: by Cauchy–Binet it is
the sum of squares of all \(r\)-minors of the direct, possibly
much larger, column matrix. Its real zeros are exactly
the real specializations where the rank drops. When \(r=0\)
use \(D_0=1\). This gives a single exact exceptional-weight
polynomial. In particular only finitely many positive integer
weights are exceptional, unless the generic rank is already zero
(in which case there is no rank drop). Lower elementary
determinant coefficients likewise give all transitional ranks.

These polynomial coefficients can be obtained by exact
bivariate evaluation and interpolation of that determinant
on an integer grid: its \(Y\)-degree is at most the written
column count, its \(X\)-degree at most that count times the
Gram degree, and evaluating at small grid coordinates and
taking determinants gives polynomial-bit intermediates.
The generic rank is the largest \(i\) with nonzero coefficient
of \(Y^i\). This calculation does not enumerate the direct
folded rows; the sum-of-squares identity is only a correctness
argument. For the target positive integer \(\tau\), evaluate at
\(X=1/\tau\). No assertion is required about locations of
nonreal zeros or independence at chosen algebraic arguments.


## 7. The full unstretched family and Bundschuh–Väänänen Problem 1.4

Let \(F_\ell=F_{\Phi_\ell(z)}\) at a fixed \(b,\tau\), allowing
every positive \(\ell\), and put \(G_m=F_{1-z^m}\).
The cyclotomic divisor factorization gives
\(G_m=\prod_{\ell\mid m}F_\ell\) and the weighted recurrence
gives \(G_m=(1-z^m)G_{bm}^{\,\tau}\).
Consequently for each \(b\mid m\) there is an explicit relation
\[
             (1-z^{m/b})
                  \left(\prod_{\ell\mid m}F_\ell\right)^{\tau}
                    =\prod_{\ell\mid m/b}F_\ell .              \tag{5}
\]
Together these generate every Laurent algebraic relation of
the whole family. In the binomial basis the corresponding
lattice generators are \(e_{m/b}-\tau e_m\), which are exactly
the images of the unit-vector gauges in the chain recurrence
of §2. Thus they generate the entire finite-support kernel
of (2). Cyclotomic factorization and its Möbius inverse
are inverse integral changes of basis on finite-support
exponent lists, and the Laurent ideal assertion follows from
§3 on the finite sets needed for any given relation.

The set of indices \(b\nmid\ell\) gives a transcendence basis
for the full family for every \(\tau\): its signature at
the \(b\)-free row \(\ell\) has coefficient 1 and all other
rows arise from proper divisors and have smaller index.
These columns are triangularly independent and span all
finite-row vectors over \(\mathbb Q\) by downward elimination.
Every remaining \(F_\ell\) is algebraic over their field.
At \(\tau=1\) it is in fact a Laurent monomial in those
functions times a rational factor, since the same triangular
elimination is integral and (5) has leading power one in the
new \(\ell=m\) factor.

This resolves the unstretched question of [BV, Problem 1.4].
For a prime \(b\), their \(T_b=\{\ell:b\nmid\ell\}\) already
equals their \(S_b\), so their Theorem 1.3 already gives the
affirmative answer. For a composite \(b\), their \(T_b\) is
all positive integers and is not an independence set: with
\(\tau=1,m=b\) the nontrivial relation (5) becomes
\[
                  \prod_{\substack{\ell\mid b\\\ell>1}}
                                  F_\ell=\frac{1}{1-z}.
\]
This applies despite each factor being individually
hypertranscendental by their Theorem 1.1. The explicit
transcendence basis above is larger than the relatively-prime
family \(S_b\) when \(b\) is composite. The result concerns the
functions, as in Problem 1.4, and not simultaneous values
or derivatives at algebraic points.

[BV] Peter Bundschuh and Keijo Väänänen, *Arithmetic properties
of infinite products of cyclotomic polynomials*, Bull. Aust.
Math. Soc. 93 (2016), 375–387,
[DOI 10.1017/S0004972715001550](https://doi.org/10.1017/S0004972715001550),
[publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DE71B6F97E493AE1AC3C277835C73F8E/S0004972715001550a.pdf),
especially p. 376 Theorems 1.1, 1.3 and Problem 1.4,
and §4 Remark 4.4.

[AV] Masaaki Amou and Keijo Väänänen, *Algebraic independence
of certain Mahler functions*, Archiv der Mathematik 111 (2018),
[DOI 10.1007/s00013-018-1196-7](https://doi.org/10.1007/s00013-018-1196-7).
[Accepted full text](https://oulurepo.oulu.fi/bitstream/handle/10024/24950/nbnfi-fe2019032810296.pdf?isAllowed=y&sequence=1):
equations (1)–(5), Theorem 1, Lemma 3.3 and the following Remark,
printed manuscript pp. 7–8. Their t-variable is our \(\tau\).

[F] [Folded binomial signatures for diagonal radix series](https://github.com/mxym/math/tree/2487f496483d03197e0036f82b9d8939402b740e/research/euclidean-tensor-geometry/theoretical-cryptography/folded-binomial-observability),
fixed unweighted companion, especially its §§2–4.

[KB] Ravindran Kannan and Achim Bachem, [Polynomial Algorithms
for Computing the Smith and Hermite Normal Forms of an Integer
Matrix](https://doi.org/10.1137/0208040), SIAM J. Comput. 8 (1979), 499–507.
