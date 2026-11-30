# Implicit signed projector aggregation in a shared oblique product basis

The [charge-seam test](FactorChargeJoin.md) left too many nonzero terms for an explicit label-wise join. Here the aggregation is performed before any Pauli or projector-history expansion. It uses a single common product basis in which the two alternating kinds of rank-one CCZ reflection each have one nonidentity output row per local fibre. This changes the actual propagation rule rather than finding a new ordering of the previous labels.

## Two gate families, one output per signed fibre

In the [alternating Fourier frame](FactorAlternatingFourierFrame.md), the gates before the last readout bank are reflections about $|111\rangle$ (even banks) or $|---\rangle$ (odd banks) on their matching triples. Take the ordered one-wire basis
```
a = |1⟩,   b = |1⟩ − |0⟩,   B = [[0,−1],[1,1]].
```
They are a basis, although not orthogonal. Up to scalar the two local projector ranges are $a^{\otimes3}$ and $b^{\otimes3}$, hence the update on any fibre with spectator coordinates fixed changes only local coordinate 000 or 111, respectively. Write $c_0,\ldots,c_7$ for the eight incoming coefficients, with 0 choosing $a$ and 1 choosing $b$. In the even case $\langle a,a\rangle=\langle a,b\rangle=1$, giving
```
c'_0 = −c_0 − 2 (c_1 + ... + c_7).
```
In the odd case the projector is $(b^{\otimes3})(b^{\otimes3})^T/8$, with overlaps 1 and 2. The update is
```
c'_7 = −c_7 − (c_3+c_5+c_6) − (c_1+c_2+c_4)/2 − c_0/4.
```
All other seven cells are unchanged. In either family all projected branches with the same spectator label land in one ray, so their **signed** scalar contributions sum in that fibre without storing the branches. No near-equality threshold, positivity assumption, or ansatz about the actual state is used. Both formulas are checked against full integer 8-by-8 matrices (multiplying the odd update by four). The initial unnormalized all-plus column has local coefficients $(2,-1)$. The first bank is disjoint, so the tester directly initializes a product of exact eight-entry factors $(6,-4,-4,2,-4,2,2,-1)$. The rest of the algorithm still has $2^n$ coefficients; this is a local sum/write saving, not a less-than-exponential state representation.

For the written even-depth test circuits, the final observable in the alternating frame is $Z_t(I-2|--\rangle\langle--|_{uv})$ on the actual last matched triple. Recover physical amplitudes in the fixed local $(ZX)^{\otimes n}$ frame by the triangular matrix $ZXB=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ on each wire, requiring one addition per pair. This replaces the observable by $-Z_t(I-2|++\rangle\langle++|_{uv})$. Its expectation follows from two physical slice norms and one four-cell sum over $u,v$ for each $t$ value. The initial norm-squared is $2^n$ and its inverse is applied only at the end. View permutations and the final conversion are included when timing the complete computation.

## A physical absolute error bound

Let $u=2^{-53}$ and $\gamma_k=ku/(1-ku)$. The condition number of $B$ in the Euclidean norm is $(3+\sqrt5)/2<8/3$. Treat each stored coefficient tensor as exact until the current local arithmetic step. The changed row's absolute roundoff is bounded by $\gamma_{16}$ times the dot product of absolute input coefficients with the row's absolute weights (at most eight terms, all dyadic). These row weights have Euclidean norm at most 6. There is only one error coordinate per disjoint fibre for that gate, so passing back to the normalized physical state multiplies the **coordinate relative error bound** by at most $\kappa(B^{\otimes n})$. Thus one gate contributes physical relative error at most
$$\eta=6\gamma_{16}(8/3)^n.$$
There is no factor $\kappa(B^{\otimes n})$ per exact gate in the propagation of earlier errors: the exact transformations in the physical picture are unitary. The triangular recoveries can be counted with the same $\eta$ each: one addition in a pair has row norm $\sqrt2$ and uses unit roundoff; in the physical relative bound the unused triangular matrices contribute at most their condition number, with at most one additional factor $\|B^{-1}\|_2<2$. Exact wire permutations introduce no rounding. For $G$ actual reflection updates after the exact first bank and $L=G+n$, let $w=L\eta$. The normalized-state error is at most $\delta=w/(1-w)$ by bounding $(1+\eta)^L$ by $1/(1-w)$.

