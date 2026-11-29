# Additive radix folding and compact defining ideals

## 1. Input and exact conclusions

Let \(k=\mathbb F_p\), with \(p\) supplied in binary, or \(k=\mathbb Q\).
Let \(\mathbf t=(t_1,\ldots,t_s)\) and \(K=k(\mathbf t)\).
For a radix \(b\ge2\) written in binary let \(\phi\) fix \(k\) and
substitute \(\mathbf t^b\) for \(\mathbf t\). Given explicitly listed
sparse polynomials \(P_1,\ldots,P_d\in k[\mathbf t]\) with zero constant
coefficient, define
\[
 F_i(\mathbf t)=\sum_{j\ge0}P_i(\mathbf t^{b^j}),\qquad
 F_i(0)=0,\qquad F_i-\phi(F_i)=P_i.                             \tag{1}
\]
The exponents are nonnegative tuples with binary entries. The sums
make sense in the formal power series ring; each positive total
degree uses only finitely many terms.

In positive characteristic keep an *operator* indeterminate \(T\)
separate from the input variables. For \(u(T)=\sum_j c_jT^j\) let
\(u^\sharp(X)=\sum_j c_j X^{p^j}\) be its additive polynomial.
A compact presentation writes \(c_j,j\), not a dense polynomial in
\(X\). All variable priorities below are fixed before looking at
\(P_i\). In characteristic zero only linear forms are needed.

**Theorem.** Deterministic polynomial bit time suffices to compute
a compact defining ideal of \(F_1,\ldots,F_d\) over \(K\). Its
generators, at distinct pivot indices \(i\), are
\[
                    \sum_{j=1}^{d} u_{ij}^\sharp(X_j)-R_i(\mathbf t),
                  \qquad R_i\in k[\mathbf t],                 \tag{2}
\]
with monic graded-lexicographic leading monomials \(X_i^{p^{h_i}}\),
and each \(R_i\) in sparse representation. Every polynomial relation
belongs to this ideal, not just to its radical. The normal monomials
are exactly those having exponent below \(p^{h_i}\) at each pivot.

Consequently the nonpivot original functions are algebraically
independent over \(K\); if their set is \(S\), then
\[
              [K(F_1,\ldots,F_d):K(F_j:j\in S)]
                         =p^{\sum_i h_i}.                      \tag{3}
\]
The transcendence degree is \(|S|\). If \(b\) is a pure power of
\(p\), there are no nonpivots and this is the exact finite separable
degree over \(K\). Otherwise \(S\) can be nonempty, and the relative
extension in (3) need not be separable. In characteristic zero (2)
instead consists of linear equations in the \(X_j\), so the
corresponding extension in (3) has degree 1.

The presentation is compositional: adjoining any finite collection
of normalized multiplicative first-order solutions creates no mixed
relations beyond the separate marginal ideals (§7).

This identifies exact algebraic relations of finite abstract
additive representations, not the values of a Mahler function
at an algebraic point. It does not depend on listing a dense series,
expanding \(X^{p^{h_i}}\), or constructing an extension field.
No bit-complexity guarantee is asserted for reducing an arbitrary
huge supplied polynomial in \(X\); the algorithm constructs a
complete compact presentation and its field invariants.

## 2. Rational gauges are polynomial gauges

For a nonzero exponent tuple \(\ell\), let its \(b\)-chain be
the set of integer tuples \(b^j\ell_0\), \(j\ge0\), where
\(\ell_0\) is not divisible coordinatewise by \(b\).
Every \(\ell\ne0\) is in exactly one such chain. For a sparse
polynomial \(P\) with constant term zero, its plain folded
coefficients are the sums of its coefficients on these chains.

If \(R-\phi(R)=P\) for a rational \(R=U/V\) in lowest terms,
then the pole divisors of \(R\) and \(\phi(R)\) on affine space
are equal: a pole of unequal order or occurring in only one
term could not disappear on subtraction. This can be checked
over an algebraic closure; numerator and denominator have no
common hypersurface there. That coprimality remains true after
pullback by the finite coordinate power map, because a common
irreducible hypersurface would have a hypersurface as image in
the original common zero set. The degree of the pulled back
denominator is \(b\deg V\), and equality of the pole divisors
makes that denominator associated to \(V\) by a nonzero constant.
Thus \(\deg V=0\). This argument includes the coordinate
hyperplanes and purely inseparable power maps.

