# Mahler degree and additive conductor for prime-power output tables

## 1. Models and exact growth parameters

For fixed primes \(p_i\) and positive integers \(k_i\), let
\(R_i=\mathbf Z/p_i^{k_i}\mathbf Z\), with \(Q_i=p_i^{k_i}\).
Fix a target field \(K\) and a table
\(\varphi:\prod_{i=1}^r R_i\to K\). On a common finite alphabet
let \(f_i(w)=u_i A_{i,w}v_i\) be a scalar linear word series
over the **ring** \(R_i\), with at most \(N_i\) states, where
the \(N_i\) are positive. Thus \(A_{i,w}\) is an ordered
letter product and all operations in the source are modulo
\(Q_i\). We ask for the minimum dimension of a linear
realization over \(K\) of
\[
                    \varphi(f_1(w),\ldots,f_r(w)).
                    \tag{1}
\]
The source letter matrices are not required to commute,
and the sources may use unrelated coefficients. We study exact representational
dimension, not decision complexity of a language.

Let \(I=\{i:\operatorname{char}K=p_i\}\) and \(J\) be its
complement. There is no compatible index in characteristic
zero. In each compatible variable use the functions
\(\beta_{i,m}(z)=\binom{z}{m}\bmod p_i\), \(0\le m<Q_i\),
using the canonical representative \(0\le z<Q_i\) and
the prime-field map into \(K\). These form an invertible
triangular evaluation basis. Thus uniquely write
\[
    \varphi(z)
      =\sum_{\mathbf m} c_{\mathbf m}(z_J)
                      \prod_{i\in I}\beta_{i,m_i}(z_i),
    \qquad 0\le m_i<Q_i .
    \tag{2}
\]
Pass temporarily to a finite algebraic extension \(E/K\)
containing a primitive \(Q_j\)-th root of unity \(\zeta_j\)
for each \(j\in J\); these orders are prime to the
characteristic. Fourier expand every coefficient table as
\[
 c_{\mathbf m}(z_J)=
   \sum_{\boldsymbol\eta\in\prod_{j\in J}R_j}
       \widehat c_{\mathbf m}(\boldsymbol\eta)
          \prod_{j\in J}\zeta_j^{\,\eta_j z_j}.
 \tag{3}
\]
For \(j\in J\), put \(s_j(\eta_j)=0\) if \(\eta_j=0\);
otherwise let \(p_j^{s_j(\eta_j)}\) be the additive order
of \(\eta_j\) in \(R_j\). Equivalently
\(s_j=k_j-v_{p_j}(\eta_j)\) on the nonzero residue.
Let \(\mathcal S_{\mathbf m}\) be the set of conductor
profiles \(\mathbf s=(s_j)_{j\in J}\) occurring with a
nonzero coefficient in (3). Repeated frequencies with the
same profile give just one profile; the raw Fourier support
can also be retained for an explicit upper construction.

**Theorem.** For fixed rings and fixed output table,
the worst-case minimum dimension of (1) grows, up to
positive fixed constant factors, as
\[
 \sum_{\mathbf m}\ \sum_{\mathbf s\in\mathcal S_{\mathbf m}}
       \left(\prod_{i\in I} N_i^{m_i}\right)
       \left(\prod_{j\in J}p_j^{s_j N_j}\right).
 \tag{4}
\]
This holds simultaneously for independent sufficiently
large \(N_i\). A single fixed alphabet works for all the
lower bounds. If \(\varphi=0\), the dimension is zero.
For the precise upper bound, one can sum over the nonzero
frequencies of (3), replacing \(N_i^{m_i}\) by
\(\binom{N_i+m_i}{m_i}\). The degree parameter is the ordinary
Newton index \(m_i\), **not** the base-\(p_i\) digit sum
that occurs for source fields of cardinality \(Q_i\).

