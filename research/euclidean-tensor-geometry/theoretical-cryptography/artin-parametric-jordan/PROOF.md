# Exact Jordan stratification of univariate additive observation families

An implicit finite algebra can have exponentially large multiplication
matrices, so ordinary parametric Jordan algorithms on the expanded
matrix need not be efficient in the given description. We prove that
reduced separators allow the whole one-parameter polynomial family to
be handled at output-sensitive cost, including nonreal exceptions.
Sections 1–4 give the pencil case; Section 5 establishes the full
polynomial version with the same type of complexity bound.

## 1. Model and output

Use the explicit rational finite commutative-algebra model with
variable tables \(A_v\), a supplied fixed-width tree of bags \(B_t\)
satisfying running intersection, and local ideal generators
\(J_t\subset A_{B_t}\). Set \(R=A_V/\sum_t J_t A_V\).
Assume the ambient tensor algebra on every original separator
is reduced. Bags and R themselves can be nonreduced. There
are two additive elements \(\eta_i=\sum_t\eta_{t,i}\), \(i=0,1\).
For every \(u\in\mathbb C\) consider multiplication by
\(\eta_0+u\eta_1\) on \(R_\mathbb C\).

Let \(r\) count the distinct pairs \((\eta_0(x),\eta_1(x))\)
at the geometric points of R. The input does not supply r.
There is a deterministic algorithm of bit time polynomial
in the explicit input length L and \(1+r\) at fixed width
that returns the following finite rational description of
**all** these Jordan spectra:

1. A nonzero rational polynomial \(F(U)\) with degree
   polynomial in \((L,1+r)\).
2. A finite reduced rational algebra E whose geometric characters
   are identified by two given elements \(a,b\) with the r pairs
   of values, and for each possible block size j an element
   \(G_j\in E\). If \(F(u)\ne0\), a character contributes the
   eigenvalue \(a(x)+u b(x)\) with \(G_j(x)\) blocks of size j.
   Distinct characters have distinct eigenvalues at these u.
3. For each monic irreducible factor f of F, a finite reduced
   rational algebra \(E_f\) with coordinates \(u_f,\lambda_f\)
   separating its geometric characters, and block counts
   \(G_{f,j}\in E_f\). Given a root u of f, take characters
   with \(u_f(x)=u\). Their \(\lambda_f(x)\) and \(G_{f,j}(x)\)
   give the exact specialized eigenvalues and counts, **after**
   all collisions at that u.

Multiplicities are encoded as binary integers in these rational
function algebras. There is a polynomial-length list of sizes,
padding by zero as needed. The algorithm outputs the trivial
empty data if R is zero. No Jordan basis or minimal exceptional
set is required; some roots of F may have generic block data.
No splitting field of R is constructed. This is one parameter,
not a claim for arbitrary-dimensional parameter strata.

We use two fixed earlier theorems. [WS] gives the visibly distinct
eigenvalues, encoded by their monic square-free polynomial, and
their total lengths for an additive element when the ambient
separators are monogenic. [J] gives all block multiplicities
for one additive element when the ambient separators are
reduced, including nonsplit separators. Both theorems are
deterministic and output-sensitive; neither gives a parametric
stratification. The proofs below require no new oracle for
general matrices over unspecified coefficient fields.

## 2. Recover joint eigenvalue labels using scalar projection

Here is a useful subroutine for any pair of additive observations
in this model. For each tested rational integer s, call the
support part of [WS] on the first observation plus s times the
second, and denote its square-free support polynomial \(C_s(Z)\).
Reduced rational separator algebras are monogenic, so this call
is valid. Let \(r_s=\deg C_s\). If \(C_0=1\) there are no geometric
points and R is zero. Otherwise test the distinct integers
\(0,1,2,\ldots\), keeping \(r_*=\max r_s\) so far. Stop the
initial stage when the number of tests exceeds
\(\binom{r_*+1}{2}\). At stopping \(r_*=r\): if there were more,
take any \(r_*+1\) distinct pairs. Each two of these can collide
at at most one tested slope. Among more than
\(\binom{r_*+1}{2}\) slopes some separates this subset, a
contradiction. The stage terminates with \(O((r+1)^2)\) tests,
independently of coefficient separation and without knowing r.

