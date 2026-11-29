# Coordinate two-minor contacts: binary depth, unit torsion, and uniformity

## 1. Statements and model

Let \(O\) be a complete discrete valuation ring with local fraction
field, uniformizer \(\pi\), residue characteristic \(p\), and finite
residue field of size \(q=p^f\). Give the \(h=rn\) entries of an
\(r\)-by-\(n\) matrix \(X\) independent normalized additive Haar
measures. Select any labelled list \(\mathcal S\) of **individual**
\(2\)-by-\(2\) minors; row pairs may vary with the mark. For
\(b=(i,i';j,j')\) put
\[
 \Delta_b=X_{ij}X_{i'j'}-X_{ij'}X_{i'j},\qquad
 a_b=e_{ij}+e_{i'j'}-e_{ij'}-e_{i'j}\in\mathbb Z^h.                 \tag{1}
\]
The vectors \(e_{ij}\) are standard coordinates. Swapping an
orientation causes no change. Entry depths are included when
stating the joint-law and uniformity results. This is not the
minimum of all row-pair minors for a fixed column pair.

Write \(\lambda=(v(X_{ij}))\), and let \(K=(K_b)\) be lower
thresholds on the minor depths. We compute
\[
       \Pr(v(\Delta_b)\ge K_b\ \text{for all }b\mid
                             v(X_{ij})=\lambda_{ij}\ \text{for all }i,j).
                                                                       \tag{2}
\]
The input \(\lambda,K\) is written in binary. All exponents we output
are binary integers; a probability may be specified by a compact
product (rather than expanding an exponentially long denominator).

**Theorem A.** Formula (2) is computable deterministically in
polynomial bit time, uniformly for equal-characteristic fields
with \(p,q\) in binary, and for any fixed mixed-characteristic
field. In the latter case we describe exactly the finite
unit-filtration data that may be precomputed once for that field;
the same algorithm is polynomial if those validated field data are supplied
explicitly. For a fixed list of minors and a fixed local field
the joint threshold series and the exact entry/minor valuation
series are rational. The proof in equal characteristic uses a
bounded truncation of a weighted Smith-rank jump, not a
characteristic-zero resolution theorem.

**Theorem B.** For a fixed prime \(p\), the collection of all profiles (2)
and hence the joint law over all local fields of residue characteristic \(p\) depend on the
field only through \(q\) exactly when all subsets of rectangle
rows have the same rank modulo \(p\) as over \(\mathbb Q\).
There is one rational joint threshold series in \(q\) and the
marking variables over all these fields, for all \(q=p^f\), exactly
when every nonzero Smith invariant of every rectangle-row subset
divides \(p-1\). Over all residue characteristics, uniformity in
\(q\) is equivalent to every subset spanning a saturated
sublattice of \(\mathbb Z^h\); this condition is recognizable
deterministically in polynomial time.

**Theorem C.** For three matrix rows, the torsion subgroup of
\(\mathbb Z^h/\langle a_b:b\in\mathcal S\rangle\) can be any given
finite abelian group, with the number of columns and marks linear
in the total binary lengths of its cyclic orders. For two matrix
rows, every subset is saturated. In particular the lack of
\(q\)-uniformity and the positive-characteristic deep cutoff
phenomena already exist in three rows, despite all polynomials
being literal coordinate two-minors.

## 2. Independent entry depths and the angular problem

Except on a null set, all entry depths are finite. Conditional
on any such depth vector, write \(X_{ij}=\pi^{\lambda_{ij}}u_{ij}\).
The \(u_{ij}\) are independent Haar on \(O^\times\): each nonempty
depth class is a scaled copy of this compact group with uniform
residue distributions, and multiplication by a unit preserves
its additive Haar restriction. For a mark \(b\) compare the two
sums of diagonal entry depths. If different, the minor depth
is their minimum, deterministically. If equal to \(s_b\), then
\[
                     v(\Delta_b)=s_b+v(u^{a_b}-1).                  \tag{3}
\]
Indeed the other normalized antidiagonal product is a unit.
Thus (2) is zero when any deterministic depth fails; otherwise
retain exactly the balanced marks with \(d_b=K_b-s_b>0\).
For their row matrix \(A\), the remaining condition is
\(u^{a_b}\in U_{d_b}=1+\pi^{d_b}O\) for every retained row.

