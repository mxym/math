# Sharp Hankel ranks of finite-field output maps in mixed characteristics

## 1. Statement and invariant

Fix finite source fields \(F_i=\mathbf F_{q_i}\) for \(1\le i\le k\),
a target field \(K\), and a table
\(\varphi:\prod_{i=1}^k F_i\longrightarrow K\).
For a positive bound \(N_i\), a scalar word series over \(F_i\)
of dimension at most \(N_i\) has the form \(f_i(w)=u_i A_{i,w}v_i\) on a common finite
alphabet, with \(A_{i,\varnothing}=I\); its matrices need not
commute. Consider the word series
\[
                  w\longmapsto \varphi(f_1(w),\ldots,f_k(w)).
                  \tag{1}
\]
This is a pointwise output map, not formal substitution of
noncommutative power series.

For the formulas choose an algebraic extension \(E/K\) containing
copies of any source fields of the same characteristic as \(K\),
and the roots of unity of orders \(\operatorname{char}(F_j)\)
for all remaining source fields. Only finitely many algebraic
elements are required. Denote the compatible index set by \(I\)
and the other indices by \(J\); thus \(I=\varnothing\) when
\(\operatorname{char}K=0\). If \(I\ne\varnothing\), write
\(p=\operatorname{char}K\), \(q_i=p^{m_i}\) for \(i\in I\).
Expand the table uniquely as a reduced polynomial function
in the compatible variables:
\[
 \varphi(z)=
  \sum_{\mathbf e} c_{\mathbf e}(z_J)
                   \prod_{i\in I} z_i^{e_i},
 \qquad 0\le e_i<q_i.
 \tag{2}
\]
The coefficient functions take values in \(E\), with the
incompatible field entries used as labels, not embedded.
For \(S\subseteq J\), let \(c_{\mathbf e,S}\) be the component
anchored at zero:
\[
 c_{\mathbf e,S}(z_S)
   =\sum_{T\subseteq S}(-1)^{|S|-|T|}
                      c_{\mathbf e}(z_T,0_{J\setminus T}).
 \tag{3}
\]
Then \(c_{\mathbf e}(z_J)=\sum_{S\subseteq J} c_{\mathbf e,S}(z_S)\).
A component for nonempty \(S\) vanishes if any one of its
arguments is zero. In particular the constant component is
\(c_{\mathbf e,\varnothing}=c_{\mathbf e}(0_J)\).

For \(i\in I\), write \(e_i=\sum_{a=0}^{m_i-1}e_{ia}p^a\)
with \(0\le e_{ia}<p\), and for positive integers \(n_i\) put
\[
 W_{\mathbf e}(\mathbf n)
     =\prod_{i\in I}\prod_{a=0}^{m_i-1}
                   \binom{n_i+e_{ia}-1}{e_{ia}} .
 \tag{4}
\]
For \(j\in J\), choose a nontrivial additive character
\(\psi_j:F_j\to E^\times\) using a primitive
\(\operatorname{char}(F_j)\)-th root of unity.
Write \(\widehat c_{\mathbf e,S}\) for the additive Fourier
coefficients, with \(\prod_{j\in S}\psi_j(\eta_j z_j)\)
as the expansion basis. For \(S\ne\varnothing\), define the
small matrix
\[
 (C_{\mathbf e,S})_{t,s}
       =\widehat c_{\mathbf e,S}\!\left((s_j/t_j)_{j\in S}\right),
 \qquad
       t,s\in\prod_{j\in S}F_j^\times,
 \quad \kappa_{\mathbf e,S}=\operatorname{rank}_E C_{\mathbf e,S}.
 \tag{5}
\]
For \(S=\varnothing\), set \(\kappa_{\mathbf e,\varnothing}=1\)
when \(c_{\mathbf e,\varnothing}\ne0\), otherwise \(0\).
All dimensions and constants in (2), (3), and (5) are independent
of the source state dimensions.

**Theorem.**

1. Every series (1) has over \(K\) a realization of dimension at
   most
   \[
       \sum_{\mathbf e,S:\,c_{\mathbf e,S}\ne0}
                 W_{\mathbf e}(\mathbf N)\prod_{j\in S}q_j^{N_j}.
                 \tag{6}
   \]
