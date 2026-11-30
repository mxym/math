# Co-moving readout sectors with certified approximate Gram data

This is a sufficient-condition construction for repeated deterministic compression toward a **specified binary measurement**. It differs from replacing approximate block probabilities by an uncontrolled sum or from assuming a whole-state fidelity. It does not assert that arbitrary circuits have short suitable frames or efficiently computable entries. For background on using stabilizer sums in measurement simulation see [Bravyi–Gosset–Liu](https://arxiv.org/abs/2112.08499); their sampling algorithm is not the interval certificate below.

## 1. Transport the sector symbolically

At time j, let P_{+,j} and P_{-,j}=I−P_{+,j} be the effects of the two final measurement projectors conjugated by the **true** suffix unitaries. They are orthogonal projectors. If V_j is the exact intervening block then

    V_j P_{σ,j−1} = P_{σ,j} V_j.

Represent an approximate branch state as P_{σ,j} v_{σ,j}, storing just the explicit, possibly sparse generator v. It is not necessary to form its exponentially large projected vector or propagate the two projectors as explicit operators. Initially both generators equal the normalized input. Exact propagation of a generator across a block advances the associated sector exactly by the covariance identity.

To compress w=V_j v_{σ,j−1}, choose a short test frame Q=(q_1,...,q_k), and replace its sector image by P Qc, where P=P_{σ,j}. The normal matrix and the right side are

    B = Q† P Q,      b = Q† P w .

If v is a sum of explicit real affine-quadratic packets, these are ordinary Gram entries plus selected signed backward-observable entries, not a requirement to expand P as a Pauli list. In particular, compute only entries for the chosen frame and the q-to-source right side; the source-to-source matrix is not needed. With exact data, any solution Bc=b is a true orthogonal projection into the span of the projected frame, even if its Gram is singular.

## 2. Robust lower certificates rather than approximate projection assumptions

More generally give approximate entries Bhat and bhat with known absolute enclosures (η_ij) and (θ_i). Use any candidate c; in particular one may solve a small regularized normal system instead of trying to invert an ill-conditioned exact Gram. The exact identity is

    ||Pw||² − ||PQc||²
      = ||P(w−Qc)||² + 2 Re c† (b−Bc).

Therefore a certified lower bound on the true lost sector mass is

    d = 2 Re c† (bhat−Bhat c)
        − 2 sum_i |c_i| θ_i
        − 2 sum_ij |c_i c_j| η_ij .                             (1)

A negative d is allowed. The method does not silently assume that an approximate update is contractive. For Hermitian Bhat, choosing shift μ greater than the largest row sum of symmetric entry error bounds makes Bhat+μI positive definite since B is PSD. With (Bhat+μI)c=bhat the first term in (1) is exactly 2μ||c||². This handles redundant test columns and can use coarsely enclosed moments; coefficient growth still matters in (1). The estimate is an elementary certified Galerkin residual bound, not a claim that regularization discovers good frames.

Add (1) across all steps separately for each outcome. The transported true-projector identity relates the previous stored sector norm to the pre-update norm, so a telescoping sum gives

    L_σ = max(0, ||P_{σ,final} v_{σ,final}||² + sum_j d_{σ,j}) <= p_σ ,

where p_σ are the two true outcome probabilities. If the terminal sector norm is only enclosed, use its lower endpoint. No step needs the exact original outcome or the exact source sector norm in order to certify its lower increment. As p_++p_-=1, the physical bias has midpoint L_+−L_- and radius 1−L_+−L_-. In a promised binary decision, either lower bound greater than 1/2 already certifies that side. These are deterministic bounds and allow arbitrarily many specified cuts, provided their losses and bit work remain small. If the frames grow, the signed moments are not efficiently available, or the lower sum falls far below one, there is no efficient five-percent certificate.

## 3. Checks, including negative stress

The checker computes exact true work data on 90 small real-circuit fixtures, then gives rounded entries and their known enclosures to the projection update. It checks 626 rounded sector updates, including 122 redundant-column tests. In 45 fixtures a useful generator was deliberately supplied as a candidate, yielding the target radius; those fixtures check robustness and do not demonstrate discovery.

A separate physical echo fixture stresses the co-moving formula with many cuts and a nontrivial binary probability. Use target t, two flag bits c_1,c_2, and m disjoint data pairs, all initially plus. The prefix applies the shared-target CCZ product D and the flag CCZ(t,c_1,c_2). The suffix reverses the m commuting CCZs of D and measures X_t. At every suffix cut the backward effect is X_t times the remaining pair CZs. Decompose the flag cube into c_1=0, (c_1,c_2)=(1,0), and (c_1,c_2)=(1,1), of weights 1/2, 1/4, 1/4. The first two are in the true positive sector and the last in the negative sector. The three t=0 packet generators suffice symbolically: the transported projector supplies the corresponding t=1 packet and its current pair phase. The raw generators are unchanged by each suffix CCZ because t=0.

For a flag weight w, either projected t=0 generator has squared norm w/4, and twice that generator represents the appropriate full sector component. The checker uses these explicit six-dimensional invariant-frame data and perturbations enclosed by the declared rational error. This is not a full 2^(2m+3)-state simulation. The exact probabilities are (3/4,1/4) and exact bias 1/2. The rounded run with m=100 has physical width 203 and 101 frame updates: two stored generators in the positive grade, one in the negative, bias radius <0.000039110. The circuit has simple echo cancellations; this regression checks physical scaling and covariance at many cuts, not quantum hardness.

Ordinary greedy choices for the repeated-matching stress family give a different outcome. Even with **exact** selected moment matrices the old small-cap test retains too little total sector mass:

| n/D | Cap per grade | Peak source per grade | Cuts | Certified radius (rounded) | Result at epsilon=.05 |
|--:|--:|--:|--:|--:|--:|
| 9/4 | 64 | 99 | 4 | .17439836 | refuses |
| 9/6 | 96 | 164 | 10 | .39217977 | refuses |

These use the separate exact-moment streaming policy in the checker; the measured prototype was slower than direct tiny state vectors (roughly 6 and 63 seconds in one run). Shrinking the numerical entry error would not fix those two specific frame choices. The ordinary signed cross and interval methods achieve stronger certificates on those cases; no blanket improvement is asserted.

## Replay

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_co_moving_readout_sectors.py

Run ordinary Python. Add --stress to re-run the two exact-sector negative cases. The gap in a positive solution to P=BQP is still a uniform way to find/interpret short output-relevant frames or to contract the required signed moments for arbitrary circuits. This note supplies a verified composition rule for bounded errors, not that missing structural theorem.
