# Physical-error streaming with a signed observable correction

The purpose is to test time-directed compression at arbitrary **specified** cuts, without multiplying local errors by the unsigned mass of a full cubic path sum. The error target below is on the actual output Pauli expectation; acceptance probability has half that error. The implementation is a restricted, deterministic experiment for real circuits, not a general polynomial-time simulation.

Low-rank stabilizer decompositions and efficient Gaussian methods are established tools, e.g. [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125) and [Bravyi et al.](https://quantum-journal.org/papers/q-2019-09-02-181/). No novelty is claimed for normalization, quadratic polarization, stabilizer propagation, or Gauss sums individually. The combination here tests a readout-specific a posteriori bound, rather than claiming that the compressed state is close enough for other measurements or strong sampling.

## 1. Exact hybrid identity

Fix a circuit, a Hermitian final observable A with operator norm at most 1, and any sequence of approximations to prefix states. At cut j let ψ_j be the state propagated from the previous stored prefix using the true intervening gates, let φ_j be the new stored state, and put ρ_j=ψ_j−φ_j. Let O_j=U_suffix† A U_suffix for the **true** remaining circuit, not the future approximations. With all states kept in their original physical scale, the local contribution in the hybrid telescope is exactly

    〈ψ_j,O_jψ_j〉 − 〈φ_j,O_jφ_j〉
      = 2 Re〈ρ_j,O_jφ_j〉 + 〈ρ_j,O_jρ_j〉
      = Re〈ρ_j,O_j(ψ_j+φ_j)〉.

Indeed the first hybrid uses no approximations; hybrid j uses the first j replacements, but propagates the exact suffix. Thus consecutive hybrids differ only at one cut. Add the chosen corrections to the measured expectation of the final stored state. At a cut where only the cross correction is computed, the omitted expectation has absolute value at most p_j=||ρ_j||². At cuts where the last expression is evaluated in full there is no omitted term. An absolute evaluation error h_j on a whole chosen correction adds h_j. Therefore the global, deterministic bias error is at most

    sum_(cross-only cuts) p_j + sum_j h_j.

The construction allows an arbitrary number of cuts without requiring a triangle inequality in state distance. Orthogonal projection is not needed for the identity; it is used to find cheaper, contractive replacements and compute p_j. If only an approximate action u_j is available, a rigorous norm certificate ||u_j−O_jφ_j||≤δ_j certifies cross-correction error at most 2 √p_j δ_j, independent of the number of terms of O_j. The experiments below instead compute the corrections exactly or return no answer. There is no environment in which the norm certificate itself is assumed valid without a check.

## 2. Exact Gram evaluation and refusable choice rule

An unnormalized real packet is the function

    1_(M x = b) (-1)^q(x)

with binary affine constraints and a real quadratic phase. A packet is stored in canonical form using its free coordinates. Keep the factor 2^(-h/2) from h actual Hadamards separate from the rational coefficients. A physical Z or CCZ acts by multiplying by its sign; the latter adds at most one new packet. Time steps containing H are handled by exact partial Fourier transform, which still yields a single packet times an integer under that convention. A pairwise overlap is a signed Gaussian count on the affine intersection.

At cap K, select up to K packets already present in the enlarged source, by a deterministic greedy Gram pivot. If Π is the corresponding orthogonal projector, solve its Gram system exactly, rather than trusting a floating residual. One step of the fraction-free elimination updates an augmented Gram entry B_ij to (s B_ij−B_iv B_vj)/D for the selected diagonal pivot s and preceding pivot D. The corresponding squared residual numerator update is (s q−r_v²)/D; these are Schur complements in fraction-free form, and the divisibilities and nonnegativity are checked. The projected weights and p_j are exact. Since the retained packet keys form a subset of source keys, ψ+φ uses at most the source dictionary size; the full signed correction does not double this size.

For checks with sparse backward Pauli expansions, translation and a linear character change only the affine right side and the packet's stored *linear* phase. Cache the quadratic Gaussian plan for each pair of affine supports and pairwise homogeneous quadratic difference. With variables a,b in a pivot term, summing them leaves the factor (A+u)(B+v), where A,B are fixed neighbor forms and u,v are two incident character bits. The resulting quadratic part is independent of the character, so a plan of binary updates evaluates every character query exactly. Reuse this factorization rather than enumerating basis amplitudes. The checker has an independent dense verification only on its small replay examples; that reference is excluded from the measured estimator and its proof.

In a run where the live packet cap and all peak expanded Pauli counts used by the code are polynomial in circuit size, exact arithmetic adds a polynomial bit factor: Gram entries have O(n+1) bits and each projection can increase its common denominator by at most one integer Gram determinant of bit size O(K(n+log(K+1))). The denominators therefore have additive logarithmic growth over cuts; the explicit H/Pauli dyadic scaling also has polynomial bit length. This is a sufficient condition for this run, not a proof that greedy projection meets the final error target on all instances. Pauli support can be exponentially large and a budget failure proves nothing about another basis or projection schedule.

## 3. Physical comparisons

The target is the same as in the [depth profile](FactorSignedDepthProfile.md). First take the source at the first point where more than 24 packets occur, choose a prefix projection at squared loss at most .04, and compute the retained readout plus its cross through the exact suffix. This is a **single-cut** certificate, not a gate-to-gate compression. Elapsed counts exclude the independent reference and include prefix processing, projection, cross and retained term. The Gaussian fast path produced these results in ordinary Python; times are representative and vary with load.

| n/D | Source→retained | Final Pauli support | Bias certificate | Observed difference | Approx. seconds |
|--:|--:|--:|--:|--:|--:|
| 9/4 | 29→23 | 10 | .03597543 | .00163175 | .06 |
| 9/5 | 29→23 | 188 | .03597543 | .00137456 | .23 |
| 9/6 | 29→23 | 3,202 | .03597543 | .00219884 | 1.5 |
| 9/7 | 29→23 | 22,248 | .03597543 | .00122173 | 10.3 |
| 12/3 | 26→18 | 10 | .03663636 | .00379181 | .07 |
| 12/4 | 26→18 | 25 | .03663636 | .00546647 | .06 |
| 12/5 | 26→18 | 1,512 | .03663636 | .00000573 | .73 |

The support column lists the final backward coefficient table, not an upper bound on its unpublished intermediate sizes. A faster Gaussian query does not make that table uniformly small.

Then run streaming with one fixed policy: whenever cap is exceeded, take the greedy K-packet projection (or stop when residual becomes zero); if the true backward observable has at most 20 terms, evaluate the **whole** local signed correction. Otherwise use the cross-only correction and charge p_j, requiring cumulative p_j<=.05. A separate 5,000-entry backward expansion cap can refuse before this choice. No reference is queried for the policy.

| n/D | Packet cap | Peak source | Cuts | Cross only / full / zero | Bias certificate | Observed difference | Stream s / exact state s |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 9/4 | 48 | 89 | 5 | 0 / 4 / 1 | 0 | 0 | 1.82 / .0017 |
| 9/4 | 64 | 99 | 4 | 0 / 4 / 0 | 0 | 0 | 3.31 / .0021 |
| 9/5 | 96 | 169 | 7 | 0 / 6 / 1 | 0 | 0 | 23.71 / .0023 |
| 9/6 | 96 | 149 | 3 attempted | failed budget | no result | – | 6.99 / – |
| 9/6 | 128 | 206 | 9 | 2 / 6 / 1 | .01918362 | .00039488 | 76.90 / .0028 |

The six-layer cap-128 run includes nonzero local losses above .05 on multiple cuts. They did not understate the total guarantee: those losses were paid through exact signed correction because the effect was small; only the two cross-only cuts consumed the error budget. This is a constructive example of the distinction between large state loss and certified one-observable error. It is vastly slower than a direct small state vector in this regime. The cap-96 failure occurs at the sum of two cross-only squared defects, not at any claim of inherent quantum hardness.

Projection/Gram work took roughly 52.7 s of the reported 76.9 s on the long row and observable work roughly 22.7 s. The initial single-cut table also isolates a different bottleneck: the Pauli suffix grows from 10 to more than 20,000 terms independently of projection loss. A direct next test is to compute the restricted observable action without expanding all its Pauli coefficients, and compare both the successful cuts and the rejected row. Neither a polynomial live-packet bound nor a polynomial suffix-action construction was proved for arbitrary BQP.

## Replay

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_observable_residual_stream.py --long

Use normal Python, not -O. The verifier independently checks 1,795 small gate evolutions, 933 each Pauli action and Gram pair, 360 projections, and 511 compiled-character comparisons. After those tests it checks the exact cut corrections with independently propagated dense small vectors and then the listed streaming runs. The --quick mode keeps the unit checks and one cut. Running without --long omits the two expensive successful streams.