For all pairs together there are at most \(\binom r2\)
bad slopes. Continue testing until r+1 tested integers
have \(r_s=r\). At those slopes
\[
 C_s(Z)=C(Z,s),\qquad
 C(Z,U)=\prod_{(a_x,b_x)}(Z-a_x-U b_x).
\]
Each coefficient is a rational polynomial in U of degree at
most r, since the product is invariant under rational Galois
conjugacy. Recover it by univariate interpolation. Then
\(\Delta(U)=\operatorname{Res}_Z(C,\partial_Z C)\) is nonzero
and its zeros are precisely the collisions of these pairs
(the polynomial is monic in Z, of fixed degree). Its degree
is at most \(r(r-1)\), by its product over root differences.
For any rational slope s with \(r_s=r\), use
\(E_s=\mathbb Q[Z]/(C_s)\). The successive pair coordinates are
\[
 b=-\frac{\partial_U C(Z,s)}{\partial_Z C(Z,s)}\quad\hbox{in }E_s,
 \qquad a=Z-sb.                                            \tag{1}
\]
The denominator is a unit by separability, and evaluating (1)
at a root follows by differentiating its known affine line.
Thus \(a,b\) genuinely label all r original pairs. Coefficients
have polynomial rational bit lengths: support calls have size
at most r, integer test points have polynomial logarithmic size,
and interpolation, the fixed-degree resultant, and inversion
are rational linear algebra on explicitly polynomial-size data.
For the resultant one can also evaluate and interpolate using
its displayed degree bound. This subroutine will be used again
inside the exceptional table construction.

## 3. Local rank certificates control the generic stratum

For each original bag compute the constrained finite rational
algebra \(Q_t=A_{B_t}/J_t\) explicitly. In a multiplication
table the full ideal is the span of the given generators times
all basis elements, so this is polynomial-bit linear algebra
at fixed width. If a bag quotient is zero, R is zero. In \(Q_t\)
separate each of the two local elements as
\(\eta_{t,i}=\sigma_{t,i}+n_{t,i}\), with separable semisimple
part and nilpotent part. Use rational jet interpolation as in
[J, §2] on this local table, or another exact local
Jordan–Chevalley method. The decompositions are identities
and compatible with evaluating geometric points: any
\(n_{t,i}\) evaluates to zero.

Let \(D_t=\dim_\mathbb Q Q_t\), and \(N_t(U)\) be the
multiplication matrix of \(n_{t,0}+U n_{t,1}\) on \(Q_t\).
For each \(1\le k\le 2D_t-1\), choose **one nonzero maximal
minor** of \(N_t(U)^k\) over \(\mathbb Q(U)\), omitting a
power of generic rank zero. It is at most degree \(kD_t\).
One need not list the minors: evaluate the matrix at
\(kD_t+1\) distinct integers, compute the maximum resulting
rank and one nonzero row-column minor of that size at an
attaining integer, then interpolate that minor's determinant.
A larger generic rank would have a nonzero minor of degree
at most \(kD_t\) vanishing at all test points, impossible.
Therefore the chosen minor certifies the true generic rank.
All powers beyond this range vanish: each \(n_{t,i}^{D_t}=0\)
and the two nilpotents commute. Put \(E_{\rm loc}(U)\) equal
to the product of all chosen minors, taking an empty
product as 1. It is nonzero and has polynomial degree and
height. Rational determinants and powers have polynomial
bits here because *local* dimensions, exponent k, and
test point bits are polynomially bounded.

For any \(u\) with \(E_{\rm loc}(u)\ne0\), ranks of all these
matrices equal their generic ranks. Decompose \(Q_t\otimes\mathbb C\)
into its local Artin factors at geometric points. The decomposition
is independent of u, and multiplication is block-diagonal across
the factors. For every power and factor its rank at a
specialization cannot exceed its rank over \(\mathbb C(U)\).
Their sums are the corresponding ranks of \(N_t(U)^k\).
Thus equality for the **sum**, as tested rationally, forces
equality for every constituent separately. This avoids computing
generic matrices over separate algebraic extensions for
individual geometric labels. The ranks of the powers fix the
nilpotent Jordan type of each constituent. In particular for
two good parameters all local nilpotent pencil matrices
at the same local factor are similar over \(\mathbb C\).