In particular a nonzero one-input compatible table with
largest nonzero Newton index \(m\) has worst-case dimension
\[
       \frac{N^m}{m!}+O_{\varphi,p,k}(N^{m-1})\qquad(m\ge1).
       \tag{5}
\]
Its dot-product kernel on \(R^n\times R^n\) has the same
formula with \(n\) in place of \(N\). For a nonzero constant
the dimension and kernel rank are exactly \(1\). More
generally, if all inputs are compatible and their state
dimensions tend to infinity independently, the worst-case
dimension and the corresponding full kernel rank each
have the leading expression
\(\sum_{\mathbf m:c_{\mathbf m}\ne0}\prod_i N_i^{m_i}/m_i!\),
or the same with kernel dimensions \(n_i\), with relative
error \(O(\sum_i 1/N_i)\) or \(O(\sum_i 1/n_i)\), respectively.

For one incompatible input, the maximal \(s\) occurring
equals the smallest \(s\) such that the table depends only
on the residue modulo \(p^s\). Hence \(\Theta(p^{sN})\) is the
sharp exponential order, which may be smaller than the
full state count \(p^{kN}\).

We also give an exact binomial-polynomial formula for the
homogeneous dot-product kernel in every dimension and for
the all-normal, all-offset affine kernel (§7). In the compatible
one-ring case the fixed local coefficients stop at its Newton
degree \(m\). Restricting the normal to primitive vectors does
not change either rank once \((p-1)n>m\). In particular, for each
fixed \(p,k\) the three point-hyperplane matrices of Łaba–Trainor's
published Definition 1.1 have exact eventual polynomials, with
exactness for all \(n\) in the full homogeneous case. Low-dimensional
primitive exceptions are a finite direct rank computation.
The coefficient computation is not claimed efficient uniformly
in the ring size.

## 2. Compatible binomial lifts

Fix \(p,k,Q=p^k\). In characteristic \(p\),
\((1+t)^Q=1+t^Q\). Working modulo \(t^Q\), replacing a
nonnegative integer \(z\) by \(z+Q\) leaves every coefficient
\(\binom{z}{a}\bmod p\), \(0\le a<Q\), unchanged. Thus any
nonnegative integer lift can be used in these evaluations.
In particular the functions are genuinely defined on
\(\mathbf Z/Q\mathbf Z\), not merely on a range of small
unreduced sums. The same holds with arbitrary integer lifts
using the invertible formal series \(1+t\), though nonnegative
lifts suffice here.

Recall the elementary integer Newton expansion. A rational
polynomial in \(N\) variables of total degree at most \(m\)
has a unique expansion in
\[
                  \prod_{\nu=1}^N \binom{x_\nu}{a_\nu},
          \qquad |\mathbf a|=\sum_\nu a_\nu\le m .
          \tag{6}
\]
Triangularity by degree follows from their leading ordinary
monomials, with nonzero rational coefficients. The
coefficient of (6) is the mixed forward difference
\(\Delta^{\mathbf a}P(0)\), because
\(\Delta\binom{x}{a}=\binom{x}{a-1}\), the latter being
zero for \(a=0\). In particular if \(P\) takes integer values
on the nonnegative integer grid, each expansion coefficient
is an integer. Equivalently the binomial evaluation matrices
on initial integer segments are unitriangular. This avoids
dividing by a possibly zero factorial in the target field.

For a source \(R\)-row state \(x\) of dimension \(N\),
store all evaluations of (6) modulo \(p\) for one fixed
\(m<Q\). Under a linear update \(x\mapsto xA\) over \(R\),
choose nonnegative integer representatives of the matrix
entries. Each updated feature is the evaluation of an
integer-valued rational polynomial of total degree at most
\(m\): take the product of the binomial polynomials of the
lifted linear coordinate forms. By periodicity its value
modulo \(p\) is unchanged by reducing the forms first in
\(R\). The integer Newton identity expresses each new
feature as a fixed linear combination of the old ones
over the target prime field. The same argument works for
the output \(\binom{xv}{m}\bmod p\), and also for an affine
linear form if an offset is desired. Hence this feature
space realizes \(\beta_m(f(w))\) in dimension at most
\(\binom{N+m}{m}\). Its initial coordinates are just the
features of the initial row, and each letter update has
the linear action just established. In particular the
construction implements arbitrary \(R\)-linear source
letters in consistent order, not just additive counters.