2. For any positive dimensions \(\mathbf n=(n_1,\dots,n_k)\),
   the matrix with rows indexed by \(x_i\in F_i^{n_i}\) and
   columns indexed by \(y_i\in F_i^{n_i}\), with entries
   \[
          \varphi\bigl(x_1\!\cdot y_1,\dots,x_k\!\cdot y_k\bigr),
          \tag{7}
   \]
   has exact rank over \(K\)
   \[
    \sum_{\mathbf e,S}
       W_{\mathbf e}(\mathbf n)\,\kappa_{\mathbf e,S}
       \prod_{j\in S}\frac{q_j^{n_j}-1}{q_j-1}.
       \tag{8}
   \]
   The convention is an empty product of \(1\). For nonempty
   \(S\), \(\kappa_{\mathbf e,S}\ne0\) exactly when
   \(c_{\mathbf e,S}\ne0\).
3. The matrix (7) occurs as a finite Hankel submatrix of
   some series (1) with source dimensions \(n_i+2\) and a
   fixed alphabet of size \(2\sum_i q_i\), independent of
   \(\mathbf n\). Consequently for fixed fields and table,
   the worst-case minimum target dimension, for \(N_i\ge3\),
   is within constant factors of
   \[
     \sum_{\mathbf e,S:\,c_{\mathbf e,S}\ne0}
        \left(\prod_{i\in I}N_i^{\,\sum_a e_{ia}}\right)
        \left(\prod_{j\in S}q_j^{N_j}\right).
        \tag{9}
   \]
   This comparison is simultaneous as the \(N_i\) vary
   independently. The zero table gives identically zero
   series. A one-input nonconstant same-characteristic table
   has sharp polynomial exponent the largest base-\(p\) digit
   sum of an exponent in its reduced polynomial. A one-input
   nonconstant table in a different target characteristic
   has sharp exponential order \(q_1^{N_1}\).

These are representational dimensions; they do not assert
decision-time hardness for testing words, membership, or
inclusion between differently weighted languages.

## 2. Linear realization and the upper bound

A word series \(g:\Sigma^*\to K\) has Hankel matrix
\(H_{x,y}=g(xy)\). A dimension-\(N\) realization factors
every such matrix entry as a reachable row times a backward
column, so its finite submatrix ranks are at most \(N\).
Conversely, if the Hankel rank is \(r<\infty\), the span of the
residual functions \(g_x(y)=g(xy)\) has dimension \(r\).
Right extension maps \(g_x\) to \(g_{xa}\) because it is the
linear substitution \(g_x(y)\mapsto g_x(ay)\). The initial
residual, these \(r\)-dimensional maps, and evaluation at
the empty word realize \(g\). This is the usual finite-rank
criterion, including the zero-dimensional case. Rank does
not change on extending a field: nonzero minors of finite
submatrices are unchanged. Thus we can construct a realization
over \(E\) and deduce the same bound over \(K\), since the target
values in (1) belong to \(K\).

Multivariate interpolation in (2) is over a product of finite
sets with distinct nodes in \(E\); the bound \(\deg_{z_i}<q_i\)
makes each factor of its Vandermonde invertible. The
anchor identity (3) is finite inclusion-exclusion, valid
in every characteristic.

For \(i\in I\), entrywise \(p^a\)-th powers of its initial
row, matrices, and readout give a realization for
\(f_i(w)^{p^a}\) of the same dimension: the Frobenius
homomorphism preserves sums and products. For any integer
\(d_0\ge0\), the \(d_0\)-th power of a linear scalar readout
from an \(N\)-dimensional state can be realized by storing
all homogeneous monomials of degree \(d_0\) in the state
coordinates. A linear letter map acts linearly on this
monomial vector by substitution, and the final scalar power
is a linear combination of the recorded monomials. Its
dimension is \(\binom{N+d_0-1}{d_0}\), including one constant
state when \(d_0=0\). This construction uses no division by
factorials. Apply it to degree \(e_{ia}\) for each Frobenius
twist, and take the tensor product of the letter actions.
This realizes \(\prod_{i\in I} f_i(w)^{e_i}\) in
\(W_{\mathbf e}(\mathbf N)\) dimensions. The tensor actions
are allowed to be independent for each letter; the source
matrix actions are not required to commute.

