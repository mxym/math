# Polynomial jet bounds for matrix powers and exponentials

## 1. A finite-horizon contact theorem

Let \(M(y)\) be a \(d\times d\) matrix over \(\mathbb C[y]\),
with entry degrees at most \(D\), where \(D\ge1\).
For any \(n\ge0\), consider a scalar polynomial
\[
                     f_n(y)=\operatorname{tr}(C_n(y)M(y)^n),
\]
where the observation matrix \(C_n(y)\) has entry degrees at
most \(D\). Its coefficients may depend arbitrarily on \(n\);
no linear recurrence for the observations as \(n\) varies is
assumed. A bilinear observation \(u(y)M(y)^n v(y)\) is included
when the degree of \(u\) plus that of \(v\) is at most \(D\).

Let \(\chi(y,w)=\det(wI-M(y))\). Factor it over
\(\mathbb C(y)[w]\) into monic irreducibles. These factors
belong to \(\mathbb C[y,w]\), since \(\chi\) is monic and
\(\mathbb C[y]\) is integrally closed. Ignore the possible
factor \(w\), which denotes an identically zero eigenvalue.
At a chosen base point \(y_0\), define the nonnegative number
\[
 \overline s
    =\max_{\psi\ne w}\frac{\operatorname{ord}_{y_0}\psi(y,0)}
                          {\deg_w\psi},                     \tag{1}
\]
over the remaining irreducible factors, with maximum zero
if there are none.

**Contact bound.** At every horizon with \(f_n\ne0\),
\[
             \operatorname{ord}_{y_0} f_n
                     \le n\overline s +20D d^3 .             \tag{2}
\]
In particular if all eigenvalues other than the identically
zero ones are units at \(y_0\), Taylor coefficients through degree \(20D d^3\)
detect any nonzero observed polynomial. The term
\(\overline s\) is an average local order per irreducible
factor, not the maximum of individual Puiseux slopes.
It can be zero even in the presence of a permanent
nilpotent spectral block. The theorem makes no claim that
the cubic dimension dependence is optimal.

**Exponential contact bound.** With the same \(M,D,d\), let
\(g_\tau(y)=\operatorname{tr}(C_\tau(y)\exp(\tau M(y)))\),
for any \(\tau\in\mathbb C\) and entry degrees of
\(C_\tau\) at most \(D\). This is an entire function of
\(y\). At every base point where \(g_\tau\) is not
identically zero, its order is at most \(20D d^3\).
There is no condition on the spectrum, including the
zero eigenvalue.

An immediate application is to exact Markov count laws.
Let two finite stochastic models on the same output alphabet
have \(d_1,d_2\) states. Their starts may be arbitrary and
their transition matrices may differ. In each, the observed
label can be deterministic or drawn independently conditional
on the current state, according to a fixed emission law.
Suppose in each transition matrix that eigenvalue zero, if
present, is semisimple. Then at **every** horizon their entire
count-vector laws agree whenever all mixed moments of total
order at most \(20(d_1+d_2)^3\) agree. If one compares
different starts of the same model, \(20d^3\) suffices.
This includes invertible transitions and all finite reversible
models with a positive stationary law, not just positive
generic transitions. The statement determines equality of
laws, not the transition matrices from count data. It is not
a runtime bound for outputting huge-horizon exact moments in
binary encoding.

For continuous-time finite Markov chains, take any finite
list of real state rewards and observe their time integrals
at one fixed time. Any two models with \(d_1,d_2\) states
have equal joint laws for those integrals if their mixed
moments through order \(20(d_1+d_2)^3\) agree. There is
no irreducibility, reversibility, or spectral assumption
for this equality-of-laws statement. On the same fully
labelled state space, the existing full-law identification
theorems for an irreducible generator then also apply to
this finite moment prefix.

## 2. Weighted degrees in the spectral splitting field

Translate \(y_0\) to zero, which does not increase any degree.
Use weight 1 for \(y\) and weight \(D\) for \(w\) or for an
eigenvalue variable. Denote weighted polynomial degree by
\(\deg_\mathrm{wt}\). The coefficient of \(w^{d-j}\) in
\(\chi\) has \(y\)-degree at most \(Dj\), by principal minors.
Thus \(\deg_\mathrm{wt}\chi\le Dd\). The square-free part
\(\Psi(y,w)\), monic in \(w\), is a polynomial divisor of
\(\chi\) and has weighted degree at most \(Dd\), since weighted
degree is additive under polynomial multiplication. It is
square-free as a polynomial in \(w\) over \(\mathbb C(y)\).

