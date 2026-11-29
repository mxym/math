# One sufficiently long visit-count law determines arbitrary Markov principal minors

## 1. Result and scope

Let \(P\) be an irreducible nonnegative row-stochastic matrix on the
labelled state set \([d]\), and let \(\mu\) be any initial probability
row. Write \(F_n^{P,\mu}(z)\) for the probability generating polynomial
of the counts in the first \(n\) visits (the initial state is visit one).
Let \(P'\) be any nonnegative row-stochastic matrix on the same state
set, not necessarily irreducible, with initial probability row \(\mu'\).

**Theorem.** If \(d\ge2\), \(L\ge25d^5\), and
\(F_L^{P,\mu}=F_L^{P',\mu'}\), then \(P'\) is irreducible and
\[
             \det(I-PZ)=\det(I-P'Z),\qquad Z=\operatorname{diag}(z).
\]
In particular, one complete exact count law determines every labelled
principal minor. If \(q\) denotes the common period of \(P\) and \(P'\),
then \(F_n^{P,\mu}=F_n^{P',\mu'}\) for all \(n\ge1\) congruent to \(L\)
modulo \(q\). In particular an aperiodic chain determines every count
law, including the initial distribution. For \(d=1\) the assertion is
trivial. No strictly positive holding probability, stationarity of the
starts, or knowledge of the period is required.

Pemmasani [Pe, §5] asks how many visits in one stationary discrete
count law suffice to determine the principal minors. The theorem gives
a uniform polynomial sufficient horizon, including the whole
zero-holding boundary of \(P=I+hQ\). The minors of the generator \(Q\)
are then obtained by the principal-subset expansion of the diagonal
shift, at known \(h>0\). This does not identify the minimal worst-case
horizon. The separate positive-holding result [S] gives a linear upper
bound with a linear lower bound already in the stationary subclass,
and three visits generically there. There is no claim here of a
general linear bound, stability from approximate probabilities, or
polynomial runtime on a compressed count-law input.

## 2. Transfer decomposition and one-coordinate pencils

Put \(D_P(z)=\det(I-PZ)\) and
\(U_{P,\mu}(z)=\det(I-(P-\mathbf1\mu)Z)\). The geometric series
and the rank-one determinant identity give
\[
 G_{P,\mu}(z):=1+\sum_{n\ge1}F_n^{P,\mu}(z)
   =1+\mu Z(I-PZ)^{-1}\mathbf1=U_{P,\mu}(z)/D_P(z).              \tag{1}
\]
Both polynomials are multiaffine of total degree at most \(d\) and
constant coefficient one. Moreover,
\[
                         G_{P,\mu}(v\mathbf1)=1/(1-v)          \tag{2}
\]
for any probability row. The transfer identity is the familiar
discrete resolvent [Pe, Lemma 4.1(b)].

For a strongly connected nonnegative matrix with a positive-length
closed walk through every vertex, its determinant \(D(z)\) is
irreducible over \(\mathbb C\) and uses every variable. Here is a
positivity proof, cf. the more general determinantal criterion cited
in [AA, Lemma 5.1] and [Pe, Lemma 3.1]. For the formal series,
\[
              -\log D(z)=\sum_{k\ge1}\operatorname{tr}((PZ)^k)/k.
\]
Each positive closed walk contributes a positive monomial, so every
coordinate appears. In any factorization of a multiaffine polynomial,
the variables in the nonconstant factors are disjoint, because degrees
in each variable add. Normalize constant terms to one. Such a
factorization would make the logarithm a sum on disjoint variable
sets, although strong connectivity provides a closed walk meeting
both parts, with a positive mixed coefficient. For a general
nonnegative matrix, ordering its strongly connected components gives
a product of their determinants on disjoint variable sets; a singleton
component without a loop contributes 1. The nontrivial factors are
distinct. This also applies to the substochastic components of a
reducible stochastic matrix.

For a determinant factor \(B(z)\) or product of total degree \(s\),
write its nonzero characteristic polynomial as
\[
                         C_B(x,z)=x^s B(z/x).
\]
For a nontrivial component factor, homogenization gives an irreducible
monic polynomial in \(x\) over \(\mathbb C(z)\). Indeed dehomogenizing
at \(x=1\) proves irreducibility in the polynomial ring: a homogeneous
factor dehomogenizing to a constant would be a power of \(x\), and the
top component of \(B\) is nonzero. Gauss's lemma then applies.
Different components give different irreducible monic factors on
disjoint variable sets, so their product is squarefree over
\(\mathbb C(z)\). Eigenvalues identically zero are not represented by
\(C_{D_P}\); they affect only a bounded polynomial part below.

Fix a coordinate \(i\), set \(z_i=t\), and fix all other \(z_j>0\)
generically, meaning outside a finite union of zero sets of nonzero
polynomials. If a nontrivial component factor uses \(z_i\), its
homogenization is \(A(x)+tB_1(x)\) with \(B_1\ne0\). The two
polynomials in \(x\) are coprime over \(\mathbb C(z_j:j\ne i)\)
by irreducibility before specialization. A cleared Bézout
certificate and a nonzero coefficient of \(B_1\) preserve these
properties on generic lines. The specialized pencil is irreducible
over \(\mathbb C(t)\): it is primitive and linear in \(t\) over
\(\mathbb C[x]\), and monic in \(x\). For a component not using
\(z_i\), all roots are constants on the line.

Cancel common factors of each transfer in (1) before taking lines.
The reduced numerator and denominator remain multiaffine, have
degree at most \(d\), and have constant coefficient one. For the
irreducible \(P\), its determinant cannot cancel: by irreducibility
this would make \(G_{P,\mu}\) polynomial, contrary to (2).
In both cases the degree \(s\) of the reduced denominator is at
least 1 by (2). The discriminant, constant term, and resultant
conditions for the reversed reduced denominator and numerator
are nonzero before specialization. Each remains a nonzero
polynomial in \(t\) on a generic coordinate line, by excluding
zeros of a fixed nonzero \(t\)-coefficient of each.
On each such line there are simple partial fractions in the
separate horizon variable \(v\). For \(n\ge d\),
\[
 \begin{split}
  F_n(z(t))&=\sum_{C(\lambda,t)=0}a_\lambda(t)\lambda(t)^n,\\
  a_\lambda&=\frac{V(\lambda,t)}{\lambda^{d-s+1}\partial_x C(\lambda,t)},
                  \qquad V(x,t)=x^d U_{\mathrm{red}}(z(t)/x).
 \end{split}                                                     \tag{3}
\]
Indeed the coefficient of \(1/(1-v\lambda)\) is
\(U_{\mathrm{red}}(z/\lambda)/\prod_{\eta\ne\lambda}(1-\eta/\lambda)\).
The polynomial quotient in \(v\) has degree at most \(d-s<d\)
and contributes nothing. The coefficients of \(C,V\) are affine
in \(t\), and the coefficient of \(x^{s-k}\) in \(C\) has
\(t\)-degree at most \(k\). Moreover \(V\) has total
\((x,t)\)-degree at most \(d\). All the amplitudes in (3) are
nonzero elements of the root fields, by reduction.

## 3. Power terms separate on a coordinate line

Use the Brownawell–Masser projective height bound [BM; FP,
Theorem 5.1]. In a one-variable function field \(K/\mathbb C\)
of genus \(g\), let \(u_1,\ldots,u_m\ne0\) be \(S\)-units with a
\(\mathbb C\)-linear relation, but no proper nonempty subset
linearly dependent over \(\mathbb C\). For \(m\ge3\), multiply
by the nonzero constant coefficients of a relation and apply
the vanishing-sum theorem. The height does not change and satisfies
\[
 -\sum_{\mathfrak p}\min_j\operatorname{ord}_{\mathfrak p}u_j
          \le {m-1\choose2}(|S|+2g-2).                         \tag{4}
\]
By the product formula, the left-hand side bounds the ordinary
pole degree \(h_K(u_i/u_j)\) of every pair ratio. If \(m=2\)
the ratio is constant directly. Applying such minimal dependent
sets to recurrence zeros is classical [FP, Theorem 2.1 and §4].
Here we use a polynomial normalized bound uniform over all
entries of both matrices rather than bound the splitting degree.

Take a common splitting field \(K/\mathbb C(t)\) of the two
polynomials \(C\) from (3) and put \(e=[K:\mathbb C(t)]\).
For each \(C\) of degree \(s\), its constant term, discriminant
and \(\operatorname{Res}_x(C,V)\) have \(t\)-degrees at most
\[
                             1,\quad 2s-2,\quad s+d.
\]
The discriminant has degree \(2s-2\) in the coefficients.
The resultant has degree \(s\) in the coefficients of \(V\)
and at most \(d\) in those of \(C\). All three polynomials are
nonzero. Take \(S\) to be the places over their zeros for both
chains or over infinity. There are at most \(8d-1\) underlying
base points, so \(|S|/e\le8d-1\). Each root and amplitude in
(3) is a unit off \(S\): roots are integral at finite places
by monicity, and off the selected points the products of roots,
root differences and numerator evaluations are units.

Branching can only occur at infinity or at a zero of one of
the discriminants. At any other finite point the local analytic
simple roots already split both polynomials. There are at most
\(4d-3\) possible branching points, and by Riemann–Hurwitz in
characteristic zero each contributes at most \(e\) to the
ramification sum. Thus
\[
                   (|S|+2g-2)/e\le(8d-1)+(4d-5)=12d-6.      \tag{5}
\]
Roots have pole order at infinity at most that of \(t\): substituting
\(x=t y\) and dividing the monic equation by \(t^s\) gives
coefficients integral at \(t^{-1}=0\). Both polynomials evaluated
in the numerator and denominator of \(a_\lambda\) in (3) have
total degree at most \(d\). Each therefore has pole degree at
most \(de\), all from infinity, so \(h_K(a_\lambda)/e\le2d\);
an amplitude ratio has normalized height at most \(4d\).
If \(\lambda/\eta\) is nonconstant, it already lies in
\(\mathbb C(t,\lambda,\eta)\), of degree at most \(d^2\) over
\(\mathbb C(t)\). Its height there is a positive integer and
scales by extension degree. Consequently
\[
                             h_K(\lambda/\eta)/e\ge1/d^2.     \tag{6}
\]

In any minimal constant-linear dependence of the at most \(2d\)
terms \(a_\lambda\lambda^L\) from both chains, (4)–(5) give the
normalized height of every term ratio less than \(24d^3\);
for two terms use zero. A nonconstant root ratio in that
dependence would therefore give \(L/d^2<24d^3+4d\) by (6) and
subadditivity of heights. This is impossible for \(d\ge2\) and
\(L\ge25d^5\). Thus a dependence lies inside a single class of
roots proportional by nonzero constants on the specialized line.
The spans of the terms from different classes form a direct
sum: choose a basis among the terms in each class, and a
dependence of their union would have a minimal subset crossing
classes. If the two \(F_L\)'s agree, their contributions from
each constant-ratio class consequently agree separately.

## 4. The Perron class gives the full determinant

For the irreducible \(P\), \(\lambda_+(z)=\rho(PZ)>0\) is
simple for all positive \(z\). On a generic coordinate line
its pencil \(C\) is irreducible by §2. Two roots in ratio
\(c\in\mathbb C^*\) of this one pencil imply that
\(c^{-s}C(c x,t)=C(x,t)\), by irreducibility. Thus scaling by
\(c\) permutes the finite nonzero spectrum, so \(|c|=1\).
A root proportional to the Perron root in particular stays
peripheral for positive \(z\). The peripheral eigenvalues are
simple and their phases are the \(q\)-th roots of unity for the
graph period \(q\), unchanged by positive diagonal scaling.

For the first chain its Perron-class contribution cannot vanish
on generic lines with fixed coordinates sufficiently close to 1.
At \(z=\mathbf1\), (2) gives amplitude 1 at the Perron root and
amplitude 0 at each other peripheral root, by taking the
coefficients of their simple reciprocal poles. These amplitudes
vary continuously near \(\mathbf1\) on the positive orthant
since the peripheral roots stay simple, even if some other
roots coincide there. After division by \(\lambda_+^L\), the
class sum is \(a_+(z)+\sum_{\lambda=c\lambda_+,\,c\ne1}c^L a_\lambda(z)\).
It is nonzero near \(\mathbf1\), since all other terms have
small magnitude and \(|c|=1\). The neighbourhood can be chosen
independently of the class subset and of \(L\).

Fix \(i\). By §3 that nonzero class must contain a pole root of
the transfer for \(P'\). The Perron root of \(PZ\) is nonconstant
in \(t\) by the irreducibility of its pencil, which depends on
\(t\). A matching root cannot come from any component not
containing \(i\), since those are constant in \(t\). Thus the
component \(B\) of \(P'\) containing \(i\) supplies a nonzero root;
a singleton without a loop is impossible. Its full component
pencil is irreducible by §2 and is included in the reduced
denominator if it contributes a root. If the matching root is
\(c\lambda_+\), monic irreducibility implies the full nonzero
spectrum of this component pencil is \(c\) times that of \(PZ\)
on the line. Taking the maximum modulus gives
\[
                      \rho(P'_B Z_B)=|c|\rho(PZ)              \tag{7}
\]
on the positive line, with \(c\) possibly depending on the
fixed coordinates. Hence
\(\partial_i\log\rho(P'_B Z_B)=\partial_i\log\rho(PZ)\) on
the generic lines near \(\mathbf1\) and then throughout
a positive neighbourhood there by continuity of simple Perron roots
and their derivatives.

At \(\mathbf1\) the latter derivative equals the positive
stationary weight \(\pi_i\): the simple-eigenvalue derivative
has right vector \(\mathbf1\) and left vector \(\pi\), and
\(\pi P=\pi\). For any fixed component \(B\) of \(P'\), the sum
of the former derivatives over \(i\in B\) is 1 by homogeneity
of its Perron root. Thus \(\sum_{i\in B}\pi_i=1\), impossible
for a proper component. This proves irreducibility of \(P'\).

Now the two full Perron roots have all log-partial derivatives
equal in a box around \(\mathbf1\), and their ratio there is
1 by stochasticity. The two irreducible monic nonzero
characteristic polynomials have a common root for every point
of that box, so the resultant vanishes identically. Their
irreducibility over \(\mathbb C(z)\) and their monic
normalization force equality, and reversing gives \(D_P=D_{P'}\).
The analogous use of an irreducible determinant and the Perron
branch in an additive diagonal convention is [Pe, Lemmas 3.2–3.3].
The recovery from the effective radius on the entire positive cone
is already [DDZ, Theorem 2.1].

## 5. Horizons in the observed period class

The common determinant fixes the peripheral spectrum at
\(\mathbf1\), hence the period \(q\). Neither determinant now
cancels. On every generic coordinate line the eigenvalue list is
common to the two transfers. Any constant ratio of two roots
is a \(q\)-th root of unity: as in §4 the rotation acts on the
whole spectrum, hence sends the Perron eigenvalue to a peripheral
one. For each class, §3 says its amplitude differences, summed
with factors \(c^L\), vanish. The factors do not change for
\(n\equiv L\bmod q\), so the same \(F_n\)'s agree on every
generic line, and identically, for \(n\ge d\) in this residue.

The part of the transfer difference in residue \(\ell=L\bmod q\)
is \((U_\ell-U'_\ell)/D\), where the subscripts select total
degrees in that residue: every term in the determinant has
degree divisible by \(q\) because it comes from a disjoint
cycle collection. All long layers of this fraction vanish, so
it is polynomial. Since \(D\) has degree 1 in every variable
and the numerator is multiaffine, a nonzero polynomial quotient
would have to be constant. The numerator has constant term zero,
so the quotient vanishes. This proves the claim for all \(n\ge1\).
For arbitrary starts one cannot demand all residues in general:
on a deterministic \(q\)-cycle two different labelled starting
vertices have the same counts at every multiple of \(q\), but
not at visit one.