Here the separator hypothesis has stronger consequences than
merely making [J] available. Any variable present in more
than one original bag occurs in some separator by running
intersection. Its algebra is reduced, since its tensor
inclusion is injective and a nonzero nilpotent would
otherwise survive in that separator. Fix a complex character
choice of **all** such shared variables. This is only a
proof decomposition, not an algorithm that enumerates choices.
That sector of \(R_\mathbb C\) is a tensor product over
\(\mathbb C\) of the \(Q_t\) sectors for the restrictions
of those shared values. Indeed all shared variables have
become scalars, private variables belong to just one bag,
and the local ideal generators remain in that disjoint
factor. The quotient by the sum of these ideals is the
tensor product of the local quotients. A zero factor
means no such sector. Expanding the finite products gives
the direct product of tensors of local Artin point factors
over all compatible choices. Their residue labels add
coordinatewise. In a given tensor, the nilpotent part of
the pencil is the sum of its local nilpotent matrices
acting on distinct factors. If each local nilpotent
is replaced by a similar one, their tensor product
of conjugators conjugates this sum as well.
Consequently every tensor factor's block counts, and
their sums over a fixed pair \((a_x,b_x)\), are constant
when \(E_{\rm loc}\ne0\). Neither this conclusion nor the
local matrices require enumeration of these sectors.

Take \(F\) to be the square-free part of
\(E_{\rm loc}\Delta\) (a nonzero constant is allowed).
Choose a rational integer \(s_0\) outside its roots, for
example by testing 0 through \(\deg F\). Obtain the
generic counts by one [J] call at \(s_0\) on
\(\eta_0+s_0\eta_1\), and label its eigenvalues in \(E_{s_0}\)
by (1) using the already interpolated C. The discriminant
assures that distinct pairs do not collide at \(s_0\)
or at any other \(u\) with \(F(u)\ne0\). The tensor
similarity argument then proves output items 1 and 2.
A uniform block-size bound throughout follows by summing
the local nilpotence indices, or directly from [J] for
the two sums; for instance \(1+2\sum_t\dim A_{B_t}\)
works before or after specialization.

## 4. Exact specialization for every exceptional factor

Factor F over \(\mathbb Q\). For each monic irreducible f
introduce **one new shared variable** \(T\) with algebra
\(K_f=\mathbb Q[T]/(f)\), put it in every original bag, and
keep all original constraints. New ambient separators are
their old reduced algebras tensored with this reduced
algebra, hence are still reduced in characteristic zero.
The width increases by at most one. The new global
algebra is \(R\otimes K_f\). In this instance consider the
two additive observations
\[
               \eta(T)=\eta_0+T\eta_1,\qquad T .
\]
Use the original local summands for the first and place
the second exactly once, in the root bag. After complex
extension there is one copy of \(R_\mathbb C\) for each
root u of f, with \(T=u\) there. The desired pair support
is therefore
\[
           \{(\lambda,u): f(u)=0,\ \lambda
                   \text{ an eigenvalue of }\eta_0+u\eta_1\}.
\]
It can have at most \(r\deg f\) pairs. Apply Section 2
to learn this pair support and an injective rational
slope c for the combined observation \(\eta(T)+cT\).
Call [J] on that single additive observation. On a chosen
u-sector addition of \(cT\) shifts all eigenvalues by
the *scalar* \(cu\), with no effect on Jordan sizes.
The good slope ensures that different (eigenvalue, u)
pairs do not get conflated. If several original pairs
at that u have already collided, [J] legitimately adds
their block multiplicities because the true eigenvalue
in that sector is now one value. Label the output
using (1) to get \(E_f,u_f,\lambda_f,G_{f,j}\).
This is one computation over explicitly rational
input for **all conjugates** of f, not a choice of
one real root or use of numerical algebraic roots.
No interpretation of roots outside the required finite
algebra is needed to read the formula.

There are polynomially many factors, with polynomial
degrees and coefficient heights. The enlarged instances
have polynomial explicit size; their support calls see
at most \(r\deg f\) distinct labels. Algorithms [WS]
and [J] use polynomial bit time under these assumptions,
and all our additional computations are explicit rational
linear and univariate polynomial computations of
polynomial dimension, including determinant evaluation
and factorization. Stored ranks and block counts have
at most logarithmic bits in the global dimensions.
This gives the claimed \(\operatorname{poly}(L,1+r)\)
bound for the full stratification.