Separate \(O^\times=\mu_{q-1}\times U_1\), where \(\mu_{q-1}\)
consists of the unique unit lifts of the roots of \(x^{q-1}-1\)
over the residue field. Elementary successive lifting uses
a unit derivative; this also shows that these lifts form a
group of order \(q-1\). Both factors have independent Haar
measures. For the tame factor all the retained rows must
vanish in \(\mathbb Z/(q-1)\) with no further depths.
If the nonzero Smith invariants of \(A\) are
\(s_1,\ldots,s_\rho>0\), its image size is
\[
       I_{\rm tame}=\prod_{i=1}^{\rho}
                            \frac{q-1}{\gcd(q-1,s_i)}.              \tag{4}
\]
Any empty retained set is interpreted as index one. The
principal index \(I_1\) is that of the common depth-congruence
kernel in \(U_1^h\). The answer is \(1/(I_{\rm tame} I_1)\).
This angular problem is homogeneous; no discrete logarithm
of prescribed targets is needed.

### Weighted DVR elimination

For row vectors \(a_i\in\mathbb Q^h\) and integer depths
\(t_i\ge0\), let
\[
  {\cal L}(\mathbf t)=\mathbb Z_p^h+\sum_i p^{-t_i}\mathbb Z_p a_i,
  \qquad
  \ell(\mathbf t)=\log_p[{\cal L}(\mathbf t):\mathbb Z_p^h].         \tag{5}
\]
The probability that a Haar \(x\in\mathbb Z_p^h\) obeys
\(a_ix\in p^{t_i}\mathbb Z_p\) for all \(i\) is \(p^{-\ell}\).
Indeed its solution subgroup is the dual lattice of
\({\cal L}\) under the standard dot product, so the two indices
coincide (apply a lattice basis and its inverse transpose).
Here \(\ell\) may have large numerical magnitude.

There is a polynomial binary algorithm that never writes
\(p^{t_i}\). Start with the unscaled rational row list \(A\)
and append identity rows with depth zero. At each Schur
stage represent every remaining row by its unscaled
coefficients and its unchanged integer \(t_i\). Among nonzero
entries choose one minimizing
\(v_p(a_{ij}^{\rm curr})-t_i\), breaking ties in a fixed order.
It is a legitimate integral DVR pivot: the ratios for its
column clearing across rows have nonnegative valuation,
as do the ratios for its row clearing across columns.
These are unit-determinant row and column operations over
\(\mathbb Z_p\); they prove that the span splits off a
one-dimensional generator with this valuation. Concretely,
clear the pivot row by column operations, then the pivot
column by row operations that now affect no remaining
nonpivot column. On the unscaled array the remaining
coefficients update by
\[
                a_{kl}\longmapsto
                   a_{kl}-a_{kj}a_{il}/a_{ij}.                    \tag{6}
\]
The scales \(p^{-t_i}\) have cancelled from this calculation.
Continue on the remaining rows and columns.
The included identity rows give exactly \(h\) pivots.
The negative of the sum of the pivot valuations is
\(\ell\), by the determinant of a basis for the final
rectangular row span. All pivots are in fact nonpositive:
integral column operations preserve the ambient lattice
and the span contains that lattice.

