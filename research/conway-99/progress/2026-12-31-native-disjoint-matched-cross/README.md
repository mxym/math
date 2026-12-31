# Disjoint matched octads have one cross diagram; an intersecting pair stands alone

Zhang, Yongxian

Suppose a station-rank-38 Conway graph has a binary weight-eight dependency on original-native Hoffman 22-sets of matched-clique type. We prove the following necessary restrictions, without any assumption on monitored marker families.

* Two **disjoint** such octads have just one possible cross diagram up to relabeling. In index order L₀,…,L₃,R₀,…,R₃ on each octad, the singleton neighborhoods from the first to the second can be written as the eight masks **195,165,90,60,60,90,165,195**. Bit zero is least significant.
* Two **intersecting** such octads are the only two binary weight-eight words in the whole family.

Thus the matched case is either an intersecting pair, or a family of pairwise disjoint words with the prescribed cross diagram on every pair. This theorem does not exclude disjoint triples or claim that either pair is realizable.

## Two disjoint words

Use [no mixture](../2026-12-31-native-octads-no-mixture/), the [component theorem](../2026-12-31-native-matched-octads-matching/) and the [exterior singleton signatures](https://github.com/mxym/math/commit/bcb51b1aa5f34805de5bc8680d1385a9f81ca6ea). A second word forces the nonconcurrent K₁ population on both words. Each row or column of the 8-by-8 cross array is one of eighteen masks: twelve unmatched cross pairs, or six choices of two left indices and the complementary two right indices. Generate every legal row sequence, checking every column prefix against the complete mask set. This gives 63,090 arrays. A word permits all 24 simultaneous index relabelings of both hands and exchange of its hands. Taking these independently on both words and allowing transposition gives 60 orbits. The verifier checks coverage with literal sets.

The sixteen centered labels span at least fourteen real dimensions. Otherwise reduction of the integer centered columns 9χ−2 modulo two supplies a three-dimensional binary kernel subspace. There is [no six-word](../2026-12-31-native-six-excludes-eight/) in the presence of an octad. By the short-weight exclusions cited there every nonzero weight is eight or at least twelve. Summing the weights in that subspace gives at most 64, so at least five of the seven nonzero words must have weight eight. Even three require at least 24−3·2=18 labels since their pair overlaps are at most two. This is impossible.

For the intersection matrix U (diagonal 22, off-diagonal one on singleton edges and eight otherwise), H=(9U−44J)/7 is a scaled centered Gram. Integer Schur complements show that four orbits are not positive semidefinite, one has rank twelve and 22 have rank thirteen. For 32 more orbits a strict integer price excludes even a fractional joint station population. The only remaining orbit has real rank fourteen and 72 different labeled arrays. In particular the choice of the listed representative is not a statement about graph automorphisms.

## An intersecting pair and a third word

Start with the [necessary population on the fourteen labels of two intersecting K₁ octads](../2026-12-31-matched-octads-joint-population/). The component theorem makes any third word disjoint from both, and no mixture makes it K₁. Take two cross arrays from the 72 possibilities, giving the signatures of the third word's eight labels against each of the first two words. Convert both to the shared-pair-first order in the population theorem, require agreement on the two shared positions and require each combined row to be one of the twelve allowed exterior signatures. There are 216 arrays. Under the 24 simultaneous renamings of the pair from the population theorem and the 48 independent renamings of the third word these form orbits of size 72 and 144. The two resulting prices have 247 and 232 terms and strict deficits 52,708 and 5. Thus the third word cannot occur.

## What the prices certify

A K₁ word has [23 station masks](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d): the empty mask with population 17, each matched pair with population one, each unmatched cross pair with population six, and each complementary two-two index mask with population one. For the first test take all 23·23=529 joint masks, for the second all 68·23=1,564 combinations of positive-population masks. Require both prescribed marginals, every intersection between a label of the first block and one of the second block, and [triple intersection three or four](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md) for mixed triples meeting pairwise in eight.

For the additional whole-anchor rows, let h,u be columns of H,U at anchor k and x_b the unknown station count on joint mask b. For each recorded integer direction d with dₖ=0, impose
~~~
 81 Σ_b x_b bₖ (bᵀd)² ≤ dᵀ[27H + h hᵀ + 18(u1ᵀ+1uᵀ) − 88J]d.
~~~
This is the [Schur inequality on the independent anchor](../2026-12-31-matched-octads-joint-population/). Use both signs of each equality. Positive integer multipliers give a nonnegative coefficient at every column and a strictly negative combined right side. There are 2,132 nonzero multipliers for the first 32 exclusions, minimum deficit one.

Run `python3 -IB verify.py` followed by `python3 -IB third.py` in a complete checkout (Python 3.10+, standard library only). Alternatively supply the directory of the matched-octads joint-population proof as the single argument to third.py. It checks its source hashes and repeats its integer proof.
