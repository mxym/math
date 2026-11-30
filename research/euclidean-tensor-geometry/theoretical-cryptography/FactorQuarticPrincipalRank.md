# A sharp principal-rank bound and a physical quartic phase simulator

**Results.** A random principal submatrix of any finite binary
alternating matrix has half-rank stochastically at least the
corresponding binomial variable for disjoint matching edges; the
matching extremizer is sharp. This gives a deterministic additive
algorithm for a structured but dense class of genuine quartic
phases. The result allows arbitrary quadratic couplings in the data
variables, and uses the **physical** normalization after a Gaussian
gauge. There is an ordinary coherent circuit for these phases
without postselection, with constant-gap examples whose signed
cubic representation has exponentially small raw bias. The
simulation does not apply to arbitrary BQP circuits.

## 1. Principal-rank stochastic domination

Let \(A\) be any \(n\times n\) binary alternating matrix of rank
\(2k\). Include each coordinate in \(S\) independently with probability
at least \(p\). Then
\[
             \tfrac12\operatorname{rank}A[S,S]
                        \ \succeq\ \operatorname{Bin}(k,p^2) .      \tag{1}
\]
Here \(\succeq\) is stochastic domination. In particular for \(0\le t\le1\)
we have
\[
  \mathbb E\,t^{\operatorname{rank}A[S,S]/2}
                     \le (1-p^2(1-t))^k .                         \tag{2}
\]
The convention \(0^0=1\) makes the endpoint meaningful.

**Proof.** One can restrict to a nonsingular principal submatrix
of size \(2k\), since that can only lower the sampled rank. Such a
principal submatrix is found by alternating two-coordinate pivots
and their Schur complements. Induct on \(k\) for a nonsingular
matrix. Expand its nonzero Pfaffian along any row, and choose
an edge \(ij\) with matrix entry 1 such that deleting both
\(i,j\) leaves a nonsingular alternating matrix \(C\) of size
\(2k-2\). The Pfaffian argument can be read as parity of perfect
matchings: in characteristic two, opposite orientations of a
cycle of length at least three cancel in the determinant, leaving
the squares of matching products; expansion by the partner of
\(i\) gives the claimed edge. Pivoting instead on \(i,j\) leaves
another nonsingular alternating matrix \(B\), the Schur complement
on the same remaining coordinates.

