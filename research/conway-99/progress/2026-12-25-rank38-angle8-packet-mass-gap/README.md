# Whole-rank angle-eight packets of 016s and a rank-38 mixed-mass gap

Zhang, Yongxian

With **no genuine 018 at rank 38**, the total M=B+T of genuine charge-three 337s and unoriented genuine 026s must satisfy **M≥59,674**. This excludes the 120 consecutive integer levels 59,554 through 59,673 above the [previous strict bound](https://github.com/mxym/math/commit/7c825c914596df71b07db86d46995a29513d4cb5). In particular the earlier conditional picture of 176 angle-eight triples at M=59,554 cannot occur. This does not close a whole 018/026 entry or assert that 59,674 is achievable.

## True projection on each physical packet (all ranks)

For the D unoriented neutral 016 lines, let b_j count unordered pairs at absolute ordinary inner product j. The [rank-free physical two-partner theorem](../2026-12-21-norm16-long-sum-and-unit028-marks.md) says that the graph of angle-eight contacts splits into isolated lines and disjoint triangles. Indeed one partner f·g=8 already forces the third f−g, another genuine 016; there cannot be more than two partners at each line. Write s=D−b₈ for the number of isolates, k=b₈/3 for the number of packets, so D=3k+s. In each packet its three real signed fields admit orientations f+g+h=0.

Define w(j)=1 for |j|=2, −1 for |j| in {0,4}, and 0 otherwise. For every oriented external 016 line x,

    w(x·f)+w(x·g)+w(x·h) ≤ 1.

The three scalar products sum to zero. If two have absolute value 2, the other must have absolute value 0 or 4; all three cannot have absolute value 2. Thus two different packets contribute at most three units to the sum of w; one packet and one isolate contribute at most one, as do two distinct isolates. Internal packet pairs all have weight zero. Therefore the following exact physical inequality needs **no rank or marker absence**:

    b₂−b₀−b₄ ≤ 3 binom(k,2)+ks+binom(s,2)
              = (binom(D,2)−D+s²)/3.

No assumption of disjoint graph-vertex supports is made between different 016 packets.

## Four rational prices on the full no-018 branch

Put p=binom(D,2). The established two prices may be retained in their physical form

    M ≥ [2509468874+738(D−520)²+24192s]/42139,
    M ≥ 69038−18D.

A new original-coordinate price, after removing formal equations D=528 and p=139128, gives

    M ≥ [34969038−10796(D−528)+41(p−139128)+672s]/587.

It uses only rows regenerated **without** restricting D, the 020 shell, the 026 shell, B or M. On its own this and the old prices imply M≥59557: for D≤526 the second price is at least 59570; D=527 entails s≥2 and the third bound gives M≥ceil(34959571/587)=59557. For D≥528 the same quadratic with s replaced by zero is increasing and already gives M≥59573 at D=528.

A fourth certificate has 99 nonzero rows. During discovery it used D=528, p=139128, b₈=528 and the inequality b₀−b₂+b₄+46200≥0. **None is kept as a hypothesis.** Release all three signed equality terms; replace the provisional inequality by the rank-free packet inequality just proved. In detail the provisional left side is the real nonnegative left side plus 46200−(p−D+s²)/3. Its positive multiplier is 23/928. Thus the following is unconditional on this no-018 branch:

    M ≥ 1737270/29
        − (10233/638)(D−528) + (707/10208)(p−139128)
        − (931/928)(D−s−528) − (23/2784)(p−D+s²−138600).

The branch-specific physical domain consists of all 514 no-018 field histograms. It is not a domain with extra colors deleted at the previously excluded endpoint. All other used prices are the original rank-38 restrictions documented in the [preceding mixed-inventory chart](https://github.com/mxym/math/commit/2edefcb29d13d26e305beef5d75eb1c225eab7ec).

Minimize the ceiling of the maximum of the four rational right sides over integers D≥0 and 0≤s≤D, s≡D mod 3. By the first price alone D≤400 or D≥650 cannot improve 59674. Exhaustion of the remaining short finite interval gives 59674, first at (D,s)=(521,200). The pair is a minimizer of this relaxed envelope only: **no graph, realizable inventory, or matching upper bound is being claimed**.

## Replay

    python -I verify.py ATLAS_DIRECTORY BASE_PY SCALAR_REPLAY_TAR_GZ PYTHON_FLINT_DIRECTORY

Same immutable atlas, base script and scalar-fan archive as the [preceding independent replay](https://github.com/mxym/math/commit/7c825c914596df71b07db86d46995a29513d4cb5). No solver and no network are used. The checker regenerates 514 no-018 whole histograms, verifies 97,57,98,99 nonzero rational multipliers over all 221 original coordinates, checks both signs of each formal equality, and separately evaluates every finite integer case and the rank-free inner-product lemma.