On a chain write \(P_h\) for its coefficient and \(r_h\) for a
coefficient of \(R\); then \(P_h=r_h-r_{h-1}\) with \(r_{-1}=0\).
Finite support is possible exactly when the chain sum is zero.
The prefix sums give the unique solution with constant term zero;
it is also the corresponding series (1). Its sparse representation
is computable by repeated division of each tuple by \(b\) and
filling gaps on a chain. The number of possible gaps is at most
the largest bit length of a written exponent coordinate. In
particular this rationality test and normalized gauge use time
polynomial in the sparse binary input. The proof applies over
either of the ground fields, and the criterion also rules out
an additional rational gauge over an extended constant field.

## 3. Why there are no hidden nonadditive relations

We prove the structural step for any field \(k\) in (1). The
constants of \(\phi\) inside \(\operatorname{Frac} k[[\mathbf t]]\)
are exactly \(k\). Indeed embed that fraction field into the
iterated Laurent series field
\(k((t_1))\cdots((t_s))\). Its nested leading exponent vector
scales by \(b\) under \(\phi\). A fixed element has leading
exponent vector zero unless it is zero. Subtract the corresponding
coefficient in \(k\): if anything remains, its leading exponent
vector is strictly higher in the nested lexicographic order and
is not zero, a contradiction. The embedding and \(\phi\) commute
because coordinatewise powering dilates all exponents.

Say that a **reduced relation** is a polynomial relation in which
the individual degrees at any specified list of constrained
coordinates are below specified positive limits. The limits
may be absent. Suppose there is a nonzero reduced relation
\(Q\in K[X_1,\ldots,X_d]\). Choose one with smallest graded-lex
leading monomial and normalize its leading coefficient to 1.
The transform
\[
                        Q\longmapsto \phi(Q)(X-P)
\]
applies \(\phi\) to the coefficients, then translates each
variable by \(-P_i(\mathbf t)\). It takes relations to relations
because \(\phi(F)=F-P\). It preserves all individual limits
and the leading monomial and coefficient. The difference with
\(Q\) is a reduced relation of smaller leading monomial unless
it is identically zero. Therefore this \(Q\) is fixed by the
transform.

For a nonzero multi-index \(\beta\), let \(\partial^{[\beta]}Q\)
denote its Hasse derivative, the coefficient of \(Z^\beta\) in
\(Q(X+Z)\). It commutes with coefficient substitution and with
translation in \(X\). Evaluating the resulting fixed polynomial
at \(F\) gives an element fixed by \(\phi\), hence a constant
of \(k\). Subtracting that constant gives a reduced relation of
strictly smaller total degree unless the derivative itself is
constant as a polynomial. By minimality all positive-order
Hasse derivatives are constant polynomials. It follows that
\[
                      Q(X+Z)=Q(X)+Q(Z)-Q(0).
\]
A polynomial with this property is a linear form plus a constant
in characteristic zero. In characteristic \(p\) its nonconstant
monomials must be \(X_j^{p^a}\). Indeed a monomial using two variables
admits an interior split with binomial coefficient 1, and a
one-variable exponent not a power of \(p\) admits an interior
split with nonzero binomial coefficient, by base-\(p\) expansion of
\((X+Z)^m\). No two different exponents can cancel a given split.
Since \(Q\) is fixed by the transform, its nonconstant coefficients
now satisfy \(\phi(c)=c\); they belong to \(k\).
This proves that a nonzero reduced relation necessarily gives
a nonzero linear or additive-polynomial relation **with the same
individual limits**. It also shows that the remaining rational
constant term has an explicit polynomial gauge by §2, as follows.

