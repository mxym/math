# Exact determinant-field realizability for abelian rational projective groups

## 1. Invariant and result

Let \(d\ge 1\) and let \(G\) be a finite abelian subgroup of
\(\operatorname{PGL}_d(\mathbb Q)\). In what follows, “abelian” is
a condition on *projective classes*: their rational matrix
representatives need not commute. For a rational representative
\(A_g\) of \(g\), define
\[
 \Delta(g)=|\det A_g|\pmod{\mathbb Q_{>0}^{\times d}},\qquad
 \alpha_g=|\det A_g|^{1/d}>0.
\]
Write \(D=\Delta(G)\). This subgroup of positive rational scalars
modulo \(d\)-th powers is identified via positive \(d\)-th roots
with the group of classes of \(\alpha_g\) modulo \(\mathbb Q_{>0}\).
The given embedding, not just the abstract group \(G\), determines
these classes.

The least real field of a finite lift in these coordinates is
\(K=\mathbb Q(\alpha_g:g\in G)\). Indeed the normalized matrices
\(\{\pm \alpha_g^{-1}A_g:g\in G\}\) are a finite group: normalized
products differ from the chosen normalized representative by at
most a sign. Conversely, any matrix in a real finite lift above
\(g\) is \(c A_g\) with real \(c\ne0\), and its determinant has
absolute value 1, so \(c=\pm\alpha_g^{-1}\). Comparing any nonzero
entry gives \(\alpha_g\) in the field. Moreover
\[
                          [K:\mathbb Q]=|D|.                    \tag{1}
\]
To see this, choose one positive representative for each scale
class. Their rational span is a finite-dimensional domain closed
under multiplication and containing 1, hence a field, and equals
\(K\). Any pair of distinct representatives is linearly
independent over \(\mathbb Q\), since their quotient is not rational.
Each is a positive root of a rational number. The real-radical
independence theorem of Besicovitch, or the real-root formulation
of Carr--O'Sullivan, Theorem 1.1 (with a common exponent \(d\)),
makes the entire set linearly independent. That theorem and
the normalization argument are inputs, not novelty claims.

**Theorem 1 (exact dimension spectrum).** Let \(D_*\) be any
abstract finite abelian group, and write
\[
  D_*\simeq D_o\times \prod_{i=1}^r C_{2^{e_i}},
       \qquad |D_o|\text{ odd},\quad e_i\ge1,\quad L=\sum_i e_i.
\]
There exists a finite abelian \(G\le\operatorname{PGL}_d(\mathbb Q)\)
with \(\Delta(G)\simeq D_*\) if and only if
\[
                 |D_o|\,2^{\,L-\lfloor r/2\rfloor}\mid d.       \tag{2}
\]
The empty \(2\)-part has \(r=L=0\). Formula (2) classifies the
abstract determinant image, not every prescribed subgroup of
\(\mathbb Q_{>0}/\mathbb Q_{>0}^{\times d}\), and not every possible
projective group \(G\) having that image.

**Theorem 2 (extremal order and rational normal form).** If
\(d=2^a d_o\), \(d_o\) odd, then every such \(G\) satisfies
\[
                         |D|\mid 2^{2a}d_o.                    \tag{3}
\]
The maximal lift-field degree is \(2^{2a}d_o\), and the determinant
images at that value are precisely \(C_2^{2a}\times D_o\) with
\(|D_o|=d_o\). A group attaining that value has \(\Delta:G\to D\)
injective. There is a rational change of coordinates in which
\(V=\mathbb Q^d=E\otimes_{\mathbb Q} W\), with
\([E:\mathbb Q]=d_o\) and \(\dim_{\mathbb Q}W=2^a\), and the two
primary parts of \(G\) act as follows:
* The odd part is represented by multiplication on \(E\) and the
  identity on \(W\). In a real embedding \(E\) is exactly the least
  real lifting field for this odd part.
* The \(2\)-part is \(C_2^{2a}\), represented on \(W\) by rational
  square-scalar matrices with nondegenerate scalar commutator
  form and independent positive magnitude square classes. Its
  rational representative algebra on \(W\) is the split central
  simple algebra \(\operatorname{End}_{\mathbb Q}(W)\).

Conversely this tensor form, with the odd-part determinant
image of order \(d_o\) and the specified independent square
classes, attains (3). The extremal description is a structural
statement, not uniqueness of the rational conjugacy class or of
the fields. No rationality claim is made for individual normalized
representatives just because the representative algebra is split.