Every unscaled Schur entry in (6) is the ratio of a
bordered minor of the **original** unscaled stacked
matrix to the current nonzero pivot minor, with sign
if indices are permuted. This is the block determinant
formula after each chosen prefix, not an assumption
that intermediate rational entries are input integers.
Clearing written denominators once and bounding minors
gives polynomial bit size throughout. Each valuation
is obtained by repeated divisibility on these ordinary
rational integers, and comparison with binary \(t_i\)
is integer arithmetic. Thus (5) is computed in bit
polynomial time with binary depths. Equivalently, for
fixed \(A,p\) it is a piecewise affine integer function:
take the negative minimum among valuations of the
maximal minors of the scaled stack. Each such nonzero
minor contributes a fixed integer minus the sum of the
depths of its selected rows.

## 3. The two principal-unit filtrations

### 3.1 Equal characteristic: finite capped rank jumps

Choose an \(\mathbb F_p\)-basis \(c_1,\ldots,c_f\) of
the coefficient field \(\mathbb F_q\subset O\).
Such a field is obtained by the distinct lifts of all roots
of \(x^q-x=0\); in equal characteristic these roots form
a field because the \(q\)-power map is additive and
multiplicative. Successive coefficient extraction gives
\(O=\mathbb F_q[[\pi]]\). For \(j\ge1\) with \(p\nmid j\)
and \(1\le b\le f\) put \(g_{j,b}=1+c_b\pi^j\). The
multiplicative map
\[
 (z_{j,b}) \longmapsto \prod_{p\nmid j,\,b}g_{j,b}^{z_{j,b}},
                  \qquad z_{j,b}\in\mathbb Z_p,                  \tag{7}
\]
is a topological group isomorphism onto \(U_1\).
For precision \(d\) only finitely many digits are relevant:
\(g_{j,b}^{p^a}=1+c_b^{p^a}\pi^{jp^a}\), and at each
level \(k=jp^a\) the \(c_b^{p^a}\) form a residue
\(\mathbb F_p\)-basis. In increasing order of \(k\),
after dividing away already assigned lower digits,
the coefficient of \(\pi^k\) uniquely determines the
\(f\) new digits. No higher digit changes any lower one.
This proves both the bijection at every level and
compatibility with the product topology. Multiplication
commutes and extends the power operation on the dense
ordinary integer coordinates, so the bijection is a group
isomorphism. In this chart \(U_d\) cuts off exactly the first
\[
                    t_j(d)=\#\{a\ge0:jp^a<d\}                  \tag{8}
\]
digits in each of the \(f\) copies at \(j\).

Consequently the principal index logarithm to base \(q\)
is initially written as \(\sum_{p\nmid j}\ell(\mathbf t_j)\),
where \(\mathbf t_j=(t_j(d_i))_i\) and \(A\) is the integer
matrix of retained rows. The two logarithm bases are
consistent because each copy in (7) supplies a \(p\)-power
and there are \(f\) equal copies for each \(j\).
For a lattice in (5) write
\[
        r(\mathbf t)=\ell(\mathbf t)
                     -\ell((\mathbf t-\mathbf1)_+) .            \tag{9}
\]
This is the number of strictly positive elementary
exponents of its lattice quotient. Indeed
\(p{\cal L}(\mathbf t)+\mathbb Z_p^h\)
is the lattice at \((\mathbf t-\mathbf1)_+\); scaling a
Smith basis and adding the ambient lattice decreases
each positive quotient exponent by exactly one.
The symbol \(r(\mathbf t)\) in (9) is a lattice statistic,
not the matrix row count in Section 1.