For a tuple \(u_j(T)\in\mathbb F_p[T]\), applying \( ^\sharp\)
to (1) shows that
\[
  G=\sum_j u_j^\sharp(F_j),\qquad
  G-\phi(G)=\sum_j u_j^\sharp(P_j).
\]
This commutes with \(\phi\) and remains additive since the
coefficients are in the prime field. Thus \(G\in K\) exactly
when the folded coefficients of the right-hand side vanish,
and in that case \(G=R\) is the unique zero-constant polynomial
gauge from §2. In characteristic zero the same statement uses
a tuple of constants in \(k\) and ordinary linear combinations.

## 4. The operator matrix over the prime field

Scaling all exponents in a plain \(b\)-chain by \(p\) sends them
into one plain \(b\)-chain. The following recoding incorporates this
scaling on **all shifts** of the input. For each nonzero tuple
write the tuple as \(m\mathbf v\), where \(\mathbf v\) is primitive,
and write \(b=p^\nu c\), \(p\nmid c\).

If \(c>1\), write
\[
        m=p^\alpha s_0 c^h,\qquad
        p\nmid s_0,\quad c\nmid s_0,\quad h\ge0 .
\]
This factor extraction uses successive division by \(p\) and by
\(c\) (which need not be prime). Within each fixed index
\((\mathbf v,s_0)\), multiplication by \(b\) adds \((\nu,1)\)
to \((\alpha,h)\). Two such pairs are in the same \(b\)-chain
if and only if \(\alpha-\nu h\) agrees: when their \(h\)'s are
ordered, the larger pair is obtained from the smaller by the
number of \(b\)-multiplications given by their difference.
Multiplication by \(p\) adds one to \(\alpha-\nu h\).
Thus represent the plain folded coefficients of each \(P_i\)
at this index by a Laurent polynomial in \(T\), with the term
for \(m\mathbf v\) placed at \(T^{\alpha-\nu h}\).
The labels \((\mathbf v,s_0)\) do not change under shifts
by \(p\), so only those in the input are needed. The
multiplication by \(T\) encodes \(P_i^p\), since coefficients
are in \(\mathbb F_p\). Multiplying each row by a power of
\(T\), common to that row, can make all entries ordinary
polynomials without changing the kernel.

If \(c=1\), then \(\nu\ge1\). Write \(m=p^\alpha s_0\),
\(p\nmid s_0\). The \(b\)-chains at each
\((\mathbf v,s_0)\) are indexed by \(\alpha\bmod\nu\)
and multiplication by \(p\) shifts cyclically. So place the
coefficients in the same row and column as above, using
\(T^{\alpha\bmod\nu}\) in \(\mathbb F_p[T]/(T^\nu-1)\).

Denote the resulting matrix by \(M\). Either way the exact
module of additive relation vectors is
\(\mathcal L=\{u\in\mathbb F_p[T]^d:M u=0\}\);
in the pure case the equality is taken modulo \(T^\nu-1\).
The matrix has polynomial written size and its ordinary
\(T\)-degrees are bounded numerically by a polynomial:
\(\alpha,h\) are at most the bit lengths of the \(m\)'s, and
\(\nu\) is at most the bit length of \(b\). This is much
smaller than the degrees \(p^j\) of the corresponding additive
polynomials in \(X\).

## 5. A bit-polynomial module basis with distinct leading positions

We give an elementary finite-field algorithm, rather than assuming
that Smith transformations over an algebraic extension descend
to the ground field. On the monomials \(T^j e_i\) of module
vectors order first by degree and then by the chosen variable
priority. For each coordinate \(i\) that is the leading
position of some element of \(\mathcal L\), choose a vector
\(g_i\) with that leading position and smallest possible leading
degree \(h_i\), normalized to have leading coefficient 1.

These vectors form a polynomial module basis. Any nonzero module
vector can have its leading term canceled by a multiple of the
chosen vector for its leading position, by the minimality of
\(h_i\). Repeating lowers the leading term until it is zero.
Conversely in a combination of the \(g_i\)'s the largest of
the leading terms of the nonzero products is unique (their
positions differ), so it cannot cancel. In particular the
largest degree of a nonzero product gives the degree of that
combination. If a fraction-field spanning set of polynomial
vectors in this module has degrees at most \(D\), each
\(h_i\le D\); otherwise no member of that spanning set could
use a basis vector of greater degree.

