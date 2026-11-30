# Fourier collision bounds after joint public–data path gauges

This is a deterministic certificate for **dropping** signed physical path
terms, not estimating a raw bias and then multiplying its error by a
Hadamard scale. It uses a shared translation acting on both the exposed
and the Gaussian variables; pure-data translations are kept in the same
frequency system as the exposed ones. Strong cancellation can be
certified even when the absolute weight of the signed expansion is large.
The construction is restricted and does not give a general BQP simulator.

## 1. Recovering the joint gauge

Let \(F(t,y,x)\) be explicit Boolean ANF, of fixed total degree, with
conditional degree at most two in \(x\). The prescribed selector is \(t\);
\(y\) is another public block; \(x\) denotes the data to be averaged.
We want a bound on \(\Gamma\mathbb E_{t,y,x}(-1)^F\), with \(\Gamma\)
the **actual** known normalization, possibly exponential. Write
\(F_t(y,x)=F(t,y,x)\). Find the joint translation space
\[
 \mathcal D=\{v\in Y\oplus X:
       \Delta_v F_0\text{ depends only on }y,\quad
       \Delta_v(F_t+F_0)\text{ is constant in }(y,x)\text{ for every }t\}.
\]
Here \(\Delta_v G(w)=G(w+v)+G(w)\). This is a linear space because
\(\Delta_{v+w}G=\Delta_vG+\tau_v\Delta_wG\) and both permitted
function spaces are translation-invariant. For each \(t\), the
constant condition defines a character \(\lambda_D(t)\in\mathcal D^*\).
The standard linear-structure condition is the constant-derivative
part; see [Carlet, *Boolean Functions, Vectorial Functions and
Cryptography*](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf).

The entire space is computable using deterministic polynomial bit
complexity for each fixed total degree. Expand in the selector monomials
to obtain coefficient polynomials in \(y,x\). Every nonconstant selector
coefficient must have constant derivative; the constant selector
coefficient \(F_0\) may have a pure-\(y\) derivative. In the latter
test the forbidden coefficients are just monomials involving data;
a translation cannot turn a pure-\(y\) monomial into a data monomial.
On any candidate direction space where all forbidden derivatives
have no coefficients above degree \(j\), their degree-\(j\)
coefficient vectors depend linearly on the direction. This follows
from the finite-difference identity, since translation preserves
the highest components even modulo permitted monomials. At each
degree \(j\) from the largest coefficient degree minus one down
to zero, test the forbidden components on a direction basis and
restrict to their simultaneous kernel. This returns exactly
\(\mathcal D\). No selector assignments are enumerated. With fixed
degree and explicit ANF, all substitutions and binary rank operations
have polynomial bit complexity.

Let \(K=\ker(\mathcal D\to Y)\), consisting of data-only directions.
Choose a linear section \(z\mapsto(Az,Bz)\) of the projection by
binary elimination, so \(A\) is injective. Use \(y=y_0+Az,\,
x=x_0+Bz\), with \(y_0\) in any complementary space. For fixed
\(y_0\) the phase splits exactly as
\[
 F(t,y_0+Az,x_0+Bz)
    =F(t,y_0,x_0)+H_{y_0}(z)+z\cdot\lambda_S(t),\qquad
 H_{y_0}(z)=F_0(y_0+Az,Bz)+F_0(y_0,0).
\]
The definition of \(\mathcal D\) guarantees that the \(F_0\) difference
does not depend on \(x_0\). Thus no common phase or affine shift has
to be supplied. Write \(g_K(y_0)\) for the character on \(K\) given
by \(\Delta_k F_0(y_0,0)\). It is linear in \(k\) since data shifts
leave \(y_0\) fixed and these derivatives are independent of data.
For
\(w_{y_0}(t)=\mathbb E_{x_0}(-1)^{F(t,y_0,x_0)}\ne0\), necessarily
\(\lambda_K(t)=g_K(y_0)\); any data-only shift with sign one in
\(\Delta_k F_t\) cancels this mean. The required kernel character
can depend on the context \(y_0\). The gauge preserves the uniform
measure and conditional quadraticity.

## 2. Label collisions and physical error

