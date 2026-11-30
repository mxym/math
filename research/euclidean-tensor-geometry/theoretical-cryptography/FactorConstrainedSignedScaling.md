# Constrained signed approximation at fixed physical error

This pilot tests the [signed activation telescope](FactorPhysicalSignedCubicTelescope.md)
at the same **physical** error budget \(0.05\) across four widths.
It adds exact activation corrections for Boolean validity constraints.
The experiment succeeds as an error certificate, not as a speedup
or an asymptotic simulation theorem.

[Measured scaling plot](factor-constrained-signed-scaling.svg) ·
[Exact counts, errors and timings](factor-constrained-signed-scaling.csv)

## 1. Pay the scale using isotropic equations

The physical real phase is \(\Gamma\mathbb E(-1)^F\) with all path
variables initially independent fair bits. Choose an isotropic coordinate
set \(s\), meaning every ANF monomial contains at most one coordinate
of \(s\). Then \(F(v,s)=P(v)+\sum_j s_j Q_j(v)\) and averaging \(s\) is
**exact**:
\[
       \Gamma\,\mathbb E_v\left[(-1)^{P(v)}
                            \prod_j 1_{Q_j(v)=0}\right].
\]
The equations are initially quadratic for a cubic phase. If a row is
\(x_i+R(v_{\ne i})=0\), solve it, substitute everywhere, and pay the
factor \(1/2\). This is even valid when the right side is nonlinear
and later equations increase in degree. The earlier
[signed role contraction](FactorSignedRoleContraction.md) used the
same logic with hand-fixed pivot lists. Here a deterministic greedy
coordinate selection with 24 fixed seeded starts and a rule favoring
small symbolic term growth is applied at every width. No independent
reference answer enters the choice.

If the remaining phase and checks split into connected components
of their factor graph, the normalized constrained mean is a product
of the component means. Each ANF phase monomial gives a sign factor;
each entire validity row gives a zero/one factor. In the split
version we solve small components and pure quadratic components
exactly, absorb their true signed means into the outer weight, and
merge equal remaining products. Losing constraints or dropping
their signs is not part of the algorithm.

## 2. Constraints can telescope without expanding all multipliers

Write \(H=\prod_{j\in M} x_j\,L(x)\), where \(L\) is one nonzero
linear form on coordinates disjoint from \(M\). It is the indicator
of an affine activation cell of codimension \(h=|M|+1\) and probability
\(2^{-h}\). A group of leading ANF monomials that share \(M\) can
be removed together.

The phase identity is the earlier signed one:
\[
             (-1)^P-(-1)^{P+H}=-2\,1_{H=1}(-1)^{P+H}.
\]
The new constrained ledger uses the identity
\[
          1_{Q=0}-1_{Q+H=0}
                    =-1_{H=1}(-1)^{Q+H}.
\]
Thus a contribution of physical weight \(w\) is split into the
main contribution with \(Q\) replaced by \(Q+H\), and one
correction. The correction is on the affine activation cell,
does not carry this particular validity row, and has the extra
sign \(Q+H\) and weight \(-w2^{-h}\). All the other validity rows
are retained. For a phase correction use \(-2w2^{-h}\). The
affine equation solve and the triangular pivots on each correction
pay their true volume, after which exact identical signed charts
are coalesced. This avoids expanding all validity rows into
a sum over their full multiplier cube.

On the retained terms, the evaluator is exact: bit-parallel
truth tables, exact quadratic Gauss sums where available, and an
optional connected-component product. Any removed chart of
physical weight \(w\) contributes at most \(|w|\) to error,
since its constrained normalized mean lies in \([-1,1]\).
The implemented omission rule orders candidates by certified
absolute weight per predicted work (the corresponding truth-table
size, or the component size sum), and admits omissions only
while their total absolute weight is at most \(1/20\). This is
a certificate for the already normalized observable, not a
\(0.05\) raw-bias estimate amplified afterwards. No bound is
claimed on how many useful activations have to be generated.

## 3. Controlled four-width pilot

