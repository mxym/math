# Signed tangent correction on support-normalized buckets

The [support-normalized contraction](FactorSupportNormalizedBuckets.md)
rounds signed bucket messages at the actual physical scale.
A first-order correction permits much coarser signed grids with a
certified **second-order** residual. This is an approximation to the
final scalar, not an exact quadratic partition or a pointwise accuracy
claim for the intermediate messages.

## 1. A signed linear response

Use the earlier bucket forest, in which every intermediate output
is consumed once. Let \(F_j\) be a bucket's sum of products, \(U_j\)
the exact nonnegative envelope, \(X_j\) its exact signed output, and
\(S_j\) the rounded signed output with \(|S_j|\le U_j\). Define the
signed local residual
\[
 e_j=S_j-F_j(S_{\mathrm{child}}).
\]
On exact inputs set \(L_i=0\). Alongside the rounded calculation
form
\[
 L_j=DF_j(S_{\mathrm{child}})[L_{\mathrm{child}}]-e_j.
\]
At the final product of scalar factors take the same derivative
without a residual. Return \(S+L\) at the actual physical
multiplier \(\Gamma 2^{-m}\), where \(m\) is the number of
summed bits. Arithmetic circuit differentiation is classical;
see [Darwiche](https://arxiv.org/abs/1301.3847). This calculation
is a particular signed residual correction compatible with the
nonnegative path envelope. A signed reverse-mode implementation
would give the same scalar correction; the present replay uses
the forward tangent.

Suppose \(|e_j|\le\delta_j U_j\) uniformly. If \(D_j\) sums the
residual ratios in the subtree at \(j\), then
\(|X_j-S_j|\le D_j U_j\). For a product in one bucket,
interpolate between its exact and rounded **child** entries.
The entries along the segment remain bounded by their child
envelopes. Taylor expansion with an integrated second derivative
bounds the nonlinear remainder by the product of the envelopes
times \(\sum_{i<k} D_iD_k\) over distinct children. The linear
term sends the corrected child errors through the same envelope.
At every bucket this gives
\[
 |X_j-S_j-L_j|\le E_j U_j,\qquad
 E_j=\sum_{i\ \mathrm{child}}E_i+\sum_{i<k} D_iD_k.
\]
The local \(e_j\) itself has no quadratic remainder. Thus at the
root
\[
 |B-\widehat B|\le
 |\Gamma|2^{-m}Z
 \sum_{\substack{i<j\\ i,j\ \mathrm{incomparable}}}\delta_i\delta_j
 \le |\Gamma|2^{-m}Z\,(\sum_j\delta_j)^2/2 ,
\]
where \(Z\) is the exact unsigned sum. Each incomparable pair
is charged once at its lowest common ancestor, including the
final product. If all actual residuals lie on one ancestor
chain, the correction is exact in exact arithmetic. The
hypothesis that each output is consumed once matters here.

## 2. Rowwise support makes the certificate sharper

The same proof can be run with **functions** instead of suprema.
Initialize \(U,P,Q\) on source factors with \(P=Q=0\). At a
bucket multiply child triples as degree-two truncations
\[
           U_i+t P_i+t^2Q_i,
\]
sum over the eliminated bit, and add \(|e_j|\) to the first
coefficient \(P_j\). Do not add it to \(Q_j\). There is no
new residual at the final product. The inductive pointwise
inequalities are
\[
             |X_j-S_j|\le P_j,\qquad
             |X_j-S_j-L_j|\le Q_j.
\]
The first is the product telescope. For the second, bound the
linear propagation of the child remainders by the child \(Q_i\)
times the other envelopes, and bound the integrated mixed
derivative by \(P_iP_k\) times the remaining envelopes.
These are exactly the coefficients above. This proves an
output-sensitive second-order certificate
\(|\Gamma|2^{-m}Q_{\rm final}\), without enumerating pairs of
message assignments or requiring that residuals have uniformly
small ratios. It can only improve on the uniform incomparable
bound, by induction.

All three nonnegative coefficients are exact in the replay.
For an ordinary grid \(2^{-b}\) and at most \(d\) child
messages per bucket, every local residual has a common
dyadic denominator dividing \(2^{bd}\). Use denominators
\(2^{bd}\) and \(2^{2bd}\) for \(P,Q\) respectively.
The signed tangent itself is also exact dyadic (not rounded
a second time). These are extra arithmetic and storage lanes;
their cost must be included in any speed comparison.

## 3. Four-width experiment at the same \(0.05\) target

Use the same circuit, factorization and order at each width
as the [preceding bucket pilot](FactorSupportNormalizedBuckets.md).
The uniform coarse grid is chosen *before* seeing residuals:
if \(K\) is the structural count of incomparable bucket pairs,
take the first \(b\) for which
\(|\Gamma|2^{-m} ZK2^{-2b-2}\le0.05\). The row-weighted
variant tries \(b-4,b-2,b\), truncated at zero as needed,
and accepts the first exact rowwise certificate at most
\(0.05\). The failed attempt, if any, is timed. The
reference bias is not used to pick a grid.

| Width / CCZ depth | Scope entries per lane | Largest separator | Baseline / uniform corrected / rowwise grid bits | Rowwise cert. upper | Rowwise actual error |
|---|---:|---:|---:|---:|---:|
| 6 / 6 | 1,855 | 8 | 13 / 7 / 3 | 0.012635 | \(25/8192\) |
| 9 / 6 | 11,663 | 10 | 15 / 9 / 5 | 0.030127 | \(17131/33554432\) |
| 12 / 6 | 215,103 | 15 | 16 / 9 / 7 | 0.003591 | \(833539/137438953472\) |
| 15 / 6 | 378,631 | 16 | 17 / 10 / 6 | 0.021006 | \(938423443/4398046511104\) |

The 12-wire grid at five bits was rejected by the exact
rowwise bound \(30395093/536870912>0.05\). This is a
certificate failure, even though its measured actual error
was small. For the 15-wire uniform ten-bit run, omitting
the tangent gave actual error \(5607733/67108864\)
(\(\approx0.08356\)). Adding it gave
\(362079146661/576460752303423488\)
(\(\approx6.28\cdot10^{-7}\)), with the independent
uniform second-order certificate \(296036795/206158430208\)
(\(\approx0.001436\)). The 15-wire six-bit rowwise bound
is \(369534751193/17592186044416\). All comparisons are
to independently propagated original gates.

In one observed Python run, common factor selection took
about 0.20 / 0.55 / 0.86 / 1.11 seconds; the baseline
solver took 0.005 / 0.018 / 0.285 / 0.378 seconds on top
of it. The uniform corrected solver took 0.009 / 0.048 /
0.557 / 0.961 seconds, and the rowwise corrected solver
took 0.011 / 0.071 / 1.719 / 2.143 seconds, including its
extra passes and rejected grids. Timings are observations,
not machine-independent. At 15 wires the rowwise variant
has 69,942 nonzero exact tangent entries and the same
maximum width. The coarser sign grid therefore **does not**
give a measured end-to-end speedup here. Computing and
carrying the signed response, and in the rowwise variant
the two positive error lanes, remains the cost.

Run `python3 verify_factor_signed_tangent_buckets.py` in
normal Python mode. It checks 283 small systems with exact
truth sums, including incomparable residual examples with
nonzero corrected error, and all four gate circuits.
`--quick` keeps the two smaller gate circuits. The next
question is whether a compact signed response or compact
support survives on harder inputs. The tested certificate
does not show a general \(P=\mathrm{BQP}\) algorithm.
