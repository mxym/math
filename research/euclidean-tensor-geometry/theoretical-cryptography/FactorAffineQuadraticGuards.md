# Find two affine quadratic guards in a quartic signed phase

There is a deterministic polynomial-time test, with an explicit
certificate, for whether a given *degree-four* Boolean phase admits
two fixed linear readouts such that **all four** affine fibres are
quadratic. If so, four signed Gaussian sums evaluate the supplied
observable exactly, at its actual physical normalization. The
search does not assume that these readouts are coordinates.
A separate polynomial linear-algebra test gives **all possible
one-direction extensions** of any currently valid quadratic
fibre subspace. This is not a general way to find a smallest
guard set, or a proof of \(P=BQP\).

## 1. Recover all possible two-readout spaces from the highest form

Let \(F:V=\mathbb F_2^n\to\mathbb F_2\) have degree exactly
four, given by its square-free algebraic normal form.
Write \(\Omega\in\bigwedge^4 V^*\) for its degree-four
homogeneous part, replacing each four-variable monomial
by the wedge of its four coordinate covectors.
This identification commutes with linear coordinate
changes: distinct-coordinate terms of degree four after
substitution have the corresponding determinant
coefficients modulo two. Repeated coordinates reduce
Boolean degree and cannot contribute to this part.

A **guard space** \(X\subset V^*\) fixes the responses of
a basis of \(X\); its fibres are all cosets of the
annihilator \(W=X^\perp\). If every fibre is quadratic,
then in any coordinate chart starting with the guards
each degree-four monomial includes at least two guard
coordinates. Indeed a free-coordinate monomial of
degree at least three would otherwise have a nonzero
coefficient as a Boolean function of the guards.
That coefficient could not vanish on every assignment.
In particular a genuine quartic has no guard space
of dimension zero or one.

For dimension two, the necessary condition on the
top symbol is precisely that both independent guard
covectors exterior-divide \(\Omega\). Define the linear
wedge annihilator
\[
                          D(\Omega)=\{\ell:\ell\wedge\Omega=0\}.
\]
For a given nonzero covector \(\ell\), put it first
in a basis of \(V^*\). The wedge products with the
monomials not containing \(\ell\) are independent.
Thus \(\ell\wedge\Omega=0\) if and only if every top
monomial in those coordinates contains \(\ell\).
If a basis of \(D(\Omega)\) is placed first, this
holds for each of its basis elements at once. Since
\(\Omega\ne0\), \(\dim D(\Omega)\le4\).
Likewise for a two-space \(X\), the top condition
above is equivalent to \(X\subseteq D(\Omega)\).

Compute \(D(\Omega)\) by binary elimination. Its linear
equations are the five-coordinate wedge coefficients.
In particular for each top support \(T\) and each
\(i\notin T\), the unknown coefficient \(\ell_i\)
contributes to the row \(T\cup\{i\}\); duplicate
contributions cancel over \(\mathbb F_2\). The number
of rows one needs to generate is at most \(n\) times
the number of degree-four monomials. This is polynomial
on the explicit input and requires no polynomial identity
testing oracle.

There are at most 35 two-dimensional subspaces of a
four-dimensional binary space. For each two-space of
\(D(\Omega)\), use ordinary linear equations to
parametrize the four affine fibres and substitute
into the **entire** phase, not just the top form.
Accept exactly the spaces for which the four
resulting ANFs have degree at most two. An ordinary
fixed-degree substitution is polynomial even if every
input term becomes dense. This test is complete by
the condition above. After the top condition, the
presence of a pure free cubic could already be
checked on the zero guard fibre; evaluating all four
is equally simple and makes the quantifiers explicit.