## 2. Simultaneous central-field divisibility

Abelian projective classes have scalar commutators. The commutator
of rational lifts has rational scalar and determinant 1; that
scalar is \(1\) or \(-1\). In odd dimension it is necessarily 1.
The rule
\[
    b(g,h)I=A_g A_h A_g^{-1}A_h^{-1}
\]
is therefore a well-defined alternating bicharacter
\(b:G\times G\to\{\pm1\}\): rescaling lifts has no effect, and
the centrality of all commutators verifies bilinearity. Let
\(R=\{g:b(g,h)=1\ \forall h\}\); it contains all squares of \(G\).
Then \(G/R\) is an elementary abelian group with a nondegenerate
alternating pairing over \(\mathbb F_2\). Its order is \(s^2\)
with \(s=2^k\). A symplectic basis follows by choosing a pair with
nonzero pairing and passing to its orthogonal complement,
repeating until the space is exhausted.

Consider the subalgebra
\[
                 E=\mathbb Q[A_r:r\in R]\subset\operatorname{End}_{\mathbb Q}(V).
\]
The lifts at \(R\) commute with every lift and are semisimple:
each has a positive power in \(\mathbb Q^\times I\), so its
minimal polynomial divides a separable binomial. They are
simultaneously diagonalizable over \(\mathbb C\). It follows that
the finite-dimensional commutative \(E\) is reduced, hence a
product \(\prod_j E_j\) of number fields; every factor acts on a
nonzero summand \(V_j\). Write \(m_j=\dim_{E_j} V_j\).

For each embedding \(E_j\hookrightarrow\mathbb C\), the chosen
basis lifts for \(G/R\) give invertible matrices on the
\(m_j\)-dimensional complex space. Squares of these lifts are
nonzero scalars there, because their projective squares are in
\(R\). Their signed commutators are still precisely \(b\); no
choice of central embedding can turn a \(-I\) into \(I\).
For symplectic pairs \(X_i,Y_i\), scale each \(X_i\) over
\(\mathbb C\) to have square 1. The \(X_i\) commute and have a
joint eigenspace decomposition with labels in \(\{\pm1\}^k\).
The invertible \(Y_i\) flips the \(i\)-th sign and preserves all
other signs, hence bijects the corresponding eigenspaces.
Starting from any nonzero joint eigenspace shows that all \(s\)
are present with equal dimension. Thus
\[
                  s\mid m_j\quad\text{for every }j,\qquad
                  d/s=\sum_j[E_j:\mathbb Q](m_j/s).             \tag{4}
\]
This verifies the dimension obstruction in each individual
complex central fibre, not just in the entire rational module.

Let \(D_R=\Delta(R)\). An element \(A_r\) acts on \(V_j\)
as multiplication by some \(x_{r,j}\in E_j^\times\).
If \(A_r^n=c I\) with \(c\in\mathbb Q^\times\), then
\(x_{r,j}^{n}=c\) and
\[
               |\sigma(x_{r,j})|=|c|^{1/n}=\alpha_r
\]
for every complex embedding \(\sigma\). The last equality follows
also by taking absolute determinants of the power identity.
The absolute-value homomorphism kills \(\mu(E_j)\), the roots
of unity, and sends rational scalars to rational positive
scalars. Consequently \(D_R\) is a quotient of a subgroup of
\[
          t(E_j/\mathbb Q)
           =\operatorname{Tor}\big(E_j^\times/
                                   (\mathbb Q^\times\mu(E_j))\big):
\]
use the subgroup generated by the \(x_{r,j}\) classes and the
fixed embedding's absolute value. Van Tieghem's divisibility
theorem gives \(|t(E_j/\mathbb Q)|\mid [E_j:\mathbb Q]\).
For clarity, a short proof of the field theorem in this setting
is supplied below. In particular
\[
                        |D_R|\mid [E_j:\mathbb Q]\ \forall j,
            \qquad     |D_R|\mid d/s.                           \tag{5}
\]
The simultaneous nature of (4) and (5) is essential. One need
not multiply different field degrees, nor assume they are
linearly disjoint.