Work in a finite splitting field \(E/\mathbb C(y)\) in
characteristic zero, with degree \(e=[E:\mathbb C(y)]\).
For each place \(P\) let \(v_P\) be its integer-normalized
valuation and let \(e_P\) denote its ramification index over
its base place. Constants are algebraically closed, so each
residue degree is one. The sum of the \(e_P\) over any given
base place is \(e\). We use the usual degree-zero property
of the divisor of a nonzero function.

Every root \(\lambda\) of \(\chi\) is integral at finite
places. At a place over infinity it satisfies
\(v_P(\lambda)\ge -D e_P\).
Indeed if it had a strictly larger pole order, the term
\(\lambda^d\) in its equation would have strictly lower
valuation than every coefficient times a smaller power,
which is impossible. It follows that for any nonzero
element obtained by evaluating a polynomial
\(A(y,\lambda_1,\ldots,\lambda_k)\) of weighted degree
at most \(L\),
\[
                  \sum_{P\mid 0}v_P(A)\le e L.              \tag{3}
\]
Such an element has no finite poles, and its pole divisor
at infinity has degree at most \(eL\); the finite zero
sum is bounded by this. The same argument bounds the
finite order sum of any nonzero polynomial that appears
as a denominator. No bound on \(e\) will be needed.

For a nonzero root \(\lambda\) of irreducible polynomial
\(\psi\) over \(\mathbb C(y)\), the norm identity gives
\[
 \frac{1}{e}\sum_{P\mid0}v_P(\lambda)
           =\frac{\operatorname{ord}_0\psi(y,0)}{\deg_w\psi}.
                                                                  \tag{4}
\]
In fact \(\operatorname{Norm}_{E/\mathbb C(y)}(\lambda)\)
is the signed constant term of \(\psi\) raised to
\(e/\deg_w\psi\), and base valuation of that norm sums
the valuations over the places above zero. This explains
the averaged order in (1).

## 3. Uniform denominators from one spectral root at a time

Fix \(n\ge d\); for \(n<d\) the ordinary degree of \(f_n\)
is at most \(D(n+1)\le Dd\). The resolvent sequence identity
is
\[
 \operatorname{tr}\big(C_n(y)(wI-M(y))^{-1}\big)
       =\frac{N(y,w)}{\chi(y,w)},\qquad
 N(y,w)=\operatorname{tr}\big(C_n(y)\operatorname{adj}(wI-M(y))\big).
\]
The coefficient of \(w^{-n-1}\) at infinity equals
\(f_n(y)\). The numerator has \(w\)-degree at most \(d-1\)
and weighted degree at most \(Dd\). Use its partial
fractions over \(E\). At a distinct root \(\lambda_i\)
of multiplicity \(m_i\), write the pole terms as
\(\sum_{r=1}^{m_i} h_{ir}(w-\lambda_i)^{-r}\).
An identically zero root contributes no coefficient at
\(w^{-n-1}\) for \(n\ge d\), even for a defective block.
At a nonzero root the contribution is
\[
              f_i=\lambda_i^n a_i,\qquad
 a_i=\sum_{r=1}^{m_i}\binom{n}{r-1} h_{ir}\lambda_i^{-(r-1)}.
                                                                  \tag{5}
\]
In particular \(f_n\) is the sum of these at most \(d\)
terms. Distinct roots may coincide at \(y=0\); denominators
are tracked throughout, and no simple-spectrum hypothesis
is imposed.

We control each \(a_i\) using polynomials in just \(y,w\)
evaluated at \(w=\lambda_i\). Fix \(m=m_i\) and put
\[
 c_j(y,w)=\frac{\partial_w^{m+j}\chi(y,w)}{(m+j)!},
             \qquad N_j(y,w)=\frac{\partial_w^j N(y,w)}{j!}.
\]
At \(\lambda_i\), \(c_0\ne0\), and the \(c_j\) are the
Taylor coefficients of the remaining denominator after
removing the multiplicity-\(m\) factor. The partial
fraction coefficient \(h_{ir}\) is the coefficient at
Taylor order \(m-r\) of \(N\) divided by that remaining
denominator. Its denominator can be written as
\(c_0^{k+1}\), \(k=m-r\), with a polynomial numerator
of weighted degree at most \((k+1)Dd\). This follows
directly from the Taylor quotient recursion: for a
coefficient with numerator \(B_k\), one takes
\[
              B_k=N_k c_0^k
                      -\sum_{j=1}^k c_j B_{k-j}c_0^{j-1}.
\]
The bounds \(\deg_\mathrm{wt}N_j\le Dd\) and
\(\deg_\mathrm{wt}c_j\le D(d-m)\) suffice by induction.
Everything in this recursion is polynomial before
evaluation; no inverse differences of other roots are
required.