For \(j\in J\) keep its actual reachable row
\(u_j A_{j,w}\in F_j^{N_j}\) as a deterministic state. For
a fixed \(S\subseteq J\) the tuple of these rows on \(S\)
has at most \(\prod_{j\in S}q_j^{N_j}\) values. Each label
acts as a deterministic transition on row tuples, and its final
weight is \(c_{\mathbf e,S}\) of the tuple of readouts.
The transition matrices with one \(1\) per row and arbitrary
final weight vector give a realization over \(E\). The empty
tuple is a single state for a constant component. Tensoring
this realization with the compatible monomial realization
and taking a direct sum over nonzero terms of (2), (3)
gives (6).

## 3. Compatible coordinates give independent monomial diagonals

For (7) work temporarily over \(E\). In each compatible
coordinate \(i\) expand
\[
 \left(\sum_{\ell=1}^{n_i}x_{i\ell}y_{i\ell}\right)^{e_i}
  =\prod_a
       \left(\sum_{\ell=1}^{n_i}
                   x_{i\ell}^{p^a}y_{i\ell}^{p^a}\right)^{e_{ia}} .
       \tag{10}
\]
Every expansion term is specified by nonnegative integers
\(r_{ia\ell}\) with \(\sum_\ell r_{ia\ell}=e_{ia}<p\).
The resulting exponent on coordinate \(\ell\) is
\(r_{i\ell}=\sum_a r_{ia\ell}p^a<q_i\), and its
multinomial coefficient is nonzero: all factorials in the
digitwise multinomial are less than \(p\). There are no
duplicates with the same exponent vector within one term
of (2), since the exponent digits recover all \(r_{ia\ell}\).
There are no duplicates from different reduced powers
\(e_i\) either, since \(\sum_\ell r_{i\ell}=e_i\).
Thus the compatible part gives exactly
\(W_{\mathbf e}(\mathbf n)\) different nonzero diagonal
monomials for each \(\mathbf e\).

On \(F_i^{n_i}\) the coordinate monomial evaluations with
all individual degrees \(<q_i\) form a basis of functions
over \(E\), by the tensor product of one-dimensional
Vandermonde matrices. Use this change of basis on the
compatible row and column blocks of (7). Equation (10)
now makes the matrix block diagonal by compatible monomial
tuples, with zero blocks for unused tuples. For each tuple
attached to \(\mathbf e\), its coefficient block is a
nonzero scalar times the matrix on the incompatible vector
coordinates
\[
       \left(c_{\mathbf e}
          \big((x_j\cdot y_j)_{j\in J}\big)\right)_{x_J,y_J}.
       \tag{11}
\]
Different diagonal tuples remain distinct even if their
coefficient functions happen to agree. Thus the rank is
the sum over \(\mathbf e\) of \(W_{\mathbf e}\) times
the rank of (11).

## 4. Incompatible coordinates give anchored projective blocks

For a function \(c\) on the incompatible output tuple, use
its anchored decomposition (3). In each row coordinate,
replace the list of evaluations of a function of \(x_j\)
by its evaluation at \(x_j=0\) and the differences
\(f(x_j)-f(0)\) for \(x_j\ne0\). Use the analogous
invertible coordinate change on the columns. An anchored
component \(c_S\) is constant in coordinates outside \(S\),
and its dot-product kernel vanishes when any \(x_j\) or
\(y_j\), \(j\in S\), is zero. After these transformations it
occupies only the block in which both the row and column
nonzero coordinate sets are exactly \(S\). Therefore the
rank of (11) is the sum of the ranks of these anchored
component kernels, with the empty component's rank as in
(5).

