# Exact signed cubic aggregation at the physical scale of both echoes

The two fixed H/CCZ echo signals from [symbolic echo repartition](FactorSymbolicEchoRepartition.md) are now represented **exactly** as signed linear combinations of normalized Boolean **cubic** averages. After collecting identical phases, the nine-wire signal has 1,705 nonconstant cubic terms of total absolute coefficient weight \(31323/2048\), and the twelve-wire signal has 26,784 of weight \(13159405/131072\). These are about 15.29 and 100.40, not the starting exponential physical multipliers. A separate exact constant is retained. When stopping the twelve-wire compiler one round earlier, the unresolved contribution to the **actual physical signed observable** is bounded by \(21/16384\). It is not a claim about approximating the original path sign on every path.

The construction pays for high-degree removals by explicit signed restrictions and additional Gaussian cancellations instead of dropping them under a raw Hamming bound. It does not give a polynomial-size or polynomial-weight compiler for arbitrary BQP.

## 1. A signed telescope on affine activation cells

For any normalized chart with Boolean phase \(P\) and signed coefficient \(w\), suppose a collection of monomials is to be removed. For a group of written monomials of degree \(h>D\), choose a common support \(M\) of size \(h-1\) and let \(L\) be the XOR of the distinct remaining variables. The Boolean polynomial of that group is exactly
\[
                         H(z)=\left(\prod_{i\in M}z_i\right)L(z).
\]
The remaining individual variables are outside \(M\), and \(L\) is a nonzero linear form. Consequently \(H=1\) is the affine cell where all bits in \(M\) are one and \(L=1\), of exact uniform mass \(2^{-h}\). Single monomials are the special case with one variable in \(L\). Grouping can reduce the activation mass: after the common support is set, one parity equation replaces the union bound over several individual activations.

Let \(Q=P+H\) be the phase after removing this group. Then the physical signed identity is
\[
      w\mathbb E(-1)^P
        =w\mathbb E(-1)^Q-2w\,2^{-h}\mathbb E_{H=1}(-1)^Q .
 \tag{1}
\]
The second term is not assumed zero or assigned a random sign. Parametrize the activation cell by solving one variable of \(L\), and take it from the data group if one occurs there, so the remaining conditional data degree stays at most two. If \(L\) is purely public, solve a public variable. The old \(w\) includes all previous affine volumes and physical factors, so (1) must charge precisely \(2^{-h}\) and the displayed minus sign. No conditional renormalization of the original circuit is used.

Apply (1) in descending degree order to the current phase, greedily grouping by shared supports inside each degree. The base term after all removals has degree at most \(D\). Each correction is a signed average of a smaller phase conditioned on its own activation cell. Run the **exact** constant-pivot and radical reductions in that actual cell. An identically zero radical chart contributes nothing; a paid pivot adds \(2^{-1}\); a remaining joint quadratic can be evaluated as an exact scalar. A nonquadratic correction of degree at most \(D\) joins the emitted list. Corrections still above \(D\) remain on the unresolved list and can be treated by the same procedure. Every unresolved child has fewer variables by at least \(h\), not just a smaller predicted coefficient.

In the replay, normalize each phase by removing unused bits (these have uniform average one), moving its constant bit into the sign of its coefficient, and combining identical explicit phase objects at their actual signed weights. This exact collection can happen both on emitted low-degree terms and on unresolved terms. It does not treat phases with similar Hamming support as the same. For any interruption of the computation, the sum of the **absolute coefficients of the remaining unresolved signed averages** bounds the error in the actual physical observable if those averages are dropped. This error bound already incorporates signs, zero charts, and paid activated-cell pivots. It is different from a Hamming approximation of the original path polynomial.

## 2. A sufficient polynomial-time weighted branching certificate

The finite recursion terminates but is not necessarily polynomial. One useful sufficient condition for scalable physical approximation is as follows. Fix the output degree \(D\), a constant \(0<\theta<1\), and suppose:

- The starting normalized chart list has \(M_\theta=\sum_j |w_j|^\theta\) bounded by a polynomial.
- Written phase sizes, the number of group corrections per expanded phase, and all the exact local operations above are polynomial in the original input size.
- For every expanded phase, if \(r_i\) are the exact factors of the **still high-degree** nonzero children relative to the absolute parent coefficient, then \(\sum_i r_i^\theta\le\alpha\) for some fixed \(\alpha<1\).

