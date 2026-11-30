# Signed role contraction and triangular gauges on two regular H/CCZ echoes

**Scope.** These are exact deterministic replays of two fixed physical circuits
and a simple witness-parameterized contraction rule. They do not provide a
polytime compiler for BQP, or prove \(P=BQP\). The replays keep the entire
signed observable, not the raw Boolean expectation to constant additive
precision. They also do not beat direct simulation on 9 or 12 qubits.

## 1. Exact role integration

Let \(f\) be given by its square-free Boolean ANF, and \(X\sqcup Y\) be a
partition of its variables. If every monomial of \(f\) contains at most one
variable in \(Y\), write
\[
 f(x,y)=R(x)+\sum_{y_i\in Y} y_i Q_i(x).
\]
The constant of \(Q_i\), if any, accounts for the original linear monomial
\(y_i\). A direct character sum, including \(Q_i=1\) or \(Q_i=0\), gives
\[
 2^\gamma\mathbb E_{x,y}(-1)^{f(x,y)}
 =2^\gamma\mathbb E_x\left[(-1)^{R(x)}
           \prod_i {\bf1}\{Q_i(x)=0\}\right].                          \tag{1}
\]
A role average does **not** decrease \(\gamma\): its two branches have
already been divided by two when they give an indicator.

Given \(Y\), introduce one factor for each indicator and one signed factor
per monomial in \(R\). Given an order of \(X\), replace all factors involving
the next variable \(x_j\) by the sum of their product over \(x_j=0,1\), leaving
all other factors alone. An empty bucket adds a factor 2. This elementary
identity is exact regardless of signs. If the filled primal graph for the
factors has induced width \(w\), excluding the eliminated variable from its
current bucket union, the resulting integer sum has bit complexity
\(2^{w+1}\operatorname{poly}(L)\) for explicit ANF input length \(L\).
Every initial factor scope is a clique, so no initial table needs more than
\(w+1\) variables. Factors accumulated into distinct buckets have
summed disjoint sets of coordinates; equivalently each table entry can be
expanded into a sum of at most \(2^{|X|}\) products of original entries
in \(\{0,\pm1\}\). The integer size is thus polynomial, including the exact
power-of-two factor in (1) when \(|\gamma|\) is bounded by the input circuit
size. A supplied short-width order is verifiable, and a specified
heuristic order such as min-fill is deterministic; there is no claim that an
efficient heuristic or a general compiler attains logarithmic width.

## 2. Exact triangular normalization

After the role average, suppose one equation has the form
\(Q_i=x_j+H(x_{\ne j})\) where \(H\) does not depend on \(x_j\). For arbitrary
signed products of the other factors \(W\),
\[
 \mathbb E_{x_j}[{\bf1}\{Q_i=0\}W(x_j,x_{\ne j})]
  =\frac12 W(H(x_{\ne j}),x_{\ne j}).                                 \tag{2}
\]
This operation differs from (1): it removes the constraint, substitutes the
unique feasible bit, and **subtracts one** from the physical exponent
\(\gamma\) under the remaining uniform average. A zero polynomial constraint
can be dropped without changing the exponent. A contradictory constant
constraint makes the observable zero. Equations can be carried in explicit
ANF, substitution reducing \(x_j^2=x_j\) and collecting duplicate monomials
over \(\mathbb F_2\). Given a pivot list, verification of each algebraic step
costs polynomial in the sizes of the explicit ANFs at that step; there is
no guarantee against exponential ANF growth. If a pivot list has polynomial
intermediate ANF sizes and reduces \(2^\gamma\) to a polynomial, direct
sampling of the remaining sign-times-indicator gives an additive
**randomized**, not deterministic, polynomial-time estimate (variance at
most one before scaling). A deterministic bound needs a separate
contraction, derandomization argument or other certificate. Even a
polynomial bound for this reduction on every echo is not proved.

## 3. Exact results on the fixed physical echoes