For an incompatible component with a frequency of
conductor \(s\), the character in (3) depends only on
\(f_j(w)\bmod p_j^s\). Indeed
\(\eta_j=p_j^{k_j-s}u_j\) for a unit \(u_j\) at \(s>0\),
so the character has period \(p_j^s\). Reduce the whole
source state and matrices to that quotient. The current
row has at most \(p_j^{sN_j}\) possible values, with
deterministic transitions and the character as final
weight. This is a linear realization over \(E\) by
one-hot states. For \(s=0\) it is a constant term with
one state. Tensor these constructions in each term of
(2)–(3) and sum by direct sum. This proves the upper
bound over \(E\). The dimension bound descends to \(K\):
finite Hankel minors of the \(K\)-valued output do not
change rank under field extension, and finite Hankel
rank equals the optimal linear dimension over a field.
For completeness, the residual rows \(g_u(v)=g(uv)\)
span a space of that rank; right extension restricts
the linear rule \(g_u(v)\mapsto g_u(av)\) to that space,
and evaluation at the empty suffix is its readout.
The reverse inequality follows by factoring the Hankel
matrix through states.

For one compatible input, all lower-degree terms can use
the same feature space of degree at most the top index \(m\),
so the dimension upper bound in (5) is \(\binom{N+m}{m}\),
without summing the individual state counts.

For the last one-input assertion, a table depending on
\(z\bmod p^s\) has only frequencies of conductor at most
\(s\): translate by \(p^s\), apply uniqueness of Fourier
coefficients, and note that the relevant eigenvalue is
\(1\) precisely at those frequencies. Conversely every
such character is \(p^s\)-periodic, so their sum is too.

## 3. The Boolean lower mechanism and its leading coefficient

Consider the kernel
\[
             \left(\varphi((x_i\cdot y_i)_{i=1}^r)\right)_{x,y},
             \qquad x_i,y_i\in R_i^{n_i}.
             \tag{7}
\]
For every compatible coordinate restrict both vector
indices to the Boolean cube \(\{0,1\}^{n_i}\).
Because \(x_\nu y_\nu\) is \(0\) or \(1\), compare the
coefficient of \(t^{m_i}\) in
\[
 (1+t)^{x_i\cdot y_i}
      =\prod_{\nu}(1+x_{i\nu}y_{i\nu}t)
       \pmod{p_i,t^{Q_i}} .
\]
The left exponent may be the integer dot product or its
residue, by periodicity. Thus on the cube
\[
 \beta_{i,m_i}(x_i\cdot y_i)=
       \sum_{\substack{A_i\subseteq[n_i]\\ |A_i|=m_i}}
           \left(\prod_{\nu\in A_i}x_{i\nu}\right)
           \left(\prod_{\nu\in A_i}y_{i\nu}\right) .
           \tag{8}
\]
These monomial evaluations are a basis indexed by
subsets, in every characteristic: the coefficient matrix
at all subsets is the unitriangular subset-zeta matrix
in inclusion-compatible order. Transform both row and
column indices on the compatible coordinates. Distinct
subset tuples give separate diagonal blocks, and the
cardinalities \(|A_i|\) determine the tuple \(\mathbf m\)
uniquely. Each block for \(\mathbf m\) is the unchanged
incompatible kernel of \(c_{\mathbf m}\). This gives an
**exact** rank for the Boolean-restricted mixed kernel:
\[
 \sum_{\mathbf m}\prod_{i\in I}\binom{n_i}{m_i}\,
                  \operatorname{rank}_K
         \left(c_{\mathbf m}((x_j\cdot y_j)_{j\in J})\right).
         \tag{9}
\]
For an empty incompatible part, the rank of its block
is \(1\) for a nonzero coefficient and \(0\) otherwise.
If \(m_i>n_i\) the corresponding binomial is zero.

