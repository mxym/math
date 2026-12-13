# Secant projection: the six remaining marked representatives

Author: Zhang, Yongxian.

Use the hypotheses, notation and nine-label argument of the first representative, mxym/math 8ce9f4a89384a5cdba085ae7f554b3449b58caab (simple55.tar.gz SHA256 36e7728035954b176f30bece15d687baeda7e5750bfb2a633a45be75abc8443a). The source list is mxym/math 5b5421cf4e198aa8faf39171ecad2d2df6d49f89; group numbers are zero-based indices in its unchanged groups.json, not assertions of inequivalence.

## Scope

In a putative 118-cap in PG(6,3), assume all four-spaces have at most 19 points and every 19-point four-space has pencil widths 46,43,43,43. Let H be the indicated infinity section of size 46, with exterior labels x in F₃⁶. Assume Σx = a is a specified actual point of H, and Σxxᵀ = 0 in the same coordinates. For every cut of size 18 in H with normal s satisfying s(a) ≠ 0 assume that all three companion widths are at most 43. Then the map x ↦ R x is **not injective** in any of the six groups below. Here the four independent rows of R are chosen from the true cut normals of size 19 in H, and ker R is spanned by the two cap points a,b shown in each log. The eight cases of group 0 are covered by the earlier proof, giving 24 indexed cases in all. The quadratic class −Q_H, repeated labels and other ambient branches are not ruled out.

| Group | Chart 0 mask | a index | Indexed cases | Nonzero full-slice tests passing | Relaxed zero-slice tests passing |
|---:|---:|---:|---:|:---|:---|
|1|575668885|178|8|none|0120, 1001|
|6|311430466|229|2|none|1001, 1210|
|7|880840756|34|1|0121, 1200|0121, 1200|
|8|880840756|64|1|none|0121, 1200|
|12|4836499489|292|2|none|0012, 1100|
|13|5371273249|301|2|none|0012, 1100|

These are tests of individual necessary conditions, not constructions. In particular, groups 7 and 8 share H but interchange a,b and have different special strips.

## Full slices and the use of the first proof

A full slice at u,r has all 27 coarse labels y with u·y=r. The first proof classifies a hypothetical nine-element complement by the self-orthogonal code consisting of all evaluations of affine functions on it. It is either an affine plane, or three parallel lines with noncollinear offsets. The plane case needs two full slices at each of four directions, at least one nonzero in each pair. The three-line case needs some full slice at each of ten directions. Of the forty quotient directions, eight cut H in 19 points, forcing 24,24,24 on the exterior. Two cut H in ten points and thirty in sixteen. Hence the plane case needs at least two 16-cut directions each with a full nonzero slice and one other full slice. The three-line case needs at least eight distinct 16-cut directions with some full slice. All section counts and marked point maps are recomputed rather than inherited from group 0.

The single-slice algorithm is unchanged: search.cpp, common.py and groups.json are byte-identical to the first package. sweep.py selects the group from the command line and reports OPEN instead of assuming a fixed set of passing directions. The unused p,q regression slice from group 0 is not applied. Each record includes both u and its physical lift h=Rᵀu, a mode tag (18 or 19), the input SHA256, the actual stop type, node counts, all depth counts and the subprocess exit. The program returns a nonzero exit on budget exhaustion. A witness ends just its own individual trial and is independently tested on actual coordinates.

The assumptions for using the local bounds are checked as in the first proof: the section Gram matrix is aaᵀ+bbᵀ, all 19-cut normals annihilate a,b, and each of the 121 directions s modulo a 16-cut h gives m≤8 points on their common section in H. With a full nonzero slice, the ambient Gram forces any 19-cut there to contain the common line; the bound 8+9 then forbids it. Thus each residue of s in the slice has capacity 18−m. With a full zero slice the bound used is 19−m instead. When m=8 and s(a)≠0 the three s+kh are all true 18-cuts, with identical exterior counts N(v)=24+center(−v s(a)). Summing N(v+kr) over k counts the slice residue three times and counts each of the other 45 labels once. The special cap is therefore nine in every residue for r≠0 and ten as a relaxation for r=0. The tested bounds do not use a translated or sign-changed value of the global quadratic or first moment.

All groups lack the required eight 16-cut directions for the three-line case. Only group 7 needs a further argument for the plane case.

## Group 7: all physical first-layer lifts

The nonzero survivors u=0121 and u=1200 have sum and projectively normalized difference 1021 and 1112, just the two 10-cut directions. It is therefore necessary to check that the **same** lifted first layer cannot accompany either possible second full layer. GROUP-7.txt intentionally retains its original OPEN, because its individual tests did find witnesses.

Fix a nonzero full layer. Negate all labels if necessary so that u·y=1. This preserves projective differences and zero-sum triples, and permutes the three residues of each uniformly bounded strip. The other layers are exactly the layers 0 and 2 after that sign choice: one is fixed and the other interchanges with 1. This change of variables is made only in the local conditions, not to infer an unchanged global T. Translating all lifts by a single vector in ker R fixes the first lift of the first layer to the chosen section value. This same translation is a bijection on **each** other nine-element fiber. It preserves every pair difference. No independent normalization of a prospective second layer is used.

leaves.py takes the identical native kernel and replaces only the successful-leaf return by printing the assignment and continuing. In particular, **no second-layer pruning occurs in the native traversal**. The first-layer inputs are the same mode-18 instances as before, including their hashes. For u=0121 (physical normal 012010) it visits 103,258 nodes and for u=1200 (physical normal 022200) it visits 103,143. Each yields exactly 540 normalized physical assignments, including the original witness as the first. Python verifies each from scratch on the coordinates: every pair difference, every affine third point, and the 121 complete strips. Neither direction has additional specialized strips.

For a fixed such assignment A and each coarse y with u·y equal to 0 or 2, test **all nine** points z projecting to y. A point survives this weak test only if for every x of A the direction [z−x] is absent from H. The 54 sets of nine candidates are directly checked against full physical fibers. An empty set excludes the coarse site without requiring any other point of either second layer. In each of the 1,080 assignments there are at least eight empty sites **in each** prospective layer, so neither can be full. Further, the sum of the two numbers for the same assignment is at least 24, more than the nine missing labels allowed by injectivity. Neither statistic mixes one assignment with another.

The LEAVES.txt record encodes each first-layer lift by 27 digits 3i+j in lexicographic coarse-site order, for the lift ξ(y)+ia+jb. The section ξ sets the lexicographically first pair of coordinate positions to zero for which this defines a bijection to the quotient. Each record supplies the empty count and first empty site on each side separately. FIRST, EMPTY and CONFLICT-INDEX give, for the first assignment, the 27 actual vectors, all nine actual points of one empty site on each side, and for each of those points the zero-based index of an incompatible first-layer vector. This completes the additional case.

## Independent verification

The original `more55.tar.gz` has SHA-256 `19c1fc8cb3a474f67c1806a681ef125971e17b3d41fc6c49f05fb45db5835376`. The full six-group replay and both first-layer exhaustions ran independently, matched all stored logs byte for byte, and finished with zero. The pinned input files also matched the earlier audited packages. See `independent-replay.log`.

## Replay

Unpack in a clean directory. Use CPython 3.10+ with assertions enabled, and GNU C++17.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

This regenerates and byte-compares all six GROUP logs and the complete LEAVES log. The optional flag --receipts-only checks the recorded scopes without performing a replay. The large upstream rank census and the first group's searches are not repeated.