For an ordinary matrix \(M\) with entry degrees at most
\(\Delta\), a rank-\(r\) minor gives a fraction-field basis for its
kernel by Cramer's rule: choose one free position at a time,
put the minor there, and assign the dependent positions by
cleared minors. These polynomial vectors have degrees at most
\(r\Delta\) and span, because the selected rows span all rows
over the fraction field. We may use the cap \(d\max(1,\Delta)\)
without calculating \(r\). In the modulo case the vectors
\((T^\nu-1)e_i\) alone already give a fraction-field spanning
set of degree \(\nu\); thus use cap \(\nu\). This case has
all \(d\) leading positions.

Compute the vector space of all kernel vectors up to the
corresponding cap by ordinary Gaussian elimination over
\(\mathbb F_p\) on the unknown polynomial coefficients.
The equations simply equate coefficients of \(Mu\), or
coefficients of its remainder on division by \(T^\nu-1\).
With columns ordered by decreasing module monomial,
row-echelon pivots in a basis of this solution space are
exactly the possible leading monomials in the bounded space.
Indeed the first chosen pivot of any nonzero combination
cannot cancel, and every pivot occurs in its own basis row.
For each leading position select the row with the smallest
pivot in that position. The cap just proved ensures these
are valid \(g_i\)'s of the full kernel. All matrix dimensions,
degrees, and finite-field bit operations are bounded by a
polynomial in the written input. In characteristic zero simple
linear algebra on the matrix of plain chain sums gives the
linear kernel and its distinct leading positions.

For each \(g_i\), apply its listed additive operators to the
original sparse \(P_j\)'s, then recover the sparse gauge
\(R_i\) by §2. Computing a \(p^a\)-th power of a written
polynomial over \(\mathbb F_p\) merely scales each exponent
tuple by \(p^a\), without expanding terms. The bound on
operator degrees therefore gives polynomial bit sizes for
the shifted exponents and for the explicitly recovered
gauge terms. In characteristic zero the sparse shifts are
just the original terms; coefficient bit complexity uses
ordinary exact rational matrix calculations and linear
combinations.

## 6. The exact ideal and the field invariants

The generator associated with \(g_i=(u_{ij})_j\) is (2).
Its leading monomial is \(X_i^{p^{h_i}}\), because converting
\(T^a e_j\) to \(X_j^{p^a}\) preserves the degree/priority
ordering. In characteristic zero it is \(X_i\).
Division by these monic polynomials lets one reduce any relation
to one with individual exponents below each pivot power:
replace any divisible monomial at the largest current such term;
all new terms are smaller in the fixed monomial ordering.
This terminates and preserves evaluation at \(F\).

If there is a nonzero reduced relation after such a division,
§3 finds a nonzero additive-polynomial relation with those
same degree restrictions, or a linear one in characteristic zero.
Its module vector belongs to \(\mathcal L\) (or to the
constant linear kernel) but has no term divisible by any
leading term \(T^{h_i}e_i\) of its chosen basis vectors.
This contradicts the leading-position property of §5.
Therefore the generators produce every relation, and the
monomials satisfying the degree restrictions are linearly
independent over \(K\), as well as spanning the quotient.
Equivalently they give the exact normal form, not only the
normal form of a candidate ideal.

In particular the nonpivot variables have no relations.
The quotient is finite free over the polynomial ring in
those variables, on the basis of all bounded pivot monomials.
Passing to the fraction field of the nonpivot polynomial
ring preserves that basis: any dependence could be cleared
of denominators to give a reduced relation. The resulting
finite-dimensional domain is a field, proving (3).
For pure radix \(b=p^\nu\) every original \(F_i\) satisfies
the separable equation \(X^b-X+P_i=0\), so the resulting
finite extension over \(K\) is separable. No assertion of
separability is made for the relative extension in the other
case: for instance, if \(P_2=P_1^p\), then \(F_2=F_1^p\)
and the leading power \(X_1^p\) leaves \(F_2\) as a nonpivot with
a purely inseparable extension of degree \(p\) when \(F_1\)
is transcendental.