For just one compatible ring, conditioning on one
row of (7) leaves a function of linear forms in the
column vector, so its rank is bounded above by the
binomial feature dimension for maximum degree \(m\)
from §2. Equation (8) gives the explicit sandwich
\[
 \sum_{a:c_a\ne0}\binom{n}{a}
        \ \le\ \operatorname{rank}(7)\
        \le\ \binom{n+m}{m}.
        \tag{10}
\]
For fixed \(m\ge1\) both extremities have leading term
\(n^m/m!\) and error \(O(n^{m-1})\).
For several compatible rings and no incompatible
variables, the lower sum in (9) and upper sum of
products of \(\binom{n_i+m_i}{m_i}\) similarly agree
term by term to relative order \(O(\sum_i1/n_i)\).
This part of the upper bound can be seen directly by
expanding each row in the spaces (6) and their tensor
products, not by a state count. No assertion of exact
rank of the unrestricted kernel follows from this
sandwich.

## 4. The primitive-lift lower mechanism in another characteristic

Fix one coefficient \(c=c_{\mathbf m}\) and one of its
active conductor profiles. We lower-bound the rank of its
kernel by an explicit submatrix after an invertible change
of column basis over \(E\). For each incompatible \(j\),
use the additive characters of the vector group
\(R_j^{n_j}\) as the column-function basis:
\[
             y_j\longmapsto \zeta_j^{\,\xi_j\cdot y_j},
                 \qquad \xi_j\in R_j^{n_j}.
\]
They are distinct, as follows by taking one standard
basis vector for \(y_j\) with differing frequency;
orthogonality and invertibility follow since the group
order \(Q_j^{n_j}\) is invertible in the target.
After this change the entry on row \(x\) and frequency
column \(\xi\) is the sum of \(\widehat c(\eta)\) over
\(\eta_j x_j=\xi_j\) in every \(R_j^{n_j}\). In particular
the sum has **at most one term** if every row \(x_j\)
is primitive, meaning at least one coordinate is a unit.
This step would fail on nonprimitive rows, which is why
the next restriction is important.