Here is the bounded cutoff needed to sum (9). Let \(H\)
be any nonnegative integer bounding the valuations of all
nonzero minors of the integer row matrix \(A\). One may use
a polynomial-size Hadamard upper bound on their binary
logarithms, without enumerating the minors. If \(A\) has
\(m\) rows and \(C=(m+1)(H+1)\), then
\[
                        r(\mathbf t)=r(\min(\mathbf t,C)).      \tag{10}
\]
The minimum is coordinatewise. If some depth exceeds \(C\),
sort the depths together with zero and take the first
successive gap strictly greater than \(H\); it exists by
pigeonhole. The lower part has maximum \(b\le mH\),
and the depths of the remaining high rows are at least
\(b+H+1\). Capping at \(C\) leaves both sets unchanged
and preserves the gap. Let \(W\) be the \(\mathbb Q_p\)-span
of the high rows and \(W_0=W\cap\mathbb Z_p^h\).
The unscaled \(\mathbb Z_p\)-span of those rows contains
\(p^H W_0\): choose a rational row basis amongst them
and project onto a nonzero square minor. Cramer's rule
writes any point of \(W_0\) in this basis with coefficients
in \(p^{-H}\mathbb Z_p\); equality of the selected
coordinates determines the vector in \(W\).
Thus in both systems the high scaled span contains
\(p^{-(b+1)}W_0\); if \(W=0\) this is automatic.
Choose an integral complement \(Q_0\) to \(W_0\)
in \(\mathbb Z_p^h\), which exists by saturation.
The \(W\)-component of every low scaled row
lies in \(p^{-b}W_0\) and can be subtracted in the
high span. The final lattice is the direct sum of
the high lattice in \(W\) and the unchanged projected
low lattice in \(Q_0\otimes\mathbb Q_p\). Its high
part contributes \(\dim W\) positive exponents in
both systems because it contains \(p^{-1}W_0\).
This proves (10), including zero or dependent rows.

Telescoping (9) and reindexing \(k=jp^a\) now gives
\[
 \log_q I_1
 =\sum_{\substack{j\ge1\\p\nmid j}}\sum_{a\ge0}
                      r((\mathbf t_j-a\mathbf1)_+)
 =\sum_{k\ge1}r\bigl(\min(\mathbf t_k,C)\bigr).                   \tag{11}
\]
The identity \(t_{jp^a}(d)=(t_j(d)-a)_+\) follows
from (8). All nonzero terms of the final sum have
\(k<\max_i d_i\), but it is unnecessary to enumerate
up to that value. The truncated vector is determined
by \(k p^a<d_i\) for \(0\le a<C\). Sort the
\(mC\) breakpoints \(\lfloor(d_i-1)/p^a\rfloor\)
and group the integer \(k\)'s into consecutive intervals
on which all these comparisons are fixed.
Evaluate (9) for the one truncated vector of each
interval, using (5) twice, and multiply by the binary
interval length. The bit length of all powers \(p^a\)
formed here is \(O(C\log p)\). This proves both the
uniform bit bound and the fixed-\(A,p\) Presburger
piecewise-affine description of the exponent in (11):
sort finitely many integer floors with fixed divisors,
and on each order pattern the sum is an integer linear
combination of the interval lengths. Its coefficients
are fixed values of (9) on bounded depth vectors.

### 3.2 Mixed characteristic: a finite array of shallow lattices

Write \(e=v_\pi(p)\). On \(U_d\) for sufficiently
large \(d\), the ordinary log and exponential series
give inverse group isomorphisms \(U_d\simeq\pi^d O\)
with additive group on the right, preserving the
filtration. For example \(d> e/(p-1)\) suffices:
in log and exponential, the non-linear terms have
strictly higher \(\pi\)-adic valuation by the standard
factorial bound; formal inverse and addition identities
then hold by convergence. In particular
\(U_{d+e}=(U_d)^p\) in this range.