The event that both \(i,j\) are selected has probability
\(p_i p_j\ge p^2\). In that event the selected principal half-rank
is \(1+\tfrac12\operatorname{rank}B[S',S']\), where \(S'\) is the
sample of the other coordinates; the small pivot commutes with
restricting those coordinates. In the other cases the rank is
at least \(\operatorname{rank}C[S',S']\), since all these
selected \(S'\) rows and columns are still present. The law of \(S'\)
does not change under conditioning on the two sites. By induction
both \(B\) and \(C\) dominate \(\operatorname{Bin}(k-1,p^2)\).
Mixing gives domination of that binomial plus an independent
Bernoulli variable of parameter \(p_i p_j\), and therefore (1).

For common \(0<p<1\) and \(0<t<1\), equality in (2) occurs exactly
for a disjoint union of \(k\) edges and isolated vertices in the
given coordinate basis. Such matchings clearly give equality.
Conversely, after taking a nonsingular principal core
of full rank, any edge outside that principal block
causes strictness on the positive-probability sample consisting of
its endpoints. So all other vertices must be isolated. In the
nonsingular part, if the pivot-site \(i\) or \(j\) has a neighbor
among the remaining coordinates, sample only that endpoint and
that neighbor. The rank inequality in the event that only one
of \(i,j\) is chosen is then strict. Thus equality implies the
pivot edge is isolated; induction finishes the classification.
This is a rank-sensitive upper extremum for a specialization of
the bivariate interlace polynomial, not an estimate from edge
density or maximum degree.

## 2. A rank bound that survives an arbitrary fixed quadratic perturbation

For a Boolean word \(y\) let \(D_y=\operatorname{diag}(y)\).
For any fixed alternating \(B\) and uniform \(y\in\mathbb F_2^n\),
put
\[
   M(y)=B+D_y A D_y .
\]
With \(k=\tfrac12\operatorname{rank}A\),
\[
 \mathbb E_y2^{-\operatorname{rank}M(y)/2}
                    \le (31/32)^k .                               \tag{3}
\]
If \(B=0\) the sharper bound \((7/8)^k\) follows directly
from (2) at \(p=t=1/2\), and is attained by matchings.

For (3), take an independent copy \(y'\).
The square of the expectation is bounded by
\(\mathbb E\,2^{-\operatorname{rank}(M(y)+M(y'))/2}\)
by rank subadditivity. Let \(S_1\) be the sites with
\((y_i,y'_i)=(1,0)\) and \(S_2\) the sites with label \((0,1)\).
On their union, the difference matrix has exactly the two
diagonal blocks \(A[S_1,S_1]\) and \(A[S_2,S_2]\), and zero
cross-block entries: at opposite labels neither product
\(y_i y_j\) nor \(y'_i y'_j\) contributes. Put
\(f_A(T)=2^{-\operatorname{rank}A[T,T]/2}\).
Hence the squared expectation is at most
\(\mathbb E f_A(S_1) f_A(S_2)\).
This is at most the product of the two means. Indeed
\(f_A(S_1)\) decreases in \(S_1\), while
\(\mathbb E[f_A(S_2)\mid S_1]\) increases in \(S_1\):
given \(S_1\), the other sites enter \(S_2\) independently
with probability \(1/3\), so enlarging \(S_1\) removes
eligible sites. Oppositely monotone functions of independent
Bernoulli indicators have nonpositive covariance (the usual
product-measure correlation inequality, or induction by
conditioning on one coordinate). Each marginal sample
has parameter \(1/4\), so each mean is at most \((31/32)^k\)
by (2). Taking the square root proves (3).
No statement is made that \((31/32)^k\) is optimal when \(B\)
is allowed.

## 3. Deterministic signed approximation after the Gaussian gauge

Let \(y,z\in\mathbb F_2^n\) and \(w\) be independent uniform
spectator bits (which can be absent). Write
\[
 \begin{split}
     u(y,z,w)&=y\odot z+L y+N w+b,\\
     F(y,z,w)&=q(u(y,z,w))+R(y,z,w),
 \end{split}
\]
where \(q\) and \(R\) are specified Boolean quadratics,
\(\odot\) is coordinatewise product, and \(L,N,b\) are arbitrary
specified binary affine data. In particular \(L\), the polar of
\(q\), and all cross couplings in \(R\) may be dense. There is
no independent-product assumption on the composed \(u\)'s.
Fix any legitimate physical multiplier \(\Gamma'\), with
written rational upper bound \(G\ge|\Gamma'|\).
We can estimate \(\Gamma'\mathbb E(-1)^F\) with absolute
error \(\epsilon>0\) in time polynomial in the written instance,
\(\max(1,G/\epsilon)\), and the accuracy bits as needed.
For an exact rational/dyadic \(\Gamma'\) the low-rank branch is
exact; an efficiently approximable multiplier can be rounded
separately.

Let \(A\) be the polar of \(q\) and \(B\) the \(zz\) polar block
of \(R\). On each fixed \(y,w\), \(F\) is quadratic in \(z\) with
polar \(B+D_yAD_y\). A signed Gauss sum with polar rank \(r\)
is zero or has absolute normalized value \(2^{-r/2}\).
Thus
\[
 \left|\Gamma'\mathbb E_{y,z,w}(-1)^F\right|
 \le G(31/32)^k,\qquad k=\tfrac12\operatorname{rank}A ,
\]
or \(G(7/8)^k\) when \(B=0\). These are pointwise in the
choices of all linear coefficients and in the spectator word.
If this bound is at most \(\epsilon\), output zero. Powers of
the rational constants can be compared exactly; no floating
test is needed.

Otherwise \(k=O(\log(G/\epsilon))\). The normalized Walsh
coefficients of \(g(u)=(-1)^{q(u)}\) have affine support of size
\(2^{2k}\), found by solving
\[
                    s\cdot v = q(v)+q(0),\qquad v\in\ker A .
\]
In fact a shift by such a radical vector multiplies the sum
for frequency \(s\) by its displayed character, while on
supported frequencies the nondegenerate quotient contributes
a Gauss factor \(2^{-k}\) with computable sign. Enumerate
the support, and compute exactly
\[
 \mathbb E_{y,z,w}(-1)^F
     =\sum_{s\in\operatorname{supp}\widehat g}
             \widehat g(s)\,
                 \mathbb E_{y,z,w}(-1)^{R(y,z,w)+s\cdot u(y,z,w)} .
                                                                    \tag{4}
\]
Each inner expectation is now an ordinary quadratic Gauss
sum on **all** variables. Both the inner values and the Walsh
coefficients are dyadic with polynomial bit lengths, and
binary Gaussian elimination implements them. There are at
most \(\operatorname{poly}(G/\epsilon)\) terms in this branch.
The theorem does not assume one can use an exponentially
large physical normalizer at constant raw accuracy. It
therefore differs in scope from an additive estimate for an
unscaled bounded-degree Boolean phase and from an argument
using an independent product structure of the \(u\)'s.

## 4. A real coherent normalization, not postselection

For general \(q\), extend it to a nondegenerate quadratic
\(q^+\) on \(h=n+\dim\ker A\) bits, keeping
\(q^+(u,0)=q(u)\) up to a known constant. Pair a basis of the
radical with fresh coordinates, using dual linear functionals
on the original space. This extension has zero radical:
evaluating its polar against the original radical basis
first forces all fresh coefficients to be zero, after which
the fresh tests force the remaining radical vector to vanish.
Put a possible constant of \(q\) into \(R\), so \(q^+(0)=0\).
Write \(u'\) for \(u\) padded with zeroes.
Let \(Q\) be the normalized Walsh dual of \(q^+\), with
the precise sign chosen so that
\[
 2^{-h}\sum_x(-1)^{Q(x)+x\cdot t}
                 =2^{-h/2}(-1)^{q^+(t)} .
\]
Existence, quadratic degree, and efficient construction
are the nondegenerate Gauss identity (or its inverse Walsh
transform).

On a computational data word, prepare \(h\) work bits
\(\lvert+\rangle^{\otimes h}\), put phase \(Q(x)+x\cdot u'\)
on them, and apply \(H^{\otimes h}\). At work output \(t\)
the amplitude is \(2^{-h/2}(-1)^{q^+(t+u')}\).
Apply a diagonal correction \(q^+(t)+B_{q^+}(t,u')\).
By the polar identity the phase at every \(t\) is now
\((-1)^{q^+(u')}\). Another \(H^{\otimes h}\) returns
the work bits to zero, leaving this phase on the data.
Add \(R\) to get the stated quartic diagonal action.
Except for the Hadamards, the displayed unconditioned
phases have degree at most three. The correction is
coherent on **all** Fourier outputs, not conditional on
observing \(t=0\).

To read the signed average as a physical output, prepare all
data and a control bit in plus, replace \(u'\) above by
\(c\,u'\) and \(R\) by \(c R\), and read \(X\) on the control
(or apply final \(H\) and read \(Z\)). Since \(q^+(0)=0\),
this implements relative phase \((-1)^F\) exactly on the
control. The controlled diagonal products have fixed arity
at most four and are implementable by the standard
Hadamard/Toffoli gates with clean reversible workspace.
No unknown phase, measurement, or division by an
experimentally rare outcome is involved. The actual bias
therefore has the exact cubic representation
\[
 \mathbb E(-1)^F
       =2^{h/2}\,\mathbb E_{x,y,z,w}
                     (-1)^{Q(x)+x\cdot u'(y,z,w)+R(y,z,w)}.         \tag{5}
\]
The large factor in (5) is legitimate physical normalization:
performing the indicated Gaussian elimination makes
\(\Gamma'=1\) in §3.

For a dense constant-gap example let \(n=2s\) with \(s\)
odd. Let \(A_0,B_0\) be the two groups of \(s\) coordinates.
Use \(q(u)=(\sum_{i\in A_0}u_i)(\sum_{j\in B_0}u_j)\),
of rank two, \(R=0\), and set each row of \(L\) to the
parity of all opposite-group \(y\) coordinates. The two
arguments of the product are then
\[
 \sum_{i\in A_0}y_i z_i+\sum_{j\in B_0}y_j,\qquad
 \sum_{j\in B_0}y_j z_j+\sum_{i\in A_0}y_i .
\]
Each separate sign averages to zero. Their joint sign
averages to \(2^{-n}\), since the \(z\)-average forces
\(y=0\). Expanding the two-bit sign \((-1)^{ab}\) over
its four characters gives physical bias
\((1-2^{-n})/2>1/3\). A known sign flip gives the
opposite decision gap. Meanwhile (5) uses \(h=2n-2\)
and raw bias exponentially small in \(n\).
For contrast the pure matching \(q(u)=\sum_{i=1}^{64}
u_{2i-1}u_{2i}\), \(R=L=N=b=0\), on 128 products
attains the \(B=0\) screening bound \((7/8)^{64}<10^{-3}\)
at physical precision. Neither example gives a compiler
of arbitrary circuits into this structure.

## Replay and comparison

Run `python3 verify_factor_quartic_principal_rank.py`
in normal mode. It checks all 33,867 binary alternating
matrices through size six, both Bernoulli laws \(1/2,1/4\)
with all stochastic thresholds, and the matching equality
claim for the tested moment. It also checks 86 actual signed
quartics by direct enumeration versus (4), 31 coherent
bent gauges including degenerate input forms and both
control values, and five dense constant-gap cases through
42 product coordinates. All arithmetic is exact.

For background on induced-rank polynomials see
[Arratia--Bollobás--Sorkin](https://arxiv.org/abs/math/0209054).
[Roetteler](https://arxiv.org/abs/0811.3208) uses the usual
dual-bent Fourier mechanism for hidden shifts. The
Gauss elimination here is consistent with the
[cubic-to-quartic degree obstruction](FactorCubicGaussWedge.md):
we keep and directly treat the useful quartics rather than
try to restore cubic degree. The prior
[independent local-weight quadratic contraction](FactorCubicFrameRounding.md)
does not by itself handle the dense \(Ly\), which couples
the \(u_i\)'s. Here it is the random principal-rank
inequality that permits the large-rank screen in physical
units. These distinctions are not claims of priority on
Fourier duality, interlace polynomials, or Gaussian sums.