For \(s_j>0\), write \(R'_j=\mathbf Z/p_j^{s_j}\mathbf Z\).
Use one primitive lift in \(R_j^{n_j}\) of every primitive
vector modulo \(p_j^{s_j}\) as row indices in this
coordinate. For the column indices use
\(p_j^{k_j-s_j}\xi'_j\in R_j^{n_j}\) with \(\xi'_j\)
running over the primitive vectors in \((R'_j)^{n_j}\).
These frequencies do not depend on the chosen lifts
of \(\xi'_j\) and are pairwise distinct. For \(s_j=0\)
choose one fixed primitive row and just the zero frequency.
On each resulting row, an equation \(\eta_j x_j=\xi_j\)
with \(s_j>0\) forces
\(\eta_j=p_j^{k_j-s_j}u_j\) for a unique unit \(u_j\) of
\(R'_j\) with \(u_jx'_j=\xi'_j\), if it exists. This
follows by looking at a unit coordinate of the row
\(x_j\) and from the exact vector divisibility of the
chosen frequency. If \(s_j=0\) the forced scalar is zero.

Unit multiplication on primitive vectors of
\((R'_j)^{n_j}\) is free: a fixed primitive coordinate
requires the scalar to be one. Each orbit, a primitive
projective line, has \(p_j^{s_j}-p_j^{s_j-1}\) elements.
The number of such orbits is
\[
 L_j=
    \frac{p_j^{s_jn_j}-p_j^{(s_j-1)n_j}}
         {p_j^{s_j}-p_j^{s_j-1}}
       \qquad (s_j>0),
 \qquad L_j=1\quad(s_j=0).
 \tag{11}
\]
Distinct tuples of such lines for rows and columns
give zero blocks between them. Within a common tuple
of lines, write row and column residues as unit multiples
\(t_j v_j\) and \(b_j v_j\) of a fixed representative.
The entry is \(\widehat c\) at
\(\eta_j=p_j^{k_j-s_j}b_j/t_j\) on the positive-conductor
coordinates, and zero scalar frequency on the others.
By the active-profile assumption at least one such entry
is nonzero. The same fixed nonzero block appears once per
line tuple, so the rank of this selected submatrix is
at least \(\prod_j L_j\). Each \(L_j\) is comparable to
\(p_j^{s_j n_j}\) with fixed positive constants (or equals
one), independently of \(n_j\ge1\).

This lower bound holds for each active profile separately.
The maximum of the finitely many profile bounds is at
least a fixed constant times their sum. We have **not**
asserted addition of ranks of different conductor levels:
different levels can interact, and the claim needed here
is precisely the two-sided asymptotic order, not an exact
same-dimension mixed rank identity. Combined with (9)
this proves the lower side of (4) for the kernel, up to
fixed constants once all compatible dimensions exceed
their finite maximal indices. It also separates the
multiplication-by-units orbits at the appropriate quotient
\(p_j^{s_j}\), not merely the lines modulo \(p_j\).

## 5. Fixed-alphabet realizability and the field-ring difference

Use \(2\sum_i Q_i\) labels, one \(X_{i,a}\) and one
\(Y_{i,a}\) per source residue. Source \(i\) uses a
shift register of length \(n_i\), homogeneous coordinate
\(1\), and accumulator \(h\). On \(X_{i,a}\) shift left
and append \(a\) times the homogeneous coordinate.
On \(Y_{i,a}\) add \(a\) times the leading register
entry to \(h\), then shift left and append zero.
Keep both extra entries unchanged unless an update
is specified. On other source labels use the identity.
These are genuine linear maps over \(R_i\). Start with
zero register and zero accumulator and read the
accumulator. Concatenating the source-specific \(X\)
blocks in one prefix and \(Y\) blocks in one suffix
computes all dot products \(x_i\cdot y_i\).
Thus (7), and its Boolean restrictions, occur as
Hankel submatrices with source sizes \(n_i+2\).
Take \(n_i=N_i-2\) for the lower bounds. The two-state
shift changes neither the asymptotic growth in
(4) nor the leading term in (5) and its compatible
multivariate analogue.

For \(R=\mathbf Z/p^k\mathbf Z\) and target characteristic
\(p\), the top base-\(p\) digit is exactly
\(\binom{z}{p^{k-1}}\bmod p\), from the factorization of
\((1+t)^z\) by its base-\(p\) digits. Its worst dimension
has degree \(p^{k-1}\) with leading coefficient as
in (5). In a field of the same cardinality
\(\mathbf F_{p^k}\), a coordinate on its prime-field vector
space is an \(\mathbf F_p\)-linear trace pairing with a
fixed element. It is realized by a sum of \(k\) Frobenius
twists of a linear readout, hence needs at most \(kN\)
states over the target prime field, after rank descent
from the field containing the source. The difference is the
additive carry in the cyclic ring, not the number of input
values. The nonzero-test on the cyclic ring has top
Newton degree \(p^k-1\), as in the next section.

The statements may also be applied to sources over a
fixed product of cyclic prime-power rings by CRT, grouping
all components of one original source with the same state
bound. For the lower witness a single register over that
product can store arbitrary independent residue coordinates
at once and produce their coordinatewise dot products.
Equivalently take labels from two copies of each original
product ring and use the same register actions. This
uses prescribed fixed rings in a structural theorem,
not a procedure to find the factorization of an input
integer or infer a property of a deployed scheme.

## 6. Fixed-ring incidence ranks

Let \(R=\mathbf Z/p^k\mathbf Z\), \(Q=p^k\), and target
\(K=\mathbf F_p\). For \(\delta_0(z)=\mathbf1_{z=0}\),
the Newton coefficient of \(\beta_m\) is
\[
       \Delta^m\delta_0(0)=(-1)^m,\qquad 0\le m<Q.
\]
Indeed \(0\) is the only zero residue among the integers
\(0,\ldots,m\). All these coefficients are nonzero,
including the top \(m=Q-1\). The nonzero-test has the
same top degree by subtraction from the constant one.

Use the matrices \(W,W^*,A^*\) of **published**
Łaba–Trainor, Combinatorial Theory 5(1) (2025), no. 17,
Definition 1.1. Here \(W\) uses all normal vectors
and all points of \(R^n\); \(W^*\) keeps only one nonzero
primitive direction up to unit multiplication; and
\(A^*\) has rows indexed by affine hyperplanes \((a,b)\)
with primitive directions \(b\) and columns indexed by
points \(x\). For \(W\), (10) is directly the bound
\[
      \sum_{m=0}^{Q-1}\binom n m
        \le \operatorname{rank}_{\mathbf F_p} W
        \le \binom{n+Q-1}{Q-1}.
      \tag{12}
\]
For the lower bound on \(W^*\), its Boolean cube
submatrix retains all the nonzero Boolean normal
vectors in distinct primitive direction classes.
They are primitive because some entry is \(1\), and
two distinct such vectors cannot be unit multiples:
a nonzero coordinate would force that multiplier to
be \(1\). Replacing chosen direction representatives by
these vectors does not change the zero test.
Deleting just the zero normal costs at most one rank.
Since \(A^*\) contains the homogeneous family, the same
lower bound applies there. Its upper bound is Theorem
1.3 of Łaba–Trainor, or directly the affine version of
the binomial expansion in §2. Thus for both reduced
matrices
\[
        \sum_{m=0}^{Q-1}\binom n m-1
        \le \operatorname{rank}_{\mathbf F_p}(W^*
                    \text{ or }A^*)
        \le\binom{n+Q-1}{Q-1}.
        \tag{13}
\]
Consequently all three ranks have the identical
fixed-\(p,k\), growing-\(n\) leading term
\[
       \frac{n^{Q-1}}{(Q-1)!}
           +O_{p,k}(n^{Q-2}).
       \tag{14}
\]
This uses an elementary specific submatrix not requiring
the finer general rank calculations of that paper.
The familiar prime-field dimensions are older. For
\(k\ge2\) the argument in this section gives only the
fixed-ring leading term; Section 7 gives the exact
fixed-ring formula. Neither statement is uniform in
large \(Q\) or a substitute for their sharper bounds
in other regimes.

## 7. Exact homogeneous and affine rank polynomials

Fix a compatible ring \(R=\mathbf Z/p^k\mathbf Z\) and a
nonzero table \(\varphi:R\to K\) of maximum Newton index \(m<Q\).
Here \(\operatorname{char}K=p\). On \(R^n\) define two kernels:
the full homogeneous matrix \(H_n\) with entry
\(\varphi(x\cdot y)\), and the full affine matrix \(A_n\) with
rows \((a,x)\in R\times R^n\), columns \(y\in R^n\), and entry
\(\varphi(a+x\cdot y)\). In this section \(a\) is a scalar
offset, not a point of \(R^n\). Let \(H_n^{\rm prim},A_n^{\rm prim}\)
be the restrictions to primitive normals \(x\) (some unit
coordinate), with all scalar offsets still allowed for the
affine kernel.

For \(s\ge0\) define local matrices, with each \(x_i,y_i\ne0\),
by
\[
 \begin{split}
   (B_s)_{x,y}
      &= (\Delta_{x_1y_1}\cdots\Delta_{x_sy_s}\varphi)(0),\\
   (B_s^{\rm aff})_{(a,x),y}
      &= (\Delta_{x_1y_1}\cdots\Delta_{x_sy_s}\varphi)(a),
 \qquad
   \Delta_h \varphi(z)=\varphi(z+h)-\varphi(z).
 \end{split}
 \tag{15}
\]
Here the row and column vectors have length \(s\), and the
affine rows also range over \(a\in R\). A zero-length vector
has one possible value and no differences are taken. In
particular \(B_0\) is the single entry \(\varphi(0)\), and
\(B_0^{\rm aff}\) is one column consisting of its values.
Let \(b_s=\operatorname{rank}_K B_s\) and
\(a_s=\operatorname{rank}_K B_s^{\rm aff}\); these are ranks
of fixed matrices independent of \(n\).

**Exact formulas.** For every \(n\ge1\),
\[
 \operatorname{rank} H_n=\sum_{s=0}^m\binom ns b_s,\qquad
 \operatorname{rank} A_n=\sum_{s=0}^m\binom ns a_s.
 \tag{16}
\]
We have \(b_m=a_m=1\). Whenever \((p-1)n>m\) these same
formulas give the respective primitive-normal ranks.
The constants \(a_s\) depend only on the ring, target
characteristic, and \(m\), not on the lower coefficients
of the table. In the homogeneous case the constants
may depend on the table. The formulas plus direct
low-dimensional computation of the finitely many
primitive exceptions are an exact method for fixed
\(R\); evaluations at large binary \(n\) use only fixed
coefficient tables and binomial arithmetic.

**Proof of exact splitting.** In each coordinate of the
row index, apply the invertible operation on functions
which keeps the evaluation at \(0\) and replaces
evaluation at every nonzero value \(z\) by its difference
from evaluation at \(0\). Apply the analogous operation
in each column coordinate. These are tensor products of
elementary invertible matrices; the scalar-offset index
is left intact. Index a transformed row by the set \(S\)
of coordinates at nonzero values (hence differences),
and a column by \(T\). If a coordinate lies in \(S\setminus T\),
that column has \(y_i=0\), so its contribution is independent
of \(x_i\) and the row difference gives zero; the other
mismatch is symmetric. Thus the matrix is block diagonal
by \(S=T\). At one active coordinate, the paired row and
column differences of \(\varphi(z+x_i y_i)\) cancel to
\(\varphi(z+x_i y_i)-\varphi(z)\) since setting either
variable to zero removes the same product. Over all
active coordinates the block is therefore (15), with
\(s=|S|\), including the all-zero support and the free
affine offset. Relabelling coordinates identifies the
\(\binom ns\) blocks of each size.

Write \(\varphi(z)=\sum_{\nu=0}^m A_\nu\beta_\nu(z)\), and use
the coefficient functions \((1+t)^z\) in \(K[t]/(t^Q)\) with
\(z\) represented by any integer lift. A difference of step
\(h\) multiplies this generating series by
\((1+t)^h-1\), independently of representatives, because
\((1+t)^Q=1\bmod t^Q\). Each difference thus contributes
at least one power of \(t\); all coefficients of index at
most \(m\) vanish for \(s>m\). For \(s=m\), only the
top coefficient can contribute, and (15) reduces to
\[
        A_m\prod_{i=1}^m(x_i\bmod p)\prod_{i=1}^m(y_i\bmod p),
\]
independent of the scalar offset. This is a nonzero
rank-one block, even if some rows or columns are zero.
For \(m=0\) the same assertion is just the nonzero constant.
This proves (16) and its top coefficients.

**Proof of affine invariance and primitive stabilization.**
The translates of \(\varphi\) span the whole space of
univariate Newton functions of degree at most \(m\).
Indeed \(\Delta_1\beta_j=\beta_{j-1}\) follows from Pascal's
identity and periodicity, so those translates contain
\(\Delta_1^s\varphi\) for \(0\le s\le m\), whose leading
indices \(m,m-1,\ldots,0\) are distinct with coefficient
\(A_m\ne0\). Translation does not increase the degree.
Consequently at each fixed \(x\) the span of rows in
\(B_s^{\rm aff}\) obtained by varying the offset equals
the span obtained by applying its \(s\) differences to
any Newton basis function of index at most \(m\).
This gives the claimed dependence only on \(m\).

To prove stabilization, look at a linear combination of
columns of the full homogeneous kernel as a function of
the normal \(x\in R^n\). Each column has a binomial
expansion of total degree at most \(m\) in \(x\), by the
same integer affine substitution as in §2, and hence
is a sum of functions depending on at most \(m\) coordinate
positions each. This last property is preserved by arbitrary
linear combinations. For the affine matrix, fix an arbitrary
scalar offset \(a\); exactly the same statement holds as a
function of \(x\) at that offset.

For example the coarser condition \(n>m\) already follows
by anchoring each coordinate at \(1\): if the function vanishes
when any coordinate equals \(1\), only the full-coordinate
component can survive, whereas the degree permits at most
\(m\) active variables. A sharper threshold uses all unit
residues. Write each normal coordinate in digits
\(x_i=\sum_{\ell=0}^{k-1}x_{i\ell}p^\ell\).
The same generating-function identity in characteristic \(p\)
gives the digit formula
\[
  \binom{x_i}{h_i}\bmod p
       =\prod_{\ell=0}^{k-1}\binom{x_{i\ell}}{h_{i\ell}}\bmod p
\]
where the \(h_{i\ell}\) are the base-\(p\) digits of \(h_i\).
Indeed the factors \((1+t^{p^\ell})^{x_{i\ell}}\) contribute
digits below \(p\), so no carry occurs between their selected
exponents. The product Newton basis for all the digits is
linearly independent by its triangular grids. Its degree
weight is \(\sum_{i,\ell}p^\ell h_{i\ell}\) in the ring
Newton coordinates.

A function vanishing on all primitive normals has support
only where every least significant digit \(x_{i0}\) is zero.
It therefore has the form \(\prod_i\mathbf1_{x_{i0}=0}\)
times a function of just the higher digits. If the function
is nonzero, expand that latter function in its product
Newton digit basis and choose a nonzero coefficient.
In each least significant digit the one-point indicator
has nonzero coefficient \((-1)^{p-1}\) at index \(p-1\),
by its \((p-1)\)-st finite difference at zero. Thus in
the full basis the selected higher coefficient times all
these top low-digit coefficients gives a nonzero term of
weight at least \((p-1)n\). Terms from another higher
coefficient cannot cancel it, because the digit basis
is unique. A degree-at-most-\(m\) function supported there
is therefore zero if \((p-1)n>m\).
In the affine case apply the argument for each fixed
scalar offset. Thus any column combination vanishing
on the primitive rows vanishes on the full row set.
Restricting rows is injective on the column space,
proving equality of ranks and not just comparison by a
dimension factor.

Finally for the zero-test \(\delta_0\) with \(m=Q-1\),
the published \(W\) is \(H_n\) and the published \(W^*\)
is \(H_n^{\rm prim}\) with duplicate unit-multiple normal
rows removed. For the published \(A^*\), for every primitive
\(x\) all scalar offsets are realized by a point translation,
since \(y_0\mapsto -x\cdot y_0\) is onto \(R\); a unit multiple
of \(x\) changes the set of offsets bijectively and gives
identical zero-test rows after that reindexing. Thus the
rank of \(A^*\) is the rank of \(A_n^{\rm prim}\).
Equation (16) now gives \(W\) for all dimensions and
\(W^*,A^*\) without exceptions whenever
\(n>(Q-1)/(p-1)\), as claimed. There are only finitely many
smaller \(n\) for each fixed ring; they can be computed from
the published matrices directly, without asserting equality
with the unrestricted rank there.

For instance over \(\mathbf Z/4\mathbf Z\), the finite matrices
(15) for the zero-test have coefficients
\[
         (b_0,b_1,b_2,b_3)=(1,2,2,1),\qquad
         (a_0,a_1,a_2,a_3)=(1,3,2,1).
\]
The first exact checker computes these from the differences
and verifies (16) on raw matrices. Thus the full and reduced
homogeneous polynomials in the stable dimensions are
\(1+2n+2\binom n2+\binom n3\), and the affine polynomial
is \(1+3n+2\binom n2+\binom n3\).
No claim is made that the general cutoff is the smallest
possible one.