If \(X\) succeeds, the physical value supplied in the
form \(\Gamma'\mathbb E(-1)^F\) is
\[
                 \frac{\Gamma'}4\!
                   \sum_{b\in\mathbb F_2^2}
                          \mathbb E_{z}(-1)^{F_b(z)} ,
\]
with uniformly parametrized \(F_b\)'s. All signs,
radical zeros, and Gauss factors are kept exactly.
For the explicit dyadic multiplier from a polynomial
size circuit the arithmetic has polynomial bit length,
even when \(|\Gamma'|\) is exponentially large.
One must not replace the formula by constant precision
on the raw quartic or report a conditioned state as
the original output. If no guard exists, this test
does not certify that the signed value is hard.

For background on affine degree changes compare the
top-degree criterion of
[Carlet–Feukoua–Sălăgean, Theorem 2](https://doi.org/10.1007/s10623-025-01702-z).
Their degree-drop condition concerns lowering degree
on an affine space. The statement first needed here
is the more specific all-fibre drop from four down
to two, followed by retaining the lower cubic and
the physical signed evaluation. No priority is
claimed for exterior coordinates or for Gaussian
phase sums.

## 2. Exact extension from a known direction space

The following uses any polynomial of degree **at most**
four. For a direction \(v\) put
\(D_vF(x)=F(x+v)+F(x)\). Suppose a direction space
\(W\) with basis \(w_1,\dots,w_d\) has quadratic
restrictions on every coset. A test equivalent to
this property is that
\(D_{w_i}D_{w_j}D_{w_k}F\) is the zero function
for all distinct basis triples. To see this, take
coordinates on \(W\) and a complement. A threefold
difference in three coordinate directions extracts
the coefficients of all terms containing them,
with those three variables removed. It vanishes
for all base points precisely when none of these
terms occurs. Testing all triples rules out
every term with more than two free coordinates.

A new direction \(v\notin W\) therefore extends the
valid space if and only if
\[
       v\in A(W):=\bigcap_{i<j}
                            \operatorname{Per}(D_{w_i}D_{w_j}F),
       \qquad
       \operatorname{Per}(G)=\{v:D_vG\equiv0\}.                    \tag{1}
\]
Each double difference here is at most quadratic.
For quadratic \(G\), its periods are the vectors
\(v\in\ker B_G\) on which \(G(v)+G(0)=0\):
\[
                   D_vG(x)=B_G(v,x)+G(v)+G(0).
\]
The latter expression in \(v\) restricts to a linear
functional on the polar radical. Thus all of (1)
is binary linear algebra, obtained without testing
\(2^n\) candidate directions. In particular \(A(W)\)
is independent of the chosen basis of \(W\) as a
set, contains \(W\), and can be updated by adding
only the new basis pairs. Its dimension is a rigorous
upper bound on the dimension of any valid extension
containing \(W\). For example a search can enumerate
the lines in \(A(W)/W\) if that local quotient is small.

A greedy maximal extension is not a maximum
certificate. In \(x_1 x_2 Q(z)\) with \(Q\) nondegenerate
on \(2s\) separate coordinates, starting with the
two control directions leaves no possible additional
directions: their double difference is \(Q\).
Yet all \(2s\) data directions give a valid space.
This example distinguishes the constructive
extension calculation from general guard search.

## 3. A dense physical family where automatic affine guards help

Let \(a_1,\dots,a_s\), \(b_1,\dots,b_s\), and
\(c_1,d_1,\ldots,c_s,d_s\) be independent fair bits,
\(s\ge2\). Set \(A=\sum_i a_i\), \(B=\sum_i b_i\) and
\(Q=\sum_i c_i d_i\), and take \(F=ABQ\).
Its degree-four symbol is
\(A\wedge B\wedge\sum_i c_i\wedge d_i\).
In the quotient by the two guards, wedge multiplication
by \(\sum_i c_i\wedge d_i\) on a one-form is injective:
for any coordinate coefficient choose a full pair not
containing its coordinate, and the corresponding
three-support coefficient is that chosen coefficient.
(The three-support cannot contain two full pairs.)
Therefore the annihilator is **exactly**
\(\operatorname{span}(A,B)\). The algorithm recovers
these two dense parities, including after an arbitrary
invertible linear change of variables, and evaluates
the only nontrivial fibre by a rank-\(2s\) Gauss sum.

By contrast any coordinate guard set must take
at least two coordinates in each of the pairwise
disjoint supports \(\{a_i,b_i,c_i,d_i\}\);
each is a nonzero monomial of \(F\). Thus it needs
at least \(2s\) coordinates, attained by taking all
\(a\)'s and \(b\)'s. The true physical bias is
\(3/4+2^{-s-2}\). It is the plus-control interference
of a diagonal \((-1)^{ABQ}\) with identity.
A constant-arity Hadamard/Toffoli realization is
available either by reversible evaluation of the
two quadratic bits \(AB,Q\), or the
[coherent bent workspace gauge](FactorQuarticPrincipalRank.md)
with two work bits. That gauge has the actual cubic
prefactor 2 before the exact work Gauss step and
returns the work to zero on every data state.
No postselection is involved. The recovered parities
therefore preserve a genuine constant circuit gap;
the statement is not only about Boolean degree.

## 4. Scope on the two actual fixed echoes

For the two
[signed Gauss census phases](FactorSignedGaussCensus.md),
the degree-four wedge annihilator is zero. The
two-guard test rejects both in these fixed charts.
Their coordinate guard minima are exactly 21 and 27,
achieved by the existing flag coordinates. Here is
a short integer lower certificate. For every cubic
or quartic support \(T\), write the required guard
count as \(\sum_{i\in T}x_i\ge |T|-2\) for guard
indicators \(x_i\). The requirement is necessary
for all fibres by uniqueness of the ANF on the
guard bits, and it is sufficient. Summing selected
support inequalities, the 9-wire verifier gets
right side 21 with coefficients at most 1. For the
12-wire verifier it gets right side 28 with
coefficients at most 1 except one coefficient 2;
its extra bit has upper bound 1, giving 27.
The support lists and degree checks are exact.

The existing free direction spaces of dimensions
26 and 33 also satisfy \(A(W)=W\); one cannot
extend them without changing the space. An optional
stronger replay drops any two of the **listed free
coordinate directions** and exactly searches all
extensions of that remaining space. It finds none
above dimensions 26 and 33, respectively. This is
a local exhaustion, not an upper bound for all
affine choices or after a different work gauge.
Neither echo verdict says that a different signed
method cannot contract the physical circuit.

## Replay

Run `python3 verify_factor_affine_quadratic_guards.py`
in the full research directory without `-O`.
The normal replay exhaustively tests every two-space
and every one-direction extension on 90 exact small
examples; tests six dense recovery families and
three stuck greedy examples; and checks the two
actual coordinate certificates and wedge annihilators.
Use `--local-affine` to additionally exhaust all
325 and 528 two-coordinate-deletion starting spaces,
with exact quotient searches. None of the assertions
uses floating-point optimization.