Fix a nonempty \(S\) and abbreviate \(a=c_{\mathbf e,S}\).
The nontrivial additive character for a finite field of
characteristic \(p_j\) may be obtained by composing a
nonzero linear form to \(\mathbf F_{p_j}\) with the chosen
root of unity. For any vector space \(F_j^{n_j}\) the
functions \(\prod_\ell\psi_j(\xi_\ell y_\ell)\) as
\(\xi\) runs over that vector space form a basis of
functions of \(y\) over \(E\). Indeed they are distinct
(the dot-product pairing onto \(F_j\) is nondegenerate
against every nonzero difference of frequencies), their
orthogonality follows by translation, and their number
equals the dimension. The normalizing denominator
\(q_j^{n_j}\) is invertible in \(E\). These observations
prove the additive Fourier change of basis used here,
without any assumption about the orders \(q_j-1\).

Return to the full active \(y\)-coordinate spaces for
this component, including their zeros, which were zero
columns before a change of basis. Retain only rows for
which all active \(x_j\ne0\), since other rows of the
anchored component are zero. After the additive Fourier
column change, the coefficient at frequency tuple \(\xi\)
on such a row is \(\widehat a(\eta)\) if
\(\xi_j=\eta_j x_j\) holds for every \(j\in S\), and is
zero otherwise. The compatible scalar \(\eta_j\) when it
exists is unique, including \(\xi_j=0\).

Because \(a\) vanishes at \(z_j=0\), for each fixed list of
the other scalar frequencies we have
\[
                     \sum_{\eta_j\in F_j}\widehat a(\eta)=0 .
                     \tag{12}
\]
Indeed setting \(z_j=0\) in the Fourier expansion and using
independence of the other characters gives (12).
Consequently any column with \(\xi_j=0\) equals the
negative sum of all columns with the other frequencies
held fixed and \(\xi_j\ne0\). On each retained row only
the scalar multiples of that row's \(x_j\) contribute,
and their sum is exactly (12). The identity also holds
when some other frequency is incompatible with the row,
since all concerned entries are then zero. Iterating in
the zero coordinates shows that the column span is
generated by tuples with all \(\xi_j\ne0\).

For these full-support columns partition each row's \(x_j\)
and each column's \(\xi_j\) by their one-dimensional
\(F_j\)-linear subspaces. Different tuples of lines do not
interact: in a nonzero entry each \(\xi_j\) lies on the
line of \(x_j\). Pick one nonzero representative \(v_j\)
for every line in each block. Within a common line tuple,
write \(x_j=t_jv_j\) and \(\xi_j=s_jv_j\). The block
entry is exactly \(\widehat a((s_j/t_j)_{j\in S})\).
All such blocks have rank \(\kappa_{\mathbf e,S}\); there
are \(\prod_{j\in S}(q_j^{n_j}-1)/(q_j-1)\) blocks.
This proves the asserted rank of an anchored component.

The constant \(\kappa_{\mathbf e,S}\) is positive when
\(a\ne0\). If no Fourier coefficient with all scalar
frequencies nonzero were nonzero, (12) would force all
coefficients with one zero coordinate to vanish, then
those with two zero coordinates, and so on. Invertibility
of the Fourier transform would give \(a=0\).
Conversely a nonzero coefficient with full frequency
support occurs as an entry in (5). The argument does not
diagonalize multiplication on the group
\(\prod F_j^\times\); it remains valid when the target
characteristic divides its order. Combining this with
§3 gives (8) over \(E\), hence over \(K\).

## 5. A fixed-alphabet Hankel witness

For each source \(i\) construct one weighted series of
dimension \(n_i+2\). Its linear row state consists of
a shift register \(r=(r_1,\ldots,r_{n_i})\), one
accumulator \(h\), and a homogeneous coordinate \(c\).
Start at \(r=0,h=0,c=1\). On a designated letter \(X_{i,a}\),
shift the register left and append \(ac\), leaving \(h,c\)
fixed. On a designated letter \(Y_{i,b}\), replace \(h\)
by \(h+b r_1\), shift the register left and append \(0\),
leaving \(c\) fixed. For labels of other sources use the
identity action. All effects are linear over \(F_i\); the
readout is \(h\). The alphabet contains the two copies of
each \(F_i\) with distinct source labels.