## 5. Polynomial trajectories, not just affine ones

The same theorem holds for
\[
                    \eta(U)=\sum_{i=0}^{b}U^i\eta_i
\]
where all local rational coefficients of the additive \(\eta_i\)
are supplied explicitly in dense powers of U. The parameter degree
b is part of the input (in particular, not a binary-compressed huge
degree). Now r counts distinct **polynomial trajectories**, i.e.
distinct vectors of all \(b+1\) scalar values at geometric points.
For item 2 the output is one polynomial \(a(U)\in E[U]\) whose
value at a character is its complete root trajectory, instead of
the two separate coordinates a,b in the pencil case. The other
two output items, and polynomial bit complexity, are unchanged.

For b=0 run [J] once. For b≥1, in Section 2 two distinct
trajectories collide at at most b slopes, so replace the adaptive
stopping threshold by \(b\binom{r_*+1}{2}\). After finding r,
collect \(br+1\) good slopes; at most \(b\binom r2\) can be bad.
Interpolate the same monic product C, now with coefficient
degrees ≤br. The discriminant degree bound is \(br(r-1)\).
A simple specialization s still gives the finite algebra E_s.
To recover the entire branch in \(E_s[U]\), solve
\[
 C\bigl(Z+Y(V),s+V\bigr)=0\pmod{V^{b+1}},
       \qquad Y(0)=0.
\]
Its linear coefficient in Y at V=0 is a unit, so solve by
successively equating coefficients of \(V,V^2,\ldots,V^b\).
At each complex character there is a unique formal solution
to this recursion, and it is exactly the original trajectory
through \(Z\) at s minus its constant value, through the given
degree. Thus \(a(U)=Z+Y(U-s)\).

Here is a uniform bit bound for this recursion, not just a
bound on arithmetic operation counts. Divide the equation by
the unit linear coefficient and rewrite it as
\(Y=\sum_{i,j}d_{ij}V^iY^j\). The pairs \((0,0),(0,1)\)
are absent. A contribution to the coefficient of \(V^k\)
can be expanded as a rooted ordered tree with a vertex of
type \((i,j)\) contributing \(d_{ij}\), its V-order i and
its number j of children. Each tree has total V-order k.
There are at most k vertices with i>0. The other vertices
have j≥2, and the sum of j is one less than the total
number of vertices, so there are at most k−1 of the latter.
Thus at most \(2k-1\) input elements are multiplied per
term. The logarithm of the number of ordered labeled
trees is polynomial in k and the input size. Clearing all
structure constants and d coefficients in the fixed explicit
basis gives a common denominator to polynomial powers and
polynomial logarithmic magnitudes throughout. This bounds
the true successive coefficients and the intermediate
truncated polynomial evaluations in the recursion.

For Section 3 compute \(b+1\) local semisimple and nilpotent
parts. The local pencil is replaced by a polynomial matrix
of degree at most b, and the k-th power by a degree kb
matrix. Each coefficient nilpotent commutes and has index
at most \(D_t\), so \(1+(b+1)(D_t-1)\) bounds the local
nilpotence index for every u; a larger common global bound
is obtained by summing over all bag coefficients. Use
\(kbD_t+1\) integer test points for its maximal minors.
The tensor-sector argument is unchanged. For Section 4
evaluate the local polynomials at the single shared field
variable T modulo f, and handle the pair \((\eta(T),T)\)
as before. It has at most \(r\deg f\) labels.
All tables, degree bounds, interpolation counts and powers
are polynomial in L and 1+r. It follows that the method
handles the whole explicitly polynomial univariate family
even when there are many coefficients; no multivariate
parameter selection or general-purpose parametric matrix
factorization is used.

## 6. Limitations

Even if projection trajectories never collide, the ranks
can drop at nonreal parameter roots. Conversely a rank
certificate from a local sector that never participates
globally may mark a spurious exception; the table for
that parameter remains exact. The use of a shared field
for exceptional parameters does not assume flatness of
thick constraints, because it is only scalar tensoring
with a finite **separable** algebra and [J] handles the
full nonreduced resulting quotient. We do not claim
that the procedure applies if an original separator is
nonreduced, nor a basis algorithm, nor the complete
simultaneous similarity type of the two commuting maps.