The inputs and Gaussian radical implementation are those of
[the 9-qubit regular stress echo](https://github.com/mxym/math/blob/be3a1b6a1cdedaededb88eb343e56f09e7962d16/research/euclidean-tensor-geometry/theoretical-cryptography/FactorRegularEchoStress.md)
and [the 12-qubit asymmetric stress echo](https://github.com/mxym/math/blob/0e3df04f6d55f380a4255176f4180421975bd2b5/research/euclidean-tensor-geometry/theoretical-cryptography/FactorAsymmetricRegularEcho.md).
Both use six triple layers, with full H between them and an actual output
Z on wire 6 after a final H on that wire. The asymmetric input has bit 9 set
before the initial H (equivalently Z on wire 9 after it). At the signed
echo boundary, if \(N\) path variables with \(h\) Hadamards reduce to
\(k\) Gaussian residual variables with exact average prefactor \(2^e\),
the actual measured bias is \(2^{N-h/2+e}\mathbb E(-1)^f\).
No arbitrary postselection rescaling replaces the physical exponent.

The frozen checker rederives both residuals and the following counts. All
orders and role sets are replayed without a solver. The signed and unsigned
counts use the same hard constraints, with only the residual sign omitted
in the latter. The width is measured on the factorized primal graph and
tie-broken by (fill edges, remaining degree, variable index).

| quantity | regular 9 | asymmetric 12 |
|---|---:|---:|
| Gaussian residual variables \(k\) | 69 | 86 |
| physical exponent \(\gamma=N-h/2+e\) | 30 | 37 |
| role variables / non-role variables | 24 / 45 | 30 / 56 |
| phase monomials hitting a role / remaining quadratics | 69 / 18 | 87 / 23 |
| distinct nonconstant monomials in the \(Q_i\) | 53 | 73 |
| coefficient-matrix rank / nullity on those monomials | 24 / 29 | 30 / 43 |
| whole-ANF min-fill width, before role grouping | 11 | 14 |
| signed grouped width / unsigned width in same order | 11 / 10 | 15 / 14 |
| signed / unsigned integer count | 13236 / 2119602 | 137700 / 62844528 |
| measured bias \(2^{\gamma-|X|}\) times signed count | \(3309/8192\) | \(34425/131072\) |
| same scaled count with signs ignored | \(1059801/16384\) | \(3927783/32768\) |
| valid successive triangular pivots | 23 | 29 |
| final free variables / final exponent | 22 / 7 | 27 / 8 |
| final ANF terms of phase / sole constraint | 463 / 497 | 486 / 1776 |

In the fixed residual coordinates, no selector can leave \(R\) empty.
Every degree-two monomial must then select exactly one of its endpoints.
The checker constructs the quadratic graphs, verifies they are bipartite,
and tries the two orientations of each connected component (including
isolated vertices). The 7 and 10 component cases both have zero choices
satisfying all the linear and cubic monomials as well. This is a
coordinate-specific observation, not a statement about all affine bases.
The supplied selectors hit every cubic, but intentionally leave the listed
quadratics in \(R\). Their grouped monomial read is 3. The convenient
positive reduction in which an auxiliary linear system on monomial values
is expanded over its affine solution space would enumerate \(2^{29}\) or
\(2^{43}\) distinct monomial labels here; moreover the omitted signs cannot be
controlled just by discarding the unsigned mass. The actual sums keep them.

The factor contraction does not improve the ordinary min-fill width on these
instances. Its purpose is to validate exact grouping and cancellation at
the physical output rather than claim a speed comparison. The independent
second computation follows the indicated pivots, then forms truth tables
of the final ANFs by bit-parallel subset XOR transform. It uses only 22 or
27 free variables, and agrees on **both** signed and unsigned integer
counts. This second path is deliberately exponential and used only for
finite exact validation, not as an efficiency theorem. The checker also
exhausts 180 small systems to test character integration, exact signed
buckets and legal pivot substitution against direct evaluation.

Prior work: the circuit-to-cubic-gap correspondence is due to
[Montanaro](https://arxiv.org/abs/1607.08473). The exact signed aggregation is
an application of classical variable/bucket elimination (cf.
[Dechter](https://doi.org/10.1016/S0004-3702(99)00059-4)); the root-of-unity
and unique-bit identities are elementary, not priority claims. The
bounded-occurrence positive alternative is related to the
[Liu–Lu monotone CNF FPTAS](https://arxiv.org/abs/1311.3728), which does not
itself handle these two signed residuals.

## Replay

From this directory in the full research checkout:
\[
 \texttt{python3 verify\_factor\_signed\_role\_contraction.py}
\]
Use ordinary Python (not -O). No third-party dependencies; older fixture
and Gaussian checker files in this directory are imported. The largest
independent exact table has \(2^{27}\) bits per polynomial.