Here is the classical field argument, for an inclusion of number
fields \(J\subset F\). The group \(t(F/J)\) is killed by
\([F:J]\): if \(x\) represents a torsion class, some positive
power is in \(J^\times\), and \(x^{[F:J]}/\operatorname{N}_{F/J}x\)
is a root of unity. In a finite Galois extension, Hilbert 90
identifies \(t\) with \(H^1(\operatorname{Gal}(F/J),\mu(F))\)
via \(\sigma(x)/x\); it is therefore finite. In cyclic degree
\(n\), the cohomology is a subquotient of the cyclic module
\(\mu(F)\) and killed by \(n\), so its order divides \(n\).
For any tower \(J\subset M\subset F\), inclusion at the bottom
and the quotient at the top give an exact sequence
\(1\to t(M/J)\to t(F/J)\to t(F/M)\) at its first two terms:
for the kernel, remove a root of unity to put a representative
in \(M^\times\). Roots of unity of a larger field do not spoil
injectivity of the bottom map since a root of unity in the
smaller field is already a root of unity of that field. This
also proves finiteness in non-Galois extensions by inclusion
in the normal closure.

For a prime \(\ell\), take a Galois closure \(P/J\), put
\(H=\operatorname{Gal}(P/F)\), and choose an \(\ell\)-Sylow
\(H_\ell\) of \(H\) contained in an \(\ell\)-Sylow \(G_\ell\)
of \(\operatorname{Gal}(P/J)\). The fixed fields \(F'=P^{H_\ell}\)
and \(J'=P^{G_\ell}\) satisfy \([J':J]\) prime to \(\ell\),
and \([F':J']=[F:J]_\ell\), the exact \(\ell\)-part.
A chain of index-\(\ell\) inclusions of intermediate subgroups
of the finite \(\ell\)-group gives a tower from \(J'\) to \(F'\)
of cyclic extensions of degree \(\ell\). Exactness along the
tower, together with the norm bound at \(J'/J\), gives
\(|t(F'/J)|_\ell\le [F:J]_\ell\). The inclusion of \(t(F/J)\)
then proves \(|t(F/J)|\mid [F:J]\). This is the classical
Van Tieghem argument, no new field divisibility is asserted.

## 3. The least-dimension lower bound

The natural map \(G/R\to D/D_R\) is surjective, so the latter
is elementary abelian of order \(2^t\). Its rank satisfies
\(t\le 2k\) and \(t\le r\). The odd-order subgroup of \(D\)
lies in \(D_R\). Thus (5) gives both \(|D_o|\mid d\) and
\[
 v_2(d)\ \ge\ k+L-t
       \ \ge\ L-\lfloor t/2\rfloor
       \ \ge\ L-\lfloor r/2\rfloor.                             \tag{6}
\]
The first and last divisibility conditions are coprime;
this proves necessity in (2). Also \(s\mid d\), and
\(|D|=|D_R|\,2^t\mid (d/s)s^2=d s\); this proves (3).

The usual central-simple degree constraint alone would not
prove (6). It is combined here with the *absolute values* of
central representatives and their torsion modulo roots of
unity. Retaining roots of unity instead would give a different
invariant even for genuinely commuting matrices.

## 4. Realization in the least dimension

### 4.1 A central field and compatible square classes

It suffices first to realize the \(2\)-part. If \(r=0\) this
factor has dimension 1 and no generators. Suppose \(r>0\).
Put \(n_i=2^{e_i-1}\). Choose signs \(\epsilon_i=1\) for all
\(i\), except that if any \(e_i\ge2\), choose exactly one such
index with \(\epsilon_i=-1\). Define nonzero algebraic numbers
\(\beta_i\) by
\[
                          \beta_i^{\,n_i}=\epsilon_i p_i
\]
for distinct odd rational primes \(p_i\), and let
\(E=\mathbb Q(\beta_1,\ldots,\beta_r)\). Any choices of roots in a
fixed algebraic closure will do for the argument. In the case
all \(e_i=1\), take \(\beta_i=p_i\) and \(E=\mathbb Q\).
In the other case the negative even-power equation makes \(E\)
totally imaginary (no real embedding).

Fix an integer \(M>2\max_i e_i\). Choose the primes successively,
so that \(p_j\equiv1\pmod{2^M}\), \(p_j\equiv1\pmod{p_i}\) for
all \(i<j\), and the polynomials
\[
                 X^{2^{e_i}}-\epsilon_i p_i,\qquad i<j,
\]
all split completely in \(\mathbb Q_{p_j}\). Indeed take a
completely split prime of the finite Galois compositum of their
splitting fields and the cyclotomic field with conductor
\(2^M\prod_{i<j}p_i\), excluding all previously chosen primes
and ramified primes. The complete-splitting case of Chebotarev
supplies infinitely many. Only existence is used. Equivalently,
the elementary prime-divisor argument suffices for this case:
choose an integral primitive element of the compositum with
minimal polynomial \(f\) and nonzero \(f(0)\). If the nonzero
values of \(f\) had only a finite prime-divisor set \(S\), then
\(f(f(0)(\prod_{\ell\in S}\ell)t)/f(0)\) would be a nonconstant
integer polynomial congruent to 1 modulo each \(\ell\in S\),
a contradiction by taking a value of absolute value \(>1\).
Outside the finite primes dividing its index or discriminant,
a root modulo a prime gives a residue-degree-one place, hence
complete splitting because the compositum is Galois. This
alternative is not needed for effectivity claims.

At each step \(p_i\) is unramified in the field from preceding
steps, already a subfield of the Galois compositum used in
choosing \(p_i\). It is a uniformizer at any place above it.
The binomial \(X^{n_i}-\epsilon_i p_i\) is Eisenstein there
when \(n_i>1\), so its degree over the preceding field is \(n_i\);
\(n_i=1\) adds no degree. Consequently
\[
                         [E:\mathbb Q]=\prod_i n_i=2^{L-r}.    \tag{7}
\]

### 4.2 Split rationalizable quaternion pairs

Every quaternion algebra \((\beta_i,\beta_j)_E\) for distinct
\(i,j\) is split. This is a simultaneous existence statement for
the chosen primes, not a claim that arbitrary given \(\beta_i\)
work. We verify all completions.

Assume \(i<j\). At a place over \(p_j\), the earlier binomial
\(X^{2^{e_i}}-\epsilon_i p_i\) splits in \(\mathbb Q_{p_j}\).
Every value of \(\beta_i\) there is the square of a root already
inside \(\mathbb Q_{p_j}\), so \(\beta_i\) is a square in the
completion \(E_v\). At a place over \(p_i\), \(p_j\equiv1\pmod{p_i}\)
gives \(w^{2^{e_j}}=p_j\) with \(w\in\mathbb Q_{p_i}\) by
Hensel at 1 (odd residue characteristic).
Now \(\eta=\beta_j/w^2\) is a root of unity of order dividing
\(2^{e_j}\), since \(\eta^{n_j}=\epsilon_j\). The congruence
\(p_i\equiv1\pmod{2^M}\) supplies in \(\mathbb Q_{p_i}\) all
\(2^{e_j+1}\)-th roots of unity by Hensel from the finite
residue field. Hence every possible \(\eta\) has a square
root in \(\mathbb Q_{p_i}\) and \(\beta_j\) is a square in \(E_v\).
At all other odd places both \(\beta_i,\beta_j\) are units
by their power equations. The Hilbert symbol of two units
over an odd-residue local field is 1: a nonsquare unit gives
an unramified quadratic extension whose norm surjects on units.

At a place over 2, the bound on \(M\) lets strong Hensel at 1
give \(w_i^{2^{e_i}}=p_i\) in \(\mathbb Q_2\) for every \(i\).
Each \(\beta_i\) is therefore a square times a \(2\)-power
root of unity \(\eta_i\) in \(E_v\). If all \(e_i=1\) then
all \(\beta_i=p_i=w_i^2\). Otherwise the negative sign at
an index with \(e_i\ge2\) gives
\(\eta_i^{2^{e_i-1}}=-1\), so \(E_v\) contains a primitive
\(2^{e_i}\)-th root of unity and in particular a square root
of \(-1\). The finite group generated by the \(\eta_i\) is
cyclic; modulo squares their classes lie in the subgroup
generated by one \(\eta\). Its self Hilbert symbol is
\((\eta,\eta)_v=(\eta,-1)_v=1\) (the usual norm identity
\((a,-a)_v=1\)). Bilinearity then shows every relevant symbol
is 1 at this place. At infinity all places are complex if
there was a negative sign. Otherwise \(E=\mathbb Q\) and
both parameters are positive. This proves the assertion
at every place, so the global local--global principle for
quaternion algebras proves splitting over \(E\).

Pair the \(r\) indices into \(k=\lceil r/2\rceil\) pairs,
adding one dummy parameter \(1\) if \(r\) is odd. A dummy
quaternion is automatically split. The isomorphisms with
\(M_2(E)\) give invertible generators \(X_i,Y_i\) squaring to
the assigned two parameters and with \(X_iY_i=-Y_iX_i\).
Place each pair on its own factor of \((E^2)^{\otimes_E k}\),
using the identities on all other factors.
Matrices in different factors commute. Restricting scalars
to \(\mathbb Q\) gives a space of dimension
\[
                     2^k[E:\mathbb Q]=2^{L-\lfloor r/2\rfloor}. \tag{8}
\]
For a generator \(A_i\) corresponding to \(\beta_i\),
\(A_i^{2^{e_i}}=\epsilon_i p_i I\). Its positive determinant
scale, now in the rational representation, is therefore
\(p_i^{1/2^{e_i}}\). The dummy generator's scale is 1.
All projective generator classes commute and each has finite
order, so they generate a finite abelian projective group.
The scale classes \(p_i^{1/2^{e_i}}\) are independent modulo
positive rationals: in any product with rational value, taking
a common power and then the valuation at \(p_i\) shows that
the exponent of the \(i\)-th generator was a multiple of
\(2^{e_i}\). Hence the determinant image is precisely the
given \(2\)-group.

### 4.3 The odd part and arbitrary multiples

Write \(D_o\simeq\prod_j C_{u_j}\) with the \(u_j\) odd.
Choose new distinct rational primes \(q_j\), none of the
\(p_i\). On the tensor product of rational spaces of dimensions
\(u_j\), put the companion matrix of \(T^{u_j}-q_j\) in
factor \(j\), with identities in the other factors. Its
\(u_j\)-th power is the scalar \(q_j\), giving the independent
positive scales \(q_j^{1/u_j}\) and odd-factor dimension
\(\prod_j u_j=|D_o|\). Tensor with the \(2\)-construction;
identities on unused factors leave each generator's power
identity, hence its scale, unchanged. The prime supports
separate the two types. This realizes exactly \(D_*\) in
dimension (2). If a given \(d\) is a multiple of this dimension,
take a direct sum of identical copies of every matrix.
This preserves all scalar relations and normalized magnitudes.
The trivial group, empty tensor, and \(d=1\) are included.
Together with (6), this finishes Theorem 1. It is an existence
construction in number fields, not a claim of polynomial-time
field or matrix construction.

## 5. The rational structure at maximal lift degree

In the notation of Section 2, if equality in order holds in
(3), then \(|D|\mid d s\) forces \(s=2^a\).
The identities and bounds \(|D/D_R|\le s^2\) and
\(|D_R|\mid d/s=d_o\) force
\[
          |D_R|=d_o,\qquad G/R\xrightarrow{\ \sim\ }D/D_R.
\]
In particular the \(2\)-primary part of \(D\) is elementary.
The simultaneous divisibility (5) and sum (4) now force a
single field \(E\) of degree \(d_o\) and
\(\dim_E V=s\): each nonzero summand would cost at least \(d_o\)
in (4). Since this degree is odd, take a real embedding
\(\sigma:E\hookrightarrow\mathbb R\). For \(r\in R\),
\(\alpha_r=|\sigma(x_r)|=\pm\sigma(x_r)\in \sigma(E)\).
The least real field of \(R\) has degree \(|D_R|=d_o\) by (1),
so it is exactly \(\sigma(E)\). A class in the kernel of
\(R\to D_R\) has \(\alpha_r\in\mathbb Q_{>0}\), hence
\(\sigma(x_r)\in\mathbb Q^\times\) and \(x_r\in\mathbb Q^\times\).
The faithful rational action of \(E\) then makes \(r\) a scalar
class, i.e. the identity of \(G\). Thus \(R\simeq D_R\). Since
\(G/R\to D/D_R\) is an isomorphism, \(\Delta\) is injective
on all of \(G\). The odd part of \(G\) is \(R\), and its
\(2\)-part maps isomorphically to \(G/R=C_2^{2a}\).

Choose symplectic basis lifts in that actual \(2\)-subgroup of
\(G\), not merely in the quotient. Their squares are rational
scalars, since each projective class has order 2. Hence their
rational algebra \(B\) is the tensor product of \(a\) rational
quaternion algebras determined by the pairs. To see this
precisely, the defining relations give a unital homomorphism
of that tensor product to \(\operatorname{End}_{\mathbb Q}(V)\);
the tensor product is central simple, so the homomorphism is
injective and its image is \(B\). It has degree \(s\).
Writing \(B\simeq M_u(Q_0)\) with a central division algebra
\(Q_0\) of index \(h\), we have \(uh=s\), and a simple
\(B\)-module has rational dimension \(u h^2=s h\).
Since \(V\) is a \(B\)-module of dimension \(s d_o\),
\(h\mid d_o\). But \(h\mid s=2^a\), so \(h=1\).
The total rational algebra \(B\) is split, irrespective of
whether a given individual quaternion presentation has all
factors split.

The central field \(E\) commutes with \(B\), hence the two
actions give a unital homomorphism
\(E\otimes_{\mathbb Q}B\simeq M_s(E)\to
 \operatorname{End}_{\mathbb Q}(V)\).
Its source is simple and \(V\) is its natural module by
dimension. This gives a rational isomorphism
\(V\simeq E\otimes_{\mathbb Q}\mathbb Q^s\) intertwining all
lifts. For any \(2\)-basis representative \(A_i\) with
\(A_i^2=c_i I\), the magnitude square class is represented by
\(|c_i|\); their independence follows from injectivity of
\(\Delta\) on the \(2\)-part. Conversely in the tensor form
stated in Theorem 2, these independent classes and the odd
field magnitude classes have coprime orders, giving product
order \(2^{2a}d_o\). Finally, applying Theorem 1 to
\(C_2^{2a}\times D_o\) for every \(|D_o|=d_o\) supplies
attainment for every listed type. This completes the claimed
rational normal form and degree maximum.

## 6. Explicit nonextremal and extremal fixtures

An abelian projective group with determinant image
\(C_4\times C_4\) must have dimension divisible by 8, by (2).
It is already realizable in dimension 8 by small arithmetic
independent of the prime-selection proof. Put
\(E=\mathbb Q(i,t)\) with \(t^2=56\), \(\beta=1+i\), and
\(u=3-i,\ v=1-(1-i)t/4\). The field has rational degree 4
since \(\mathbb Q(t)\) is real quadratic and does not contain
\(i\). Direct multiplication gives \(u^2-\beta v^2=t\).
On \(E^2\) take
\[
      X=\begin{pmatrix}0&\beta\\1&0\end{pmatrix},\qquad
      Y=\begin{pmatrix}u&-\beta v\\v&-u\end{pmatrix}.
\]
Then \(XY=-YX,\ X^2=\beta I,\ Y^2=tI\).
Their projective orders are 8 and 4:
\(X^4=2i I,\ X^8=-4 I,\ Y^4=56 I\).
Moreover a product \(X^jY^\ell\) can be rational scalar
only when \(j,\ell\) are even (commute with both generators);
writing \(j=2b,\ \ell=2c\), this means
\((1+i)^b t^c\in\mathbb Q^\times\).
Odd \(c\) is excluded by the involution \(t\mapsto -t\),
fixing \(i\), and \((1+i)^b\) is rational exactly when
\(4\mid b\), since its ratio with its complex conjugate is
\(i^b\). The projective group is \(C_8\times C_4\), in
particular larger than its determinant image. Its determinant
scales from its power identities are \(2^{1/4}\) and
\(56^{1/4}=2^{3/4}7^{1/4}\). Independence follows at primes
2 and 7, so the image is indeed \(C_4\times C_4\) and the
least real lift field has degree 16.

For the \(d=6\) maximal case, take on \(\mathbb Q^2\)
\[
      X_0=\begin{pmatrix}0&2\\1&0\end{pmatrix},\qquad
      Y_0=\begin{pmatrix}3&-2\\1&-3\end{pmatrix}.
\]
They anticommute and square to \(2I\) and \(7I\).
Their tensor with identities on \(\mathbb Q^3\), together
with the companion of \(T^3-5\) in the \(3\)-dimensional
factor, gives \(G=D\simeq C_2^2\times C_3\),
\([K:\mathbb Q]=12\), and \(E=\mathbb Q(5^{1/3})\).
This checks the rational normal form in a dimension with
both odd and even primary parts. No example is a
cryptographic object.

## 7. Scope and attribution

The new statements concern the joint classification (2) of
determinant images and dimensions, and the rational module
structure at the absolute abelian maximum. Projective
commutator pairings, field torsion divisibility, real radicals,
and quaternion local--global theory are classical, and a
primary-source comparison is in UPSTREAM.md. This does not
bound the entire projective group by its determinant image in
general (the dimension-eight fixture already distinguishes
them); it neither treats nonabelian \(G\) nor classifies
prescribed rational square-class data. The two exact replays
check finite examples and integer consequences, not replace
the number-field argument.