For a vector tuple \(x\), let the prefix word be the
concatenated \(X\)-letter strings giving each \(x_i\);
for \(y\), use its concatenated \(Y\)-letter strings as
suffix. Interleaving other components has no effect on a
given register. It first stores \(x_i\), then its own
suffix reads the entries in order exactly once, leaving
\(h=x_i\cdot y_i\). Thus the corresponding finite Hankel
submatrix for (1) is (7), establishing the lower bound
with only two more states per source.

Taking \(n_i=N_i-2\) in (8) gives the lower side of (9).
For each fixed compatible digit \(a_0\ge0\) the binomial
from \(N_i-2\) is bounded above and below by positive
constants times \(N_i^{a_0}\) over \(N_i\ge3\). For each
\(j\in S\), the nonzero line count with \(n_j=N_j-2\)
is likewise comparable to \(q_j^{N_j}\) with constants
depending on \(q_j\). Every nonzero anchored component
has \(\kappa\ge1\). The finite positive sums in (6) and
(8) therefore compare term by term, proving the claimed
sharp worst-case orders. This does not assert equality of
the upper and lower state counts at every small dimension.

## 6. Reference points and specializations

* For one compatible field \(q=p^m\), the nonzero-test table
  \(z\mapsto z^{q-1}\) has kernel rank
  \(\binom{n+p-2}{p-1}^m\). Removing the zero row/column
  and choosing one representative per line gives the same
  rank, in vector dimension at least two, for the complement of the classical projective
  point-hyperplane incidence matrix. This nonzero-test
  specialization is not new finite-geometry rank data.
  In contrast, \(z\mapsto z^{p^a}\) has linear instead of
  degree-\(p^a\) growth in the state dimension. These two
  shifts are measured by digit sums, not ordinary degree.
* A genuinely mixed example is the \(\mathbf F_2\)-valued
  table on \(\mathbf F_4\times\mathbf F_3\)
  given by \(z^3\mathbf1_{\{w\ne0\}}\).
  It has kernel rank \(n_1^2(3^{n_2}-1)/2\): the single
  compatible exponent \(3\) has two digit-ones, and the
  nonzero-test component on the other field has rank-one
  projective blocks. Thus the two types of dimension
  growth need not be separate sums; their product can be sharp.
* For one incompatible field, the table
  \(z\mapsto\mathbf1_{z=0}\) gives rank
  \(1+(q^n-1)/(q-1)\), while the nonzero-test table has
  rank \((q^n-1)/(q-1)\). In the latter case the nonzero
  frequency coefficients of its anchored component are a
  nonzero constant, and (5) has rank one. The sign of that
  constant may change with the target characteristic but
  not its nonvanishing.
* The full block in (5) cannot in general be treated by
  multiplicative diagonalization. For example over a
  characteristic-two target for \(F_5\), take
  \(a(z)=\mathbf1_{z\in\{1,-1\}}\). It is already anchored.
  The nonzero-frequency coefficients in the multiplicative
  generator order \(1,2,4,3\) have pattern \(A,B,A,B\),
  where \(A+B=\sum_{\eta=1}^4\psi(\eta)=-1\ne0\)
  (division by \(5\) is the same as division by \(1\)
  in that characteristic). The resulting cyclic
  convolution polynomial factors as
  \((A+BX)(1+X^2)\), with common factor of exact
  degree two with \(X^4-1=(X-1)^4\). The convolution
  matrix has rank \(4-2=2\): its image dimension is the
  dimension of the ideal generated by this polynomial
  in \(E[X]/(X^4-1)\). There is only one distinct fourth
  root of unity in the target's algebraic closure, so
  counting its nonzero spectral evaluations is not a
  substitute for the rank.

The finite-rank criterion, Hadamard closure, finite-field
polynomial interpolation, and additive Fourier transform
are standard; all constructions here are explicit uses of
them. The claimed conclusion is the complete mixed-source
output-map rank formula and its sharp automata realization
meaning, not a new elementary rank theorem for classical
incidence matrices or a decision-complexity result. See
UPSTREAM.md for primary sources and the bounded comparison.