The whole principal group \(U_1\) is a compact
\(\mathbb Z_p\)-module under integer powers by continuity.
It is finitely generated: a deep log subgroup is free
of rank \(ef\), and the preceding quotient is a finite
\(p\)-group. Hence choose an isomorphism
\(U_1\simeq T_p\oplus\mathbb Z_p^{ef}\), where \(T_p\)
is its finite \(p\)-power torsion subgroup. Choose an
integral covering module \(E\) by replacing its finite
cyclic factors by copies of \(\mathbb Z_p\).
The kernel in these copies is \(P=\bigoplus_j p^{b_j}\mathbb Z_p\).
Choose a deeper fixed \(d_0\) so \(U_{d_0}\) has no
torsion component in the chosen splitting: if \(p^b\)
annihilates \(T_p\), then a log level followed by \(be\)
additional depth lies in \(p^b U_1\). For the consecutive
deep base levels \(a=d_0,\ldots,d_0+e-1\) let
\(L_a\subseteq\mathbb Z_p^{ef}\) be the free-part lattice
of \(U_a\). At every \(d=a+et,\ t\ge0\), the preimage of
\(U_d\) in \(E\) is precisely \(P\oplus p^t L_a\).
For \(1\le d<d_0\) store its preimage lattice \(B_d\)
in \(E\). These finitely many \(B_d,L_a\) have integral
bases, since they contain an entire fixed power of \(p\)
times their ambient lattice: take bases of the integer
lattice preimage of the corresponding subgroup of a
finite coordinate quotient, and complete \(p\)-adically.
No coordinates of infinite precision are data here.

Sampling Haar in \(E^h\) pushes forward to Haar in
\(U_1^h\). For each retained row \(a_i\), its linear
combination in \(E\) must lie in the specified preimage
lattice. Multiplying by the rational inverse of the
stored lattice basis gives scalar coordinate integrality
tests. At deep levels the free rows have a common
factor \(p^{-t}\); the torsion rows still have only their
fixed factors \(p^{-b_j}\). Shallow rows use the fixed
inverses of \(B_d\). Apply (5)–(6) to these scalar
conditions in \(E^h\), with the \(p^{-t}\) scales kept in
binary. This computes \(I_1=p^\ell\) in the claimed time.
For fixed data and \(A\), splitting by the finitely many
shallow levels and deep residues modulo \(e\), the
maximal-minor formula after (6) shows that the exponent
is piecewise affine on a Presburger partition.

## 4. Rationality and the exact field-uniformity boundary

For completeness define the joint threshold series
\[
 J_O(\mathbf V,\mathbf Z)=
 \sum_{\lambda\in\mathbb N^h,K\in\mathbb N^{|\mathcal S|}}
     \Pr(v(X)=\lambda,\ v(\Delta_b)\ge K_b\ \forall b)
                          \mathbf V^\lambda\mathbf Z^K .        \tag{12}
\]
Every coefficient problem reduces by (3) to finitely
many linear tests for balance, acceptance, and membership
in the retained subset, with \(d_b=K_b-s_b\) on the
retained rows. The probability of the entry depths is
\((1-q^{-1})^h q^{-\sum\lambda_{ij}}\).
On each such piece the tame index is constant as a
function of \(\lambda,K\). In (11) or Section 3.2 the
remaining exponent is a nonnegative integer with
Presburger-definable graph. Adjoin this exponent and
\(\sum\lambda_{ij}\) as extra coordinates. The
multivariate generating function of a Presburger set
is rational; see UPSTREAM.md. Specializing the extra
variables to \(q^{-1}\) or \(p^{-1}\) accordingly proves
(12) is rational. The specialization is legitimate
also as an analytic sum on the open unit polydisc,
since all weights are nonnegative and the \(\lambda,K\)
weight already bounds the geometric sum. Equivalently
one may use a finite semilinear decomposition with
rational geometric series. Coordinatewise forward
differences in \(K\) recover the exact valuation masses,
and shifting a coefficient sequence or taking a
constant coefficient in one variable preserves
rationality. No determinant is the zero polynomial
on ambient independent entries, so the infinite-depth
sets have Haar measure zero. This proves the
rationality assertion of Theorem A.

