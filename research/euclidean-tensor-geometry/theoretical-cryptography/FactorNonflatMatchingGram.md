# Sharp one-cut physical ranks on the two frozen nonflat quantum stress circuits

Unlike the [flat moving-chart tests](FactorMovingFourierCharts.md), these are the **original** 15-wire/16-layer and 18-wire/10-layer matching circuits. We study a specified temporal boundary, immediately **after the second CCZ bank**, and all balanced spatial cuts into intact triples of the first matching. The problem is to approximate the **normalized physical state at this boundary** by a normalized state of small Schmidt rank with a bias-error guarantee of 0.05 for arbitrary unit-norm observables after the suffix. We determine the exact minimum rank over those cuts. The resulting reductions are small and do not speed up the tested full computation.

## 1. Reducing a nonflat state to a small signed kernel

From plus input, a CCZ followed by three Hadamards on one triple produces amplitude \(3/4\) on \(000\) and \((-1)^{|x|+1}/4\) on the other words. The first full matching thus gives independent triples with probabilities \(9/16\) and \(1/16\) on each other word. Preserve these actual probabilities; uniform sampling of labels would give a different answer.

For a balanced split of intact first triples, let \(c\) be the number of second-matching gates meeting both sides. For the \(i\)th such gate let \(u_i\) and \(v_i\) be the AND of its local bits on the two sides. The crossing sign is exactly \((-1)^{u\cdot v}\). Let \(p_u,q_v\) be the feature distributions of the two sides, computed from the product of triple laws. Absorb the old amplitude signs and the noncrossing gates into local vectors. Group and normalize columns within each feature class to obtain orthonormal left and right class states. The normalized amplitude matrix in those bases is
\[
 K=P^{1/2} H Q^{1/2},\qquad H_{uv}=(-1)^{u\cdot v},\quad P=\operatorname{diag}(p),\ Q=\operatorname{diag}(q).
\]
The entries \(p,q\) are positive rational numbers: each local feature pattern can be realized because the second bank is a matching and the original triple law has full support. Hence the exact full Schmidt rank of this cut is \(N=2^c\). Local Hadamards immediately after this boundary would not affect that rank.

If an orthogonal projector discards squared norm \(e\), normalizing its retained state gives trace distance \(\sqrt e\) from the original pure state. Thus the absolute error in an arbitrary \(\pm1\) readout bias is at most \(2\sqrt e\), and that in its probability is at most \(\sqrt e\). For this **single** cut give the entire bias budget 0.05: the target is \(e\le 1/1600\). By the Schmidt decomposition the smallest discarded mass at rank \(k\) is the sum of the \(N-k\) smallest eigenvalues of \(K K^T\). This is not a lower bound on errors for one privileged final observable.

## 2. Exact upper certificates with and without representative columns

The normalized left conditional ray for right feature \(v\) has coordinates \(P^{1/2}H_{\bullet v}\). Their rational Gram matrix is \(G=H^T P H\). For a column set \(I\), project to the span of its conditional rays. Its exact discarded mass is
\[
 \sum_v q_v [G_{vv}-G_{vI}G_{II}^{-1}G_{Iv}] .
\]
The checker chooses columns using floating-point prospective gain only as a heuristic; the actual Schur complements, signs and acceptance threshold are verified with exact rational arithmetic.

The 15-wire split with first-triple indices \((0,1)\) on the left has \(N=16\). Keeping the 14 rays with indices \(0,1,4,2,8,5,6,9,10,12,7,3,13,15\) gives discarded mass \(8097/13482496\) and bias allowance \(0.04901251\).

For 18 wires the split with triple indices \((0,2,4)\) on the left has \(N=8\). Removing any single conditional ray and keeping the other seven is not enough, even on the other 8-dimensional orientations tested. In fact the least removal cost using this rule is
\[
 \min_v q_v/(G^{-1})_{vv}
 =N^2\min_v q_v \big/ \sum_u p_u^{-1},
\]
and the exact check gives a value strictly greater than \(1/1600\). This also explains why stopping at greedy column selection would miss the improvement.

Instead discard the single left direction with coefficients
\[
 w=(1024,-1900,-1900,2920,-1900,2920,2920,-4096)
\]
in the conditional-ray basis. A numerical smallest eigenvector was used to suggest those integers; no numerical eigenvalue is trusted. The rational Rayleigh quotient is
\[
 e=\frac{w^TGQGw}{w^TGw}=\frac{10787449}{17308418048}
 <\frac{1}{1600}.
\]
This gives **rank 7** and allowance \(0.04992990\).

## 3. Lower certificates for every allowed cut

For \(\rho=K K^T\), \(HQH^T\succeq N(\min q)I\), hence \(\rho\succeq N(\min q)P\). There is also the transposed version with \(p,q\) exchanged. If \(l=N-k\), this bounds the sum of the smallest \(l\) eigenvalues from below by the maximum of \(N(\min q)\) times the sum of the \(l\) smallest \(p\)'s and its transposed counterpart.

This already rules out rank 6 on **all** balanced 18-wire cuts, and rank 13 on all the \(N=32\) cuts for 15 wires. For each remaining 15-wire \(N=16\) case, count the eigenvalues below \(t=1/3000\) by exact signed elimination on \(HQH^T-tP^{-1}\), which is congruent to \(\rho-tI\). All used pivots are verified nonzero and just one is negative. Each eigenvalue is also at least \(N\min p\min q\); therefore the three smallest have total at least \(2/3000+N\min p\min q\). Every bound is verified as a rational inequality. The least lower bound over the 15-wire rank-13 checks was \(2423/3072000>1/1600\); over the 18-wire rank-6 checks it was \(1/1024>1/1600\).

Together with the upper witnesses, the minimum ranks over balanced first-triple cuts are therefore **14 and 7**, respectively. These are exact minima for the stated class and squared-norm budget, not global minima over all site reorderings, all cuts, all approximation protocols or actual suffix-specific errors. We evaluate 20 oriented candidates at 15 wires and 40 at 18 wires, counting complementary duplicates in the latter.

## 4. Full physical replay and the cost of the certificate

The verifier reconstructs the projected boundary vector using the signed kernel, checks its lost squared norm, normalizes and applies every remaining gate of the original circuit. A same-run independent unprojected state-vector computation is checked against the frozen exact dyadic biases from [the signed bucket control](FactorTiledSignedBuckets.md). Floating-point numbers below describe the independently replayed effects; the upper/lower rank certificates above are exact.

| Wires / layers | Original bias | Projected full-run bias | Observed absolute difference | Planning / baseline / projected replay |
|---|---:|---:|---:|---:|
| 15 / 16 | 0.1124703356 | 0.1130163121 | 0.00054598 | 0.063 / 0.021 / 0.023 s |
| 18 / 10 | 0.1515161174 | 0.1516125384 | 0.00009642 | 0.135 / 0.178 / 0.169 s |

Representative one-thread NumPy timings include balanced-cut feature construction, candidate selection and rational rank checks under “planning”; the known exact bias is used **only after** planning. The projected full-run replay still uses a full vector after the one cut. Including the plan, neither case improves on the unprojected baseline. Spending essentially all of the norm-only budget here also leaves little room for a second cut. The small observed signed changes suggest testing a **suffix-aware** physical certificate, but the observed differences themselves are not such a certificate.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_nonflat_matching_gram.py`.
