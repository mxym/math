# Three doubled sites cannot be collinear in the first marked case

Author: Zhang, Yongxian.

## Result

Use the hypotheses and coordinates stated in d3fourier.md, which are those of mxym/math 4e255aa0777121b62197995cb892a11e0e1da05d. This is the first width-46 presentation (0,21201328,55), or one of the eight transported instances. We assume a 118-cap, four-spaces of size at most 19, all 19-pencils of widths 46,43,43,43, exterior sum a with zero exterior second moment in the same coordinates, and companion widths at most 43 on the 18-cuts of H whose normals do not annihilate a. The projection R is given by the four rows in ONE.txt. The earlier computations forced at least three doubled sites.

Suppose there are exactly three doubles. **Their sites must be noncollinear. At least two different 16-cut directions must have 27-point layers with two doubles and two missing sites, and these layers may be chosen to have different pairs of doubles.** This is not a proof that no three-double projection exists.

First read d3fourier.md for the separate geometric alternatives. In particular its proof uses signed bucket divisibility only with the safe lower bound −3 unless a direction separates two doubles. It uses the old simple-layer conclusion only where the minimum 16 missing sites exceeds the current 12. That text does not use the new computation below.

## What the new test adds

We exclude a layer with 27 points on 26 distinct coarse sites, in any of the 30 directions u for which the physical normal Rᵀu cuts H in 16 points. The old two-double test allowed at most ten missing sites outside this layer. That cutoff would be wrong here. There are now 12 missing sites, one in this layer, leaving **eleven** outside. Every local domain has been rerun at that relaxed threshold.

The complete normalization and branching argument is the one in the cited two-double result, summarized here. All 30 normals are recomputed from the physical cap. Translate the sole double in the layer to the fixed coarse site y₀ on u·y=1. Translate along ker R so its two lifts are centered at ξ(y₀), where R ξ is the identity. Their differences have one of two directions a+b or a−b, since a and b are actual points in H. The lifts are therefore ξ(y₀)±(a+b) or ξ(y₀)±(a−b). The common translations leave H at infinity unchanged and permute strips and the 54 sites off the layer; they are used only for these translation-invariant tests, not to preserve the specified quadratic representative. Take all 26 choices of the other, missing site. No assumption is made about how the remaining two doubles are arranged outside.

The 25 remaining sites in the layer each need one of their nine lifts. Test all choices, propagating forbidden differences representing H and zero-sum triples of points. Fixed-point conflicts are included in initial domains and pair tables. For triples of variable sites the coarse and lifted third points are the negatives of their respective pair sums because ξ is linear. In each of the 121 strip directions s modulo Rᵀu, the capacity at residue v is 19 minus the number of common H points and minus the number of fixed lifts of residue v. The minimum of these capacities is at least nine. No injective-layer bound of 18 or specialized 18-cut histogram bound is used in this search.

For each of the other 54 sites, maintain the possible lifts after forbidding differences with every chosen point, including the double. A zero mask permanently forces a missing coarse site. Reject if and only if this count exceeds eleven in this particular test; other rejection mechanisms are empty domains in the first layer or exceeded strip capacities. No fixed missing set, compatibility among the two exterior doubles or assumed location of another layer is used. These necessary tests are therefore safe. An incomplete native run returns an error, and an outer-layer survivor would be logged with its physical coordinates instead of being counted as zero.

## Recomputed domains

ONE.txt is the full 52-domain run on u=0120. D*.txt give the remaining 29 directions, with digests and terminal counters in MORE.txt. Each input is identified by its explicit direction, fixed-pair sign, missing site, physical frame, capacities and input SHA256. The domains have identical inputs to the prior test, but the kernel source has changed: engine.cpp.diff and one.py.diff show the two threshold changes. The short verifier checks the old and current source hashes, all 30 sets of 52 labels, absence of duplicates, terminal exits and count totals. The physical cross-check uses a separate order and midpoint and omits all strip bounds.

| Scope | Domains | Nodes | Empty local domain | Strip | External empty count > 11 | Surviving assignments |
|---|---:|---:|---:|---:|---:|---:|
|0120|52|200,504|48,763|16|5,095|0|
|All including 0120|1,560|7,800,654|2,330,568|57|48,178|0|

On 0120 with direction a+b and omission 1100 the relaxed search reaches 4,138 nodes rather than 4,076. The independent strip-free bitset implementation reaches 5,741 nodes. Both close that domain.

## Combining the alternatives

If the doubles are collinear the Fourier argument requires just the one-double layer now excluded. Otherwise pick any two doubled sites p,q and call the third z. The argument gives a separating direction with a 27-point layer containing two doubles, necessarily either {p,z} or {q,z}. There must be at least two different realized pairs: a unique pair would fail the requirement when picked as {p,q}. They cannot come from different layers of a single direction, since different layers are disjoint and two pairs among three sites intersect. The two layers contain the same physical pair of lifted points over their shared doubled site; an ambient realization cannot normalize those two points independently. This proves the claimed restriction.

## Independent verification

The original `d3first-final.tar.gz` has SHA-256 `acde798f4e88b5d86bc41cf7193b66b35b6fd9fe9d627458d2a48cf092eb0378`. The complete 1,560-domain replay and the separate strip-free control were independently rerun and matched the stored outputs. See `independent-replay.log`.

## Replay

With Python 3.10+ and assertions enabled, and GNU C++17 for the full computation:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py --receipts-only
    python3 -B -S -u verify.py

The short command checks all scope receipts and runs the independent regression. The full command also recreates all 1,560 native tests and compares the outputs with the recorded bytes. It does not repeat the upstream simple-layer computations.