Call a row matrix **\(p\)-primitive on subsets** if every
row subset has its rational rank after reduction modulo \(p\).
Equivalently no nonzero Smith invariant of any subset is
divisible by \(p\). Suppose this holds for the full marked
list. In any active angular problem, order retained rows
in decreasing depth and greedily keep each row independent
of earlier kept rows over \(\mathbb Q\). Each dependent row
is an integral \(p\)-adic linear combination of the earlier
kept rows: an invertible minor modulo \(p\) gives integral
coefficients, and their depths are at least the discarded
one. Therefore the full principal constraint is equivalent
to the constraints for just the kept rows. They induce a
surjection
\[
                        U_1^h\longrightarrow U_1^{|I|}
\]
because their integer matrix has a right inverse over
\(\mathbb Z_p\); any compact abelian pro-\(p\) group here
has the continuous \(\mathbb Z_p\) power action.
Under this surjection Haar pushes to Haar, and
\([U_1:U_{d_i}]=q^{d_i-1}\) for every local field.
Thus
\[
                  I_1=q^{\sum_{i\in I}(d_i-1)}                  \tag{13}
\]
independently of the field. The whole law is determined
by \(q\), with the possible \(q\)-dependence of the
tame factors exactly as in (4).
For a fixed prime \(p\), if every invariant \(s_i\)
of every subset divides \(p-1\), the tame numerator factors
\(\gcd(p^f-1,s_i)=s_i\) are constant over \(f\).
Taking the finitely many possible active sets and
greedy orders, equations (4) and (13) give a uniform
rational function of \(q,\mathbf V,\mathbf Z\) in (12):
the exponent of \(q^{-1}\) is piecewise integral affine
on a fixed polyhedral integer partition. If instead one
assumes that every subset is saturated over \(\mathbb Z\),
all \(s_i=1\) and this same proof is uniform over all local
fields, with neither a good-prime exception nor a residue
congruence.

For necessity, condition all entry depths to be zero and
use a given subset \(A\) of marked rows at common depth \(L\)
(put all other \(K_b=0\)). Put \(G_L=(O/\pi^L)^\times\).
By ordinary Smith reduction of this *common-level* map,
the conditional probability is
\[
                        |G_L|^{-\rho}
                            \prod_{i=1}^{\rho}|G_L[s_i]|,        \tag{14}
\]
where \(G_L[s]\) denotes the kernel of \(s\)-th powering.
If \(s_i=p^{a_i}m_i\) with \(p\nmid m_i\), the prime-to-\(p\)
factor of this kernel is \(\gcd(q-1,m_i)\).
In mixed characteristic, for all sufficiently large \(L\),
the principal factor is
\[
                         q^{a_i e}|T_p[p^{a_i}]| .              \tag{15}
\]
Indeed a deep level \(U_L\) lies in \(p^{a_i} U_1\),
by the log relation; hence \([U_1/U_L:p^{a_i}(U_1/U_L)]\)
equals \([U_1:p^{a_i} U_1]\), whose value is (15) by the
module splitting. Finite kernels and cokernels of an
endomorphism of a finite group have equal sizes.
Compare \(\mathbb Q_p\) with the characteristic-zero
quadratic extension generated by \(\pi^2=p\). The latter
is totally ramified by Eisenstein, so \(q=p\) agrees,
\(e\) grows from one to two, and the field extension
cannot decrease the roots of unity of any fixed order.
The total sizes \(|G_L|=(q-1)q^{L-1}\) agree. If some
\(a_i>0\), (14) is strictly larger over the extension
for deep \(L\). The all-unit entry event has positive
equal probability in both fields, so this is a genuine
difference in the stated joint law at the same \(q\).
This proves necessity of \(p\)-primitivity for fixed \(p\)
and of integral saturation on all subsets for the
all-fields assertion.

There is a further rationality obstruction even at a
\(p\)-primitive list. If some \(s_i\) for a subset does not
divide \(p-1\), let \(F\) be a common multiple of the
orders of \(p\) modulo all its \(s_i>1\). For \(q=p^f\),
the product \(\prod_i\gcd(q-1,s_i)\) is \(\prod_i s_i\)
on \(f\equiv0\bmod F\) and is strictly smaller and fixed
on \(f\equiv1\bmod F\). At \(L=1\) these are the only
nonrational factors in (14); all other factors in the
unconditional all-unit-event coefficient of (12) are
nonzero rational functions of \(q\). An infinite
alternation between two distinct constants cannot agree
with a single rational function of \(q\) away from
finitely many specializations.