The exact expectation for the approximate recovered column differs from the true physical bias by at most $\delta(2+\delta)$ since the measured observable has operator norm one. For the terminal reduction, within each readout quartet the two-level addition tree has row error bounded by $2\gamma_2$ times its input norm; its rows have disjoint support and norm 2. A squared norm has absolute rounding at most $\gamma_{2^{n}+1}$ times the corresponding squared norm, even with sequential arithmetic. The two base norms have combined exact weight at most $\|T\|^2$; the two correction norms have combined exact weight at most $4\|T\|^2$ before the factor $1/2$. Bounding the final two subtractions and one scaled subtraction as well gives the conservative replayed total bias bound
$$\delta(2+\delta)+20\gamma_{2^{n+1}+20}(1+\delta)^2.$$
All certificate arithmetic is rational; the checker enforces $w<10^{-4}$. In the stated $n\le18,d\le20$ range overflow is precluded by the bound on the physical norm and $\|B^{-1}\|_2<2$, even allowing all the row weights as partial sums. There are fewer than 120 reflections, each divides an intermediate coefficient by at most four; starting with exact integers, the binary lattice therefore remains far above the normal/subnormal boundary, even after terminal squaring and scaling. Rounding to nearest cannot create lattice points below that scale. The resulting certified bias errors on the original fixtures are below $4.45\cdot10^{-6}$ and $6.55\cdot10^{-5}$. The mathematical update is exact; nonzero errors here are numerical roundoff bounds. None use a final answer.

## End-to-end comparison

Timed tasks include deterministic matching generation, planning and data permutations, the whole forward computation, physical terminal recovery and contraction, and construction of the bias certificate. No known answer enters any timed candidate. Independent exact references check the final answers after timing. The **matched orthogonal control** inherits the older alternating-frame algorithm but gets the same product initialization, contiguous local views (where applicable), and terminal reduction by array views, so an initialization or readout optimization doesn't masquerade as a phase-class benefit. The main grouping follows each supplied bank's triple sequence; no layout optimization search is used. Nine rounds rotate execution order; both elapsed and single-process CPU clocks are reported.

Representative fully paired run, pinned to a single available logical CPU with the BLAS thread count set to one. Milliseconds are medians, including cold matching generation:

| Wires / banks | Historical orthogonal (wall / CPU) | Matched orthogonal (wall / CPU) | Oblique aggregation (wall / CPU) |
|---|---:|---:|---:|
| 15 / 16 | 48.14 / 48.14 | 29.74 / 29.74 | 32.83 / 31.29 |
| 18 / 10 | 95.86 / 95.85 | 203.92 / 157.96 | 84.78 / 84.78 |

The load was variable. For instance the middle five wall values for oblique and the faster orthogonal control were 30.05–157.84 vs 28.95–51.45 ms on 15 wires and 80.31–202.86 vs 89.66–235.22 ms on 18 wires. A separate lower-load interleaved run, comparing the same oblique implementation against the historical control only, gave 22.48 vs 23.95 ms and 72.11 vs 77.25 ms. Neither run supports a robust two-case speedup after taking the matched control and the timing variability into account.

The success test is a median end-to-end advantage of at least 10% over the stronger orthogonal baseline on **both** frozen instances, in addition to the physical accuracy requirement. Timing is bounded evidence for this implementation; in particular fewer output stores per local gate need not yield fewer total reads or less planning and conversion work.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_oblique_projector_aggregation.py --test`. The optional tests independently compare full local integer matrices and 60 exact small-circuit outcomes computed in the original circuit frame with integer Walsh transforms. No claim about arbitrary circuit simulation or P versus BQP follows.