Thus in (5) an initial common denominator for \(a_i\)
is \(w^{m-1}c_0^m\) evaluated at the root. Its numerator
has weight at most \(Ddm+D(m-1)\): clearing each term
above introduces \(c_0^{m-k-1}\) and \(w^k\), and the
binomial factors are constants in \(y,w\).
Use the slightly larger denominator
\[
      \Omega_i(y,w)=w^{m}c_0(y,w)^m\,\Psi_w(y,w),
               \qquad L_i=3Dd\,m .
\]
It is nonzero at the root as an element of \(E\),
since the root is not identically zero and
\(\Psi_w(y,\lambda_i)\ne0\).
We can write both
\[
        a_i=\frac{U_i(y,\lambda_i)}{\Omega_i(y,\lambda_i)},
     \qquad
        \theta_i=\frac{\lambda_i'}{\lambda_i}
          =\frac{V_i(y,\lambda_i)}{\Omega_i(y,\lambda_i)}
\]
with all three numerator/denominator polynomials of
weighted degree at most \(L_i\). For the first numerator,
multiply the preceding numerator by the extra factor
\(w\Psi_w\), of degree at most \(Dd\). For the second,
implicit differentiation gives
\(\theta_i=-\Psi_y/(w\Psi_w)\) at the root, and its
common numerator is
\(-\Psi_y w^{m-1}c_0^m\).
The chosen \(L_i\) covers these degree bounds also for
\(d=1\). Coefficients of \(U_i\) can depend on \(n\);
its polynomial degree is the uniform quantity.

On polynomials \(A(y,w)\) evaluated at \(\lambda_i\),
the operator \(\mathcal D_i=\Omega_i\,d/dy\) is
polynomial, given by
\[
 \mathcal D_i A =
  \frac{\Omega_i}{\Psi_w}(\Psi_w A_y-\Psi_y A_w).
\]
Its output has weighted degree at most
\(\deg_\mathrm{wt} A+2L_i\), using the displayed
degree bounds on \(\Psi,\Omega_i\). The logarithmic
derivative formula is
\[
 (d/dy)^j f_i
          =\lambda_i^n (d/dy+n\theta_i)^j a_i.
\]
If a polynomial numerator \(A\) at stage \(j\) has
denominator \(\Omega_i^s\), applying \(d/dy+n\theta_i\)
gives denominator \(\Omega_i^{s+2}\) and numerator
\[
       (\mathcal D_i A)\Omega_i-s A\,\mathcal D_i\Omega_i
                       + n V_i A\Omega_i.
\]
The numerator weight increases by at most \(3L_i\).
Consequently the \(j\)-th differentiated term with
\(\lambda_i^n\) factored out has a numerator of weight
at most \((1+3j)L_i\) and denominator
\(\Omega_i^{1+2j}\). This is the key bound independent
of the exponent \(n\).

## 4. A Wronskian summed over all places above the centre

Choose a linearly independent sublist of the nonzero
terms \(f_i=\lambda_i^n a_i\) spanning them over
\(\mathbb C\), and write \(f_n\) as its linear
combination. Let the list have size \(r\le d\).
Its Wronskian \(W\) with rows of derivative orders
\(j=0,\ldots,r-1\) is nonzero. One proof is to expand
the functions in Puiseux series at any fixed place
and use elimination over \(\mathbb C\) so that the
leading exponents of the independent list become
distinct. The leading determinant of their derivatives
is a nonzero Vandermonde determinant in those exponents
written in the falling-factorial basis. The change of
basis is constant and invertible, so the original
Wronskian is nonzero.

Factoring \(\lambda_i^n\) out of each chosen column
leaves a rational expression \(W_\mathrm{red}\).
In column \(i\) take common denominator
\(\Omega_i^{2r-1}\); its numerator entries now have
weight at most \((3r-2)L_i\) by §3. Hence
\[
  W=(\prod_i\lambda_i^n) W_\mathrm{red},\qquad
  W_\mathrm{red}=\frac{G(y,\lambda_1,\ldots)}
                       {\prod_i\Omega_i(y,\lambda_i)^{2r-1}},
    \qquad \deg_\mathrm{wt}G\le9D d^3.                       \tag{6}
\]
Indeed the determinant uses one entry per column,
and \(\sum_i m_i\le d\).
The numerator is nonzero after evaluation.
All factors in its denominator are integral at finite
places, so by (3),
\[
                  \sum_{P\mid0} v_P(W_\mathrm{red})
                              \le 9 D d^3 e .
\]

Because \(f_n\ne0\), fix a column \(i_*\) whose
coefficient in its independent-list representation
is nonzero, and replace that column by \(f_n\) and
its derivatives. This multiplies the Wronskian by
a nonzero scalar in \(\mathbb C\). At a place
\(P\mid0\), differentiation \(d/dy\) lowers valuation
by at most \(e_P\) (use a local parameter with
\(y=t^{e_P}\) in characteristic zero).
Taking the least term valuation in the new determinant
and cancelling the factors from the other columns yields
\[
 e_P\,\operatorname{ord}_0 f_n
 \ \le\ n v_P(\lambda_{i_*})
       +v_P(W_\mathrm{red})
       -\sum_{i\ne i_*}v_P(a_i)+ e_P\binom r2 .             \tag{7}
\]
Here it is essential that \(f_n\) is a polynomial
over the base: its valuation is \(e_P\operatorname{ord}_0 f_n\)
at **every** such place. Also
\(-v_P(a_i)\le v_P(\Omega_i)\) there, since the numerator
is integral. Their summed cost by (3) is at most
\(e\sum_i L_i\le3D d^2 e\).

Sum (7) over all \(P\mid0\), divide by their total
ramification \(e\), and apply (4). This gives the
stronger explicit bound
\[
   \operatorname{ord}_0 f_n
    \le n\frac{\operatorname{ord}_0\psi_{i_*}(y,0)}
                   {\deg_w\psi_{i_*}}
                  + 9D d^3+3D d^2+\binom d2 ,
\]
which implies (2). This all-place averaging is what
prevents the degree of the splitting field from
entering the final order bound. It requires neither
a nondegeneracy hypothesis on root ratios nor a
list of exceptional integer horizons. The separation
of a small Wronskian from the power factors is a
known approach for polynomial and algebraic powers;
the use here is with all roots of a matrix pencil,
including repeated generic roots and their several
local branches.

## 5. The same argument for the matrix exponential

Keep the notation of the resolvent and now let its
numerator use \(C_\tau\) in place of \(C_n\).
The partial fraction coefficients \(h_{ir}\) of §3
give, by the usual Jordan formula for an exponential,
\[
       g_\tau(y)=\sum_i \exp(\tau\lambda_i(y)) a_i(y),
   \qquad
       a_i=\sum_{r=1}^{m_i}
                  \frac{\tau^{r-1}}{(r-1)!}\,h_{ir}(y).      \tag{8}
\]
For example in a primary block
\((wI-M)^{-1}\) expands as
\(\sum_j (M-\lambda I)^j/(w-\lambda)^{j+1}\),
whereas the exponential expands as
\(e^{\tau\lambda}\sum_j \tau^j(M-\lambda I)^j/j!\).
This is why the same resolvent coefficients appear in
(8). The formula includes a possible identically zero
root and its full nilpotent part.

Now use \(\Omega_i=c_0^m\Psi_w\) and
\(\theta_i=\lambda_i'\). The estimates with
\(L_i=3Dd\,m\) remain valid: there is no factor of
\(w\) in the amplitude denominator, and the common
numerator for \(\theta_i\) is \(-\Psi_y c_0^m\).
With \(\tau\) replacing \(n\), the differentiated
terms have the same denominator and degree bounds.
Thus the reduced Wronskian in (6), after factoring
out \(\exp(\tau\lambda_i)\) instead of \(\lambda_i^n\),
is again algebraic with the same degree ledger.

Here one must justify using one constant linear basis
of the terms simultaneously at all places. Regard the
splitting field as the meromorphic function field of
its connected compact complex curve. On the connected
open curve obtained by removing the finitely many
places over infinity, the eigenvalue functions are
holomorphic and single-valued, so their exponentials
are holomorphic and nowhere zero. The partial fractions
make the summands in (8) meromorphic there. A constant
linear relation among them at one germ is a relation
on the entire open curve by the identity theorem.
Choose a basis in that global constant span; the
Wronskian is nonzero, for instance by the same local
elimination argument as in §4. Formula (8) equals the
pullback of the entire base function \(g_\tau\), first
on the generic primary decomposition and then
meromorphically everywhere on this curve.

At every place over zero the exponential factors are
units, and \(v_P(g_\tau)=e_P\operatorname{ord}_0 g_\tau\)
for its germ on the curve. After the same column
replacement the estimate (7) holds without its
\(n v_P(\lambda_{i_*})\) term. All remaining
valuation estimates use the algebraic reduced
Wronskian and amplitudes, not the exponentials
at infinity. Sum and divide as before to get the
claimed bound. This argument accommodates algebraic
branching even when eigenvalues coalesce at the
base point.

## 6. Consequences for finite Markov counts and time integrals

For one model with row-stochastic matrix \(P\) and
start \(\mu\), let \(E(\mathbf z)\) be the diagonal
matrix of the one-step emission generating polynomials.
For a deterministic label this is just its variable;
for random labels the diagonal entry is a probability
weighted sum of the variables. Thus \(E(\mathbf1)=I\).
Independence of emissions given the states, and
the Markov property, give the count-vector PGF
\[
        F_n(\mathbf z)=\mu E(\mathbf z)
                           (P E(\mathbf z))^{n-1}\mathbf1 .
\]
This equality is also the purely formal matrix product
for deterministic labels.

For comparison of two models form the block diagonal
pencil and the signed start row, with \(\mathbf1\)
on both blocks in the readout. Its dimension is
\(d_1+d_2\). Comparing two starts of one model
does not require doubling. Shift \(\mathbf z\) by
\(\mathbf1\); mixed binomial moments are the coefficients
after shifting. Mixed raw moments give exactly the
same lower-order coefficients: the one-variable
falling-factorial basis change is triangular in each
coordinate, and tensoring preserves the total-degree
filtration.

If a signed difference polynomial is nonzero, its first
nonzero homogeneous component is nonzero on some line
\(\mathbf z=\mathbf1+\mathbf c y\). Choose such a line.
Its univariate order of vanishing is precisely the
total order of the original shifted difference.
On that line the transfer and observation matrices
have degree at most one, to which (2) applies.

To verify \(\overline s=0\), write \(M(y)=P E(\mathbf1+\mathbf c y)\).
The diagonal factor is invertible at zero and over
\(\mathbb C(y)\), so the nullity is constant near zero
and at the generic point. Let the nullity be \(k\).
Then the characteristic polynomial is divisible by
\(w^k\) over \(\mathbb C[y,w]\). If the zero eigenvalue
of \(P\) is semisimple (or absent), its algebraic
multiplicity at \(y=0\) is exactly \(k\); the remaining
factor has nonzero constant term there. This proves
that every non-identically-zero root is a unit at
zero in all branches. The argument is blockwise for
two models. This uses the product form for state
emissions; no corresponding assertion is made for
general pencils of edge-dependent emissions where
the rank may change at the unit point.

For scale, invertible pencils can already have contact
order \(d-1\) at arbitrarily large \(n\):
\(M(y)=I+yN\) with \(N\) a single nilpotent
Jordan block of length \(d\) has the corner
\(\binom n{d-1}y^{d-1}\) when \(n\ge d-1\).
A Markov linear-order obstruction follows also from the
earlier singleton cyclic-rank theorem for a positive
invertible matrix having every mean-zero direction
active. In contrast, the fixed four-state binary
example in that paper has unbounded order and a
nonsemisimple zero. It therefore lies outside the
unit-root case here. For a nonunit elementary pencil
\(\begin{psmallmatrix}0&1\\y&0\end{psmallmatrix}\),
the nonzero-root factor has mean slope \(1/2\);
its even powers have a diagonal monomial of exact
order \(n/2\), showing why a general contact bound
cannot omit the slope term.


For continuous time, write \(Q\) for a generator and
let \(r_i(x)\) be the listed real rewards at each state.
At a fixed time \(T\ge0\) their joint moment generating
function is, by the finite-state Feynman--Kac formula,
\[
 \mathbb E_\mu \exp\!\left(
    \sum_i z_i\int_0^T r_i(X_t)\,dt\right)
 =\mu\exp\!\left(T\Big[Q+
         \operatorname{diag}\big(\textstyle\sum_i z_i r_i(x)\big)
                      \Big]\right)\mathbf1.
\]
Indeed the column of such expectations conditional on
its initial state solves the matrix backward equation
with this potential and initial column \(\mathbf1\).
Compare two models by block diagonal concatenation with
the signed start, and restrict a nonzero lowest
homogeneous component to a line through \(\mathbf z=0\).
The resulting pencil is affine and its function is of
the form (8) with \(D=1\). Hence equality of all mixed
moments through the stated order forces equality of
the entire moment generating functions. The vectors
are bounded at fixed \(T\), so equality of their
entire transforms gives equality in law. Fully
labelled occupation times are the rewards given by
the indicators of the individual states. For that
special case, at a strictly positive observation time,
an irreducible first model on the same label set can use Pemmasani's full-law results
after this finite-moment reduction; we do not
reprove or enlarge his identification of generators.