We spell out why a rational multivariate series
uniform in \(q\) would give a rational function of \(q\)
for each fixed coefficient of (12). For that coefficient's
total degree \(D\), choose finitely many generic rational
directions \(\mathbf u\) so homogeneous degree-\(D\)
polynomials can be interpolated from their values at
those directions. The directions can avoid the algebraic
exceptional set where the hypothesized denominator
vanishes identically along \((\mathbf V,\mathbf Z)=t\mathbf u\)
over \(\mathbb Q(q)\); any nonempty open box of choices
off this set still determines polynomials. Along each
chosen direction the rational function in \(t\) has a
Laurent expansion over \(\mathbb Q(q)\), whose coefficient
at \(t^D\) is rational in \(q\), and this expansion
commutes with specialization except at the finitely
many zeros of its leading denominator. Analyticity of
the actual series along these small lines identifies
that coefficient as the sum of the prescribed degree-\(D\)
monomials at \(\mathbf u\). Rational interpolation now
isolates the requested coefficient. This justifies
using the one event in (14) to refute a uniform
rational expression, and completes the fixed-\(p\)
claims of Theorem B.

One natural saturated family includes all adjacent-minor
subsets. More generally choose any forest on the row labels
and any forest on the column labels, and use only their
edge-by-edge rectangles. Their exponent rows are exactly
tensor products of signed forest incidence vectors. In
each forest, difference vectors on its edges, together
with one coordinate vector per component, form an
integer basis (root each tree and solve along paths).
The tensors therefore belong to a single integer basis
of the entire entry lattice, and every marked subset
is primitive. The adjacent-minor case uses two paths
and agrees with the prior algebraic observation noted
in UPSTREAM.md.

For the deterministic recognition claim of Theorem B,
pick any maximal rationally independent row list \(B\).
If its span as a lattice is not saturated, output no.
Otherwise it is the full integer lattice in its rational
span, so express every row of the given matrix in the
integer \(B\)-coordinates. The coordinate matrix contains
the identity rows. Saturation for all subsets is equivalent
to every full-rank basis selection being primitive: any
independent subset extends to such a basis, and a subset
of the rows of an integer basis spans a direct summand.
For a dependent set, if it contains a primitive basis
of its span then its lattice equals that full saturated
lattice. In the \(B\)-coordinates the basis condition is
equivalent to all full-rank determinants being \(\pm1\).
It is also equivalent to total unimodularity of the
coordinate matrix. To complete a nonzero smaller
minor, append the identity rows at all columns not in
that minor; none is an already selected row, since it
would make the smaller minor zero. The full determinant
is the smaller one up to sign. Integer Smith normal form,
rational coordinate solves, and the classical polynomial
total unimodularity test give the stated recognition
bound. This test does not enumerate subsets or factor
any of their determinants.

## 5. Three rows realize every torsion group

For two rows put \(u_j=X_{2j}/X_{1j}\) on the all-unit
chart. Every selected minor condition only matches two
of the ratios. Its exponent row, after an integral
change of entry coordinates, is the signed incidence
row of an edge on the column labels. Such rows over each
connected subgraph span the full zero-sum integer
lattice on its vertices: paths give all differences
from a chosen root. Every subset is therefore saturated.

For three rows, on the all-unit chart put
\(u_j=X_{2j}/X_{1j}\), \(v_j=X_{3j}/X_{1j}\), and
\(w_j=v_j/u_j\). For any abelian group \(G\) the same
coordinate formulas identify \(G^3\) with a free first
coordinate and a pair \((u,v)\). In local rings a
minor on rows \(12,13,23\), between two columns, means
the corresponding \(u,v,w\) match (respectively)
modulo the assigned common depth. In the circuit
below all marks are equations in an abelian group
\(G\), with the intended applications \(G=G_L\);
there is no operation of addition in \(G\).