Under these explicit conditions, prune a remaining high-degree term whenever its absolute coefficient is below a threshold \(\tau\). The sum of the \(\theta\)th powers over all generated high-degree nodes is at most \(M_\theta/(1-\alpha)\), by summing the geometric bound on the successive levels. Coefficient collection does not increase this sum, since \(x^\theta\) is subadditive on nonnegative numbers and cancellations only reduce magnitudes. Thus at most \(\tau^{-\theta}M_\theta/(1-\alpha)\) nodes need expansion, and the total physically unresolved coefficient pruned is at most
\[
       \tau^{1-\theta} M_\theta/(1-\alpha).
\]
Picking inverse-polynomial \(\tau\) gives inverse-polynomial physical precision in polynomial time under the hypotheses. Low-degree base and correction weights also remain polynomial in total: there are polynomially many processed nodes and polynomially many emitted terms per node, their local coefficient factors have magnitude at most one, and each parent magnitude is bounded by the starting moment budget. If weights are collected, the moment bound controls the resulting parents as well.

For any emitted low-degree list, a deterministic [fixed-degree generator](https://eccc.weizmann.ac.il/report/2007/132/download/) estimates each normalized phase mean to the requested output tolerance divided by the actual coefficient envelope. Add the exact scalar contributions and the propagated unresolved error. This is one **verifiable sufficient criterion**, not a claimed uniform contractivity law. The fixed echo results below use their complete finite ledgers, not an unverified asymptotic bound of this kind.

## 3. Complete cubic ledgers of the two actual echoes

The input is all the paid charts from [the preceding exact repartition](FactorSymbolicEchoRepartition.md). Apply the telescope at \(D=3\), merging phases before and after each level. The two physical expressions have the form
\[
                         C+\sum_j w_j\,\mathbb E(-1)^{P_j},
              \quad \deg P_j=3 ,
\]
with the following exact statistics.

| Echo | Cubic forms after collection | \(\sum_j |w_j|\) | Exact constant \(C\) | Exact sum of cubic contributions | Physical total |
|---|---:|---:|---:|---:|---:|
| 9 wires | 1,705 | \(31323/2048\) | \(151/2048\) | \(2705/8192\) | \(3309/8192\) |
| 12 wires | 26,784 | \(13159405/131072\) | \(-181/524288\) | \(137881/524288\) | \(34425/131072\) |

The unresolved coefficient masses after successive telescope levels are \(1919/4096,0\) for the nine-wire case and \(594035/32768,\ 45349/65536,\ 21/16384,\ 0\) for the twelve-wire case. These are exact dyadic upper bounds on the omitted scalar after each level, not measured estimates of the true error. The signs and exact constants include the corrections already retained at that level. In particular the third twelve-wire level alone gives a cubic-only expression at physical error less than \(0.0013\).

For comparison, merely deleting the higher-degree terms of the previous paid charts and union-bounding their pointwise activation gives error bounds greater than 6 and 58, respectively. The improvement comes from retaining signed corrections and paying actual additional reductions, not just quoting constant-error estimates of the undecomposed cubic phase. The new weighted mixture is at a usable physical scale for a bounded-degree generator under the stated exact anchors. This is a scalar decomposition, not a claim that a single phase is pointwise close to the original sign.

The verifier independently performs exact final expectation checks of all emitted terms using \(4,846\) and \(146,202\) terminal Gaussian summands, compared with \(13,133\) and \(395,057\) under the previous exact repartition. These counts describe specified exact replays, not overall running-time estimates or a speed claim over direct simulation at these small widths.

## Replay and scope

Run `python3 verify_factor_physical_signed_cubic_telescope.py` in normal mode; `--quick` skips twelve wires. The checker verifies 100 direct signed small truth-table sums, keeps the unresolved terms for independent comparisons, reconstructs both branch ledgers, and exactly recomputes the displayed cubic mixture totals. The telescope is elementary algebra, but keeping the actual activation scales, signed correction lists, and coefficient envelope is essential. No bound on the number or weight of such phases for arbitrary BQP input circuits is known from this calculation.