For a vector of Boolean ANF labels \(L(t)\), let \(N\) be the span in
the label space of coefficient columns of degree at least two, and
let \(r(L)\) be the rank of the linear coefficient map modulo \(N\).
For uniform \(t\), every fiber of \(L\) has mass at most \(2^{-r(L)}\):
after projection by \(N\) the label is an affine map with that rank.
This handles nonlinear labels and does not assume they are linear
as a whole. All their coefficient columns are explicit.

Set \(R=r(\lambda_D)\), \(R_K=r(\lambda_K)\). For any \(y_0\), put
\[
 \Phi_{y_0}(z)=\mathbb E_t w_{y_0}(t)(-1)^{z\cdot\lambda_S(t)}.
\]
Parseval groups terms by their frequencies in \(z\). For nonzero weights
all \(\lambda_K(t)\) equal the same required context character, so two
contributing selector values have
the same section frequency if and only if their **full** translation
labels are equal. Hence
\[
 \begin{split}
 \mathbb E_z|\Phi_{y_0}(z)|^2
  &=\sum_{\ell:\ell|_K=g_K(y_0)}
      \big|\mathbb E_t w_{y_0}(t)1_{\lambda_D(t)=\ell}\big|^2\\
  &\le 2^{-R}\mathbb E_t|w_{y_0}(t)|^2 .
 \end{split}
\]
The inequality is Cauchy–Schwarz on each full-label fiber. It is
independent of the chosen section. Using the entire label system,
not just exposed frequencies, can be strictly stronger.

If conditional Gaussian polar rank is at least \(\rho\) throughout
the remaining domain, its nonzero squared mean is at most \(2^{-\rho}\).
Since \(w\) also vanishes unless \(\lambda_K=g_K(y_0)\), the squared physical
error of dropping the term is bounded by
\[
   \big|\Gamma \mathbb E(-1)^F\big|^2
       \le |\Gamma|^2\,2^{-R}\,\mathbb E_{y_0,t}|w_{y_0}(t)|^2
       \le |\Gamma|^2\,2^{-\rho-R-R_K}.
\]
The first inequality only uses that the common sign \((-1)^{H_{y_0}}\) has
norm one. When supplied, an exact or upper rank/validity histogram
can replace the last crude bound. The rank-only implementation may
always take \(\rho=0\); claiming \(\rho>0\) requires an independent
uniform rank proof. Labels and exponents are computed exactly over
\(\mathbb F_2\); squares are dyadic rational for the real circuits
here. Dyadic upper endpoints can be certified by squaring (or by
integer square root at requested accuracy). For a signed sum of
terms, add the certified physical errors by the triangle inequality,
not the raw means. Parseval and Cauchy–Schwarz themselves are
standard; the role of the gauge is to find and certify the appropriate
frequency and kernel system in the compiled path variables.

## 3. Same rate is attained in a genuine normalized family

Use selectors \(t=(u,v,s)\), where \(u,v\in\mathbb F_2^k\) and
\(s\in\mathbb F_2^b\). Let
\[
 L(t)=(u,v,Q(v)),\quad q(y)=y_u\cdot y_v+y_q Q(y_u),\qquad
 Q(v)=v_1v_2\quad(k\ge2).
\]
For \(k=1\) take \(Q=0\). Independently, introduce \(m=2(2k+1)\)
echo work wires and choose
\(A(t)=I+\sum_{j=0}^{2k} t_{j\bmod 2k} e_j e_{2k+1+j}^{\mathsf T}\),
where the first \(2k\) selector coordinates are indexed from zero. The added
matrix squares to zero, so \(A(t)^{-1}=A(t)\). In the
[four-data-Hadamard echo](FactorConditionalGaussianSigns.md), enclose
the Gaussian phase
\[
 (x+Jy)^{\mathsf T}A(t)r+a^{\mathsf T}(x+Jy)+b_0^{\mathsf T}r
\]
where \(J\) includes all \(y\) coordinates into the first half, \(a\)
selects the first second-half bit, and \(b_0\) selects the first
first-half bit. All these are ordinary controlled reversible
operations or phase terms; the affine shift also follows by
a bijective reparametrization of the uniform internal path \(x\).
The echo has exact physical factor \(2^m\). For fixed \(t,y\) the
Gaussian has rank \(2m\) and its sign is a single selector bit;
include the same linear selector term to cancel it. Add
\(u\cdot v+y\cdot L(t)+q(y)\) to the phase. On another \(b\)-wire scratch return,
two Hadamards with intermediate linear character
\((s+y_*)\cdot d\) give \(1_{s=y_*}\), with \(y_*\) an extra
\(b\)-bit exposed block. The variant \(y_*=0\) is allowed. These are return amplitudes, not
postselected probabilities. An ordinary coherent interference
test converts the real return to a one-bit bias.