Use one anchor column with free ratios \(u_0,v_0\).
Express all ratios relative to its values; the
relations \(v=u w\) are preserved because \(v_0=u_0w_0\),
and at the anchor all three relative ratios are one.
To represent one variable \(x\) in all needed ratio
positions, introduce distinct columns \(U_x,V_x\).
Match \(w(U_x)\) to the anchor's \(w\), \(u(V_x)\)
to the anchor's \(u\), and \(v(U_x)\) to \(v(V_x)\).
The unique resulting patterns at fixed \(x=v(U_x)\)
are
\[
           U_x:\ (u,v,w)=(x,x,1), \qquad
           V_x:\ (u,v,w)=(1,x,x).                               \tag{16}
\]
These are three separate literal \(2\)-minor marks.
A multiplication has a new column \(P\) with
\(u(P)\) matched to \(u(U_x)\), and \(w(P)\) matched
to \(w(V_y)\). The remaining ratio is forced:
\(v(P)=xy\). Add a fresh pair (16) for the output
\(z\) and match \(v(U_z)\) to \(v(P)\).
This uses a fixed number of columns and ordinary
marks and has one normalized extension for given
inputs, even if any values coincide. It does not
require any unmatched minors to be nonzero.

Given integers \(m_i\ge2\), take one variable \(x_i\)
per integer, compute \(x_i^{m_i}\) by binary powering
and match the output \(v\) to the anchor's \(v\).
The charts use \(O(\sum_i(1+\log m_i))\) columns and
marks. For any abelian group \(G\), the functor of
solutions with \(N\) columns is naturally
\[
                    G^{N+2}\times\prod_i G[m_i] .               \tag{17}
\]
There is one free first coordinate per column and
two free anchor ratios; all other data are fixed
by the input group elements and the gates.
On the other hand that functor is
\(\operatorname{Hom}(\mathbb Z^{3N}/
                   \langle a_b\rangle,G)\) by the rectangle
exponents. Either eliminating group-generator
coordinates directly in (16) or using the functorial
identification proves its torsion is exactly
\(\bigoplus_i\mathbb Z/m_i\). This proves Theorem C,
and shows the two-to-three row threshold is sharp.
One can omit any \(m_i=1\) summands.

For example \(m_1=3\), \(p=2\) gives an actual
alternating tame factor \(1\) or \(3\) at \(q=2^f\)
by (14), already in the all-unit event at depth one.
There is also a contrasting deep phenomenon in equal
characteristic. Use a single \(m=p^a\) in (17).
Then
\[
      |G_L[p^a]|=q^{L-\lceil L/p^a\rceil}
\]
because Frobenius forces the residue root to be one
and maps \(v(u-1)\) exactly to \(p^a v(u-1)\).
In mixed characteristic this factor is eventually
the constant (15), and in equal characteristic it
instead grows at the exact fractional slope.
More explicitly the all-unit guarded contact
series from (14) in equal characteristic is a
nonzero constant times
\[
  \sum_{L\ge1} q^{-(\rho-1)L-\lceil L/m\rceil}T^L
    =\frac{q^{-1}\sum_{j=1}^{m} W^j}{1-q^{-1}W^m},
                  \qquad W=q^{-(\rho-1)}T.                     \tag{18}
\]
All \(m\) denominator roots survive: \(W^m=q>1\)
and the numerator's geometric sum is nonzero there.
In mixed characteristic its deep tail has only the
constant-times-\(q^{-\rho L}\) denominator.
The pole comparison is for the guarded common-level
series, not for the minimum of all rows' minors per
column pair. Formula (18) is a compact rational
expression and does not imply complexity of dense
unconditional zeta output.

The standard use of lattice characters on an
algebraic torus, discrete valuation groups, and
rational Presburger series is not claimed as new.
The assertions combine a bounded weighted Smith-rank
formula with the sharp field-uniformity test and the
three-row literal realization of arbitrary torsion.
The characterization includes the entry depths; we
do not make a converse claim when those observables
are discarded or replaced by column contents.