For widths \(6,9,12,15\), choose three disjoint-triple layers by
the fixed generator in the checker using seed \(2026113000+w\).
For width at least nine the generator rejects repeated triple
pairs across matchings. At width six that pair condition is
impossible, so instead use three distinct triple matchings.
In all cases run the three layers twice, with full Hadamards
between them, the same preparation rule, and the same style of
single-output echo measurement on wire \(\lfloor w/2\rfloor\).
There is no extra source phase. The forward arm has six CCZ
layers; the return arm is its inverse. This is a fixed test
protocol, not a claim about typical circuits at these sizes.

For every width use the same preliminary radical solve,
greedy isotropic method, triangle rule, and degree-three
activation target for the main normalized chart before further
triangular substitutions. The correction terms are on smaller affine cells and may have
higher degree; they are not declared cubic. Independent exact
state-vector evolution of the original gate sequence checks
the estimates and is **not** used to select the omissions.

| Width | Raw path bits after first radical solve | After isotropic/triangular solve | Coalesced terms | Retained / omitted | Max retained width | Approximation time (s) |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 48 | 16 | 50 | 50 / 0 | 16 | 0.062 |
| 9 | 69 | 22 | 350 | 326 / 24 | 21 | 0.633 |
| 12 | 80 | 25 | 1,290 | 1,177 / 113 | 25 | 8.22 |
| 15 | 91 | 27 | 2,860 | 2,515 / 345 | 26 | 45.95 |

The remaining physical exponents before the telescope are
\(6,7,7,7\). Times are a single observed Python run on one
executor and include preparation, compilation and retained-term
evaluation, not the independent state-vector referee.

| Width | Exact physical bias | Estimate | Actual error | Certified upper bound |
|---:|---:|---:|---:|---:|
| 6 | \(25/512\) | \(25/512\) | \(0\) | \(0\) |
| 9 | \(3309/8192\) | \(3331/8192\) | \(11/4096\) | \(51/1024\) |
| 12 | \(16259/65536\) | \(32553/131072\) | \(35/131072\) | \(6543/131072\) |
| 15 | \(6509/32768\) | \(104135/524288\) | \(9/524288\) | \(26213/524288\) |

Every certified bound is at most \(1/20\). The 15-wire estimate's
actual accumulated signed error is much smaller than the sum
of absolute weights. That fact is measured independently; it
is not used as a guarantee for other inputs. The aggregate
truth-position upper counts in the retained-term evaluation are
146,176; 11,229,364; 197,334,592; and 467,062,873. These count
the assignments represented by bit-parallel tables, not
individual Python loop iterations. The largest chart is still
large. The exact 15-wire state-vector referee took about
0.31 seconds on the same run. This approximate pipeline is
**slower** than it on these tests. Four observed sizes do
not distinguish a polynomial law from a slow exponential law.

**Connected components.** After exact small-component integration
and coalescing, the retained products are 48, 306, 1,163 and
2,483. The corresponding physical error bounds are
\(0,11/256,51/1024,409/8192\). The largest retained component
widths are still 16,21,25,26. In these instances this pays
some local factors but does not solve the largest-width bottleneck.

**Separate original fixtures.** The earlier two hand-charted
examples do not share the standardized preparation. At
\(0.05\) their first acceptable rounds remain 2 and 3.
They retain 1,705 and 26,778 cubic mean terms, respectively.
The old twelve-wire residual at round 3 is \(21/16384\)
(\(\approx0.00128174\)), with 14 unresolved terms omitted under
the budget. The exact retained estimate is \(68879/262144\),
with error \(29/262144\) against its old independent exact
bias. This is not the new twelve-wire row above.

## 4. Replay and open issue

Run `python3 verify_factor_constrained_signed_scaling.py` in
the research directory. It checks 96 constrained signed identities,
80 factorization cases, all exact dyadic bounds and all four
independent true biases. Use `--quick` for widths six and nine,
and `--named` to additionally replay the earlier named pair.
Timings are observations and are not asserted equal.

The routes now use exact nonlinear triangular pivots plus a
signed budget, rather than require a disjoint exact quadratic
partition. The unresolved challenge is a deterministic method
that **both** pays physical normalization and keeps the final
nonlocal components or contractions polynomial for arbitrary
BQP circuits. Neither the finite benchmark nor its small signed
errors establish that method.
