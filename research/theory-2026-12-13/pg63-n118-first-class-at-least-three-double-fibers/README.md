# No mixed 27-point layer in the first marked presentation

Author: Zhang, Yongxian.

## Result and hypotheses

This note closes the mixed-layer obstruction in mxym/math 258b7812ebcb4978178ff2b52c5a70ddab1cf83c. The conclusion is conditional on the **first** marked rank-three presentation and the following hypotheses, and is not a global bound.

* Let X be a putative 118-cap in PG(6,3), with every four-space of size at most 19 and every pencil on a 19-point four-space having hyperplane widths 46,43,43,43.
* The section H at infinity has the 46 points in ONE.txt (key (0,21201328,55)), or one of the eight presentations transported there by the verified maps in groups.json. With a=010120 and b=122000, the finite labels x have sum a and sum of outer products zero, in the same coordinates. The other three hyperplanes on each 18-cut of H with normal s satisfying s(a)≠0 have widths at most 43.
* Use the four-row projection R displayed in ONE.txt, with rows 000001, 000110, 012122, 101002 and kernel spanned by a,b.

**At least three distinct coarse labels R x must each support two actual points.** This does not exclude all configurations with repeated labels.

The first package 8ce9f4a89384a5cdba085ae7f554b3449b58caab excluded no repeats. The second 91ee3a26fee9ece670d3849306d8f116a54c12aa excluded exactly one double. No fiber can have three points: in lifts ξ(y)+ia+jb a repeated i or j would give a difference along a forbidden direction, and three different values in each position would make the three points sum to zero. Any two lifts in a fiber therefore differ along a+b or a−b.

Suppose exactly two labels are doubled. There are then 11 missing labels. The Fourier lemma and its first-model application in 258b7812ebcb4978178ff2b52c5a70ddab1cf83c give a direction u on the four-dimensional quotient whose physical normal h=Rᵀu cuts H in 16 points. Some layer h·x=r has 27 points on 26 distinct coarse sites, with one duplicated site and one missing site. In brief, at least three unbalanced directions distinguish the two doubled labels, forcing a net deficit of zero in at least one residue each. A 19-cut direction is balanced, and at most two of these directions are 10-cuts. For a 16-cut the single-layer tests of the first two packages exclude a simple full layer even with two doubles outside it: their last two surviving local domains each require at least 16 absent coarse sites. The use of the specialized 18-cut assumptions belongs to those earlier simple-layer tests.

We now test a necessary condition on this mixed layer directly. There is **no assumption of injectivity** in the four-space bound below. The layer search does not use the values of the global moments, the specialized strip test, the distinction of the two doubled labels by u, or a predetermined list of missing labels.

## Exhaustive normalization

For each of the 30 physical 16-cut directions use the normalized quotient normal u in lexicographic trits. Fix one coarse label y₀ with u·y₀=1. For u=0120 use y₀=0020; for the other directions use the first such label in lexicographic order.

One affine translation in six coordinates can send the original duplicated site to y₀, by surjectivity of R. It sends the whole layer to residue one. It preserves H at infinity pointwise and preserves differences, affine zero sums of triples and all intersection sizes, permuting strip residues. It also bijects the two outside layers and preserves the total number of missing coarse sites there. Within the fiber over y₀, translate by a common vector in ker R so the two lifts have midpoint ξ(y₀). This still moves every other site by the same translation in six coordinates. The two physical lifts are now

    ξ(y₀) + w, ξ(y₀) − w,    with w = a+b or a−b.

Indeed two distinct points in F₃ have a midpoint and the two displacements from it are opposite. The unordered direction suffices. The section ξ sets the lexicographically first possible pair of coordinates to zero such that the four projection equations determine the other four. All nine lifts over every site are checked using the coefficient pairs (i,j) in lexicographic order. No preservation of a chosen quadratic representative by translation is asserted.

One of the 26 other coarse sites in the layer is missing. All remaining 25 sites require one lift each. This gives 30·2·26=1,560 domains, without an isomorphism deletion or a restriction on the location of the second double outside the layer.

## Tests

1. Reject a difference whose projective direction belongs to H. Reject a zero sum of three distinct finite points. Initial masks and two-lift compatibility account for triples involving one or both fixed lifts. For triples of new sites the third coarse label is minus the sum of the first two; when that label is among the other 25 sites, linearity of ξ gives a unique forbidden third coefficient pair. All pairs involving the fixed points are tested.
2. Let s represent a direction modulo h by having zero at the first nonzero position of h and first nonzero entry one. For each of the 121 directions let m count the H points annihilated by both normals. For each v in F₃ the remaining number of single lifts with s·x=v is at most

       19 − m − #{fixed lifts z : s·z=v}.

   This uses the actual four-space bound on the intersection within the mixed-layer hyperplane; no stronger bound of 18 is used. The remaining four-space at infinity has 16 points. Since m≤8 and there are two fixed lifts, the first nine selected singletons automatically meet every capacity.
3. Maintain a mask of all nine lifts at each of the 54 other coarse sites. Remove every lift whose difference from any selected point represents a member of H. Initialize with both fixed points. These masks can only decrease. A zero mask forces the site to be missing. The layer under study already contains one missing site, so there can be at most **ten** outside. Reject when the number of empty masks exceeds ten. This is not a bound of ten on strip sizes. No candidate is discarded merely because an initially prescribed outside site was lost; the search uses no such prescription. No compatibility among the surviving exterior candidates is assumed.

The native search branches on a smallest remaining domain, tries all its labels and propagates the stated necessary conditions only. The tie break by accumulated pair restrictions only orders the branches. Each actual rejected choice is counted once by its first rejection: dead (a remaining domain empty after pair or third-point tests), strip, or excess (more than ten forced exterior omissions). A node budget overflow gives an error. A surviving assignment would print concrete data, be checked on actual coordinates by Python and stop the subsequent direction batch.

## Results and independent regression

ONE.txt is the first 52-domain run at 0120. D*.txt record the other 29 directions, each with a separate digest in MORE.txt. Every frame lists the actual six-coordinate normal, fixed labels, both pairs, each strip's m and three capacities, and all domain input digests and terminal results. Short verification checks every difference direction and omission exactly once per frame and compares recorded histograms. Full verification regenerates the physical data, inputs, all native traversals and all logs.

| Scope | Domains | Nodes | Dead | Strip | Excess | Survivors |
|---|---:|---:|---:|---:|---:|---:|
|0120|52|197,194|48,380|6|5,265|0|
|All directions including 0120|1,560|7,760,011|2,306,477|33|71,786|0|

The 0120, a+b, omitted 1100 domain reproduces the earlier 4,076-node traversal, including 996 dead and 86 excess rejections. As a separate check, physical.py enumerates the 729 labels explicitly. It uses a different physical midpoint, descending physical lift order, a last-minimum tie-break with no accumulated weights, direct affine third points and physical bitsets, and **omits the strip bound entirely**. All 5,689 nodes close by the remaining necessary conditions. This independent check is on one complete domain, not on the other 1,559.

## Independent verification

The original `d2first-full.tar.gz` has SHA-256 `4818dc65d3cdf90113bf0554434c2d17f640fd651e5bd5c8e3b826b70d5953c3`. The full 1,560-domain replay and the differently normalized physical-point check were rerun independently; both matched the original. See `independent-replay.log`.

## Replay

With Python 3.10+ (assertions enabled) and GNU C++17, from an unpacked directory:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py --receipts-only
    python3 -B -S -u verify.py

The first Python command checks the coverage records and independently evaluates the physical control. The second also replays every native domain and byte-compares the logs. The older large rank census and the simple-layer tests are not repeated.