There is **no** nonzero purely exposed translation meeting the
original data-neutral condition: an exposed shift changes the
linear coefficient of \(r\) through \(A(t)^\mathsf TJy\). The joint
gauge uses \((y_1,Jy_1)\) and recovers every exposed direction, and
the \(d\) directions have kernel labels \(s\), evaluated against
the context \(y_*\). No free shift of \(y_*\) is possible, since it
would change a coefficient of \(d\). For variable \(y_*\), merely
subtracting a common \(H(y)\) and demanding constant derivatives also
misses every nonzero \(d\)-direction; subtracting a public phase does
not change its derivative. Thus \(R=2k+b\),
\(R_K=b\), and \(\rho=2m\). In fact
\[
  \mathbb E_{u,v}(-1)^{u\cdot v+y\cdot L(t)}
       =2^{-k}(-1)^{q(y)} ,
\]
by summing first over \(u\). The physical return is \(2^{-k-b}\),
**equal** to the certificate, even with the nonlinear label and
the true \(2^m\) factor. To make this a constant-gap test, a
uniform two-bit exposed flag can enable the tail only on the
all-one value, with the remaining three branches equal to the
identity. The bias is \(3/4+2^{-k-b}/4\), or its negative under a
sign flip. The total absolute physical weight of the unexpanded
tail assignment signs is \(2^{-b}/4\), while the certified error
of dropping them is \(2^{-k-b}/4\). This is a separation between
two error ledgers, not hardness for the circuit family; the
explicit equality also evaluates the example.

## 4. Verification and boundary

Run `python3 verify_factor_joint_path_collision_bounds.py` in the
research directory. It includes 196 exhaustive exposed-only
fixtures, 144 fixed-reference and 168 moving-context exhaustive joint-translation
and squared-norm fixtures, and six physical-scale examples, with literal small-chart
conditional Gaussian checks. The theorem does not require the
exposed-only constraints and the general test checks the full
joint discovery, not just hand-specified directions. The optional
`--quick` switch skips the twelve-wire residual replay.

The normal run also replays the two-round residuals of the
[physical cubic telescope](FactorPhysicalSignedCubicTelescope.md).
The nine-wire example already has zero remaining terms. The
twelve-wire example has 2,139 remaining terms, all with at most
eight public bits. On each term we try all **coordinate** selector
subsets (a finite here-only search, not a polynomial selector
algorithm). The best rank-only exponent \(R+R_K\) is 0, 1, 2, 3
on respectively 1,278, 702, 146, 13 terms. The normalized
absolute remainder bound \(45349/65536\) (\(\approx0.6920\))
becomes \(2338177/4194304\) (\(\approx0.5575\)), using the
dyadic upper bound \(363/512\) for \(1/\sqrt 2\).
Purely data-kernel rank alone does not improve the original
absolute-weight bound in this replay.

For comparison, exact conditional Gaussian *magnitudes* on these
small charts give a sign-free first-moment bound \(153051/524288\)
(\(\approx0.2919\)); using the collision bound with their second
moments and taking the better bound term by term gives
\(291625559889179/1125899906842624\) (\(\approx0.2590\)),
including exact upward square-root rounding. This improves a
previous physical error certificate, not runtime, and is still
larger than \(1/6\). The full signed moments are not used to
justify these truncations. This finite replay does not choose a
useful split or cheaply obtain magnitudes on large general charts.

No polynomial algorithm is shown for choosing a useful selector
split on arbitrary circuits or for bounding spectral mass when
the joint translation space is trivial. Common high phases,
large effective frequency rank and a paid Gaussian scale are real
structural assumptions; neither small raw bias nor an unrestricted
sign-cancellation promise is assumed.