For a small mixed-radix example, over \(\mathbb F_2\) at
\(b=6\) the tuples on a primitive ray with scalar indices
\(1,2,3,6\) have respective \(T\)-locations
\(1,T,T^{-1},1\) in the same row.
Thus the series \(F_1,F_2,F_3,F_6\) corresponding to these
four monomial inputs satisfy
\(F_2=F_1^2\), \(F_3^2=F_1+t\), and \(F_6=F_1-t\);
the folded equality of \(3\) and \(1\) arises after applying
one Frobenius since \(2\cdot3=6\).
Here \(F_1\) is transcendental, since a nonzero operator
polynomial in \(T\) cannot annihilate its column.
For pure radix \(b=4\) over \(\mathbb F_2\), \(P=t+t^2\)
has column \(1+T\) modulo \(T^2-1=(T+1)^2\).
It has pivot degree 1 and the resulting nonrational
normalized series satisfies \(F^2+F=t\), degree 2 rather
than the raw upper bound 4 from \(F^4-F=P\).

## 7. Joining additive and multiplicative sectors

Let \(Z_j\) be any finite family of formal series units with
\(Z_j=A_j\phi(Z_j)\) and \(A_j\in K^\times\). This part does not
assume the \(A_j\) are sparse binomial products, and holds over
either ground field. In the polynomial ring in the additive
variables and Laurent ring in the multiplicative variables,
the joint defining ideal for \((F,Z)\) is the sum of the two
extended marginal defining ideals. In particular, whenever the
multiplicative marginal also has a compact computable presentation,
the combined presentation is obtained by concatenation.

Here is a proof that rules out genuinely mixed relations.
Two integer exponent vectors \(u,v\) on the \(Z\)'s are in the
same class when \(A^u/A^v\) is a rational coboundary
\(R/\phi R\). In that case \(Z^u/(R Z^v)\) is dilation-invariant
in the formal fraction field, so \(Z^u/Z^v\in K\) by §3.
The corresponding binomial is a marginal relation. In a putative
joint relation, use such binomials to replace all multiplicative
monomials in a class by one chosen representative \(Y^{u_\lambda}\).
Reduce each remaining coefficient in the additive variables by
the generators (2). If these reductions do not make the entire
polynomial zero, it is a nonzero reduced relation of the form
\[
                     \sum_{\lambda\in J}
                          Y^{u_\lambda} Q_\lambda(\mathbf t,X)=0
                          \quad\text{at }(F,Z),
\]
where the classes are distinct and all \(Q_\lambda\) obey the
additive individual degree bounds of §6.

Fix that finite set \(J\). Choose a nonzero reduced relation
supported within \(J\) with smallest leading pair, ordering \(J\)
in any fixed order and using graded lexicographic order on
the additive monomials within a class. Normalize its leading
coefficient to 1, and call the leading class \(\lambda_0\).
Apply \(\phi\) to all coefficients, replace \(X\) by \(X-P\)
and each \(Y_j\) by \(Y_j/A_j\), and multiply by \(A^{u_{\lambda_0}}\).
The new relation stays reduced and has the same leading pair
and coefficient. Their difference would be a smaller nonzero
reduced relation, so they agree term by term. For each active
class its leading additive coefficient \(q_\lambda\in K^\times\)
consequently satisfies
\[
          q_\lambda=A^{u_{\lambda_0}-u_\lambda}\phi(q_\lambda).
\]
The definition of the classes forces every active class to
equal \(\lambda_0\). Since \(Z^{u_{\lambda_0}}\ne0\), the remaining
reduced \(Q_{\lambda_0}\) would be a nonzero relation among the
additive solutions alone, contrary to §6. Thus no extra joint
relations survive. The proof uses the first-order translation
and scalar multiplication structure, not an assertion about
arbitrary triangular systems or about values at special points.
