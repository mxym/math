# A unique asymmetric 44-cap in PG(5,3) under three incidence conditions

Author: Zhang, Yongxian.

## Statement

Up to projective equivalence there is **exactly one** 44-point cap G in PG(5,3) satisfying all three conditions:

1. Every projective hyperplane K of PG(5,3), of projective dimension four, contains at most 18 points of G.
2. Some solid J (projective dimension three) contains exactly nine points of G.
3. There is at least one K containing exactly 18 points of G such that **every** solid inside this K contains at most eight points of G.

Call a hyperplane in condition 3 a clean 18-cut. The unique cap has exactly 26 clean 18-cuts. Its projective automorphism group is trivial. On each clean cut, the 18-set has a unique completion to twenty points **among caps in that four-space with at most eight points in each solid**. This is not an assertion about completions which allow nine-point solids.

This is a local classification. It needs no embedding into PG(6,3), no hypothesis on ambient pencils or vector sums, and no assertion that other classes of 44-caps are absent.

## Witness

Number the projective points of PG(5,3) from zero in lexicographic order of six-vectors over 0,1,2 with first nonzero coordinate 1. The same list indexes the normal vectors of hyperplanes. A representative is

    0 1 5 7 16 21 25 40 45 56 61 78 89 93 99 104 109 115 134 141 151 155
    159 160 179 183 204 212 225 233 238 247 265 269 274 288 290 292 301 310 332 337 348 353

The last two coordinates vanish on a solid containing exactly nine of these points. Its clean 18-cuts have normals

    19 21 30 32 49 58 97 99 104 121 138 149 160 164 167 171 231 238 254 256 260 271 308 337 349 354

The program checks all pairs of points against the two other points of their line, all 364 hyperplanes, and all solids inside each 18-cut by intersection with a distinct hyperplane.

## Catalogue coverage

For any solid of size m, the four hyperplanes on it have total size 44+3m, hence m≤9 by condition 1. On the solid of condition 2 this total is 71; the four sizes must be 18,18,18,17. Choose an incident 18-cut of least intrinsic marked type **among these three for this solid**. It is not a clean cut.

We use the physical marked 44-point catalogue of §§2–3 of legacy/README.md in force119.tar.gz, whose input and scope are also discussed in mxym/math 6dacd68c33de4f4bcaff78555064424106a27680. This earlier single-bank enumeration is itself local. Here is how the flag selection fits its normalizations. Use coordinates (x,s,t), with x of length four, the solid s=t=0 and the chosen 18-cut t=0. The marked nine points are equivalent to the quadric x₀x₁+x₂²+x₃²=0 with (1,0,0,0) removed. The nine points outside the solid in the chosen cut normalize to (x,1,0). Their translation classes and the solid stabilizer give 120 intrinsic marked types. In the other three stripes t=1 the populations are 9,9,8. An affine permutation of s puts the short stripe last, a translation of x on t=1 centers the first, and both size-nine stripes have type at least the chosen one. The catalogue keeps all corresponding physical offsets and discards cuts of size ≥19 carrying a nine-point solid, which condition 1 forbids in any case. No uniform choice of flag across different 44-caps or different solids is required.

All **118,436** rows before the subsequent smaller-flag witness removals are used. We do not assume those removals valid, or use any later pairing or ambient-size argument. The full checker authenticates physical.bin, both original bank logs and all 120 row hashes, recomputes the intrinsic coordinates with the exact Python geometry prefix of banks.py, and recomputes all hyperplane sizes on every physical row. The comparison subtotal of 31,466 retained rows in the log is not a second domain and is not used in the proof.

| Maximum hyperplane size | 20 | 19 | 18 |
|---|---:|---:|---:|
| All physical rows | 67,156 | 51,218 | 62 |

Of these 62, exactly 24 rows have a clean 18-cut, each with 26 such cuts. These are physical presentations, not a count of inequivalent objects. The canonical representative above is (type,row)=(36,2946). For each of the 24 presentations maps6.json provides a six by six matrix M over F₃ indexed by "type:row". The checker verifies rank six, maps all 44 normalized column points by M onto the representative, and pulls the 26 representative normals back via Mᵀ onto precisely the source clean normals. Thus every qualifying cap is equivalent to the stated witness.

## Completion inside a clean cut

For a normal p let a be the first index with p_a=1. Delete coordinate a on ker p; this is an isomorphism to a five-dimensional vector space. Normalize the 18 projective points there, giving X. For the 26 exterior points first scale p to evaluate to 1, then delete coordinate a, giving affine labels B.

Test all 121 projective points of the four-space. Remove X, the two other points of every secant of X, and all points on a solid containing eight points of X. These are precisely the obstructions to adding one point while keeping the cap and solid bounds. For each of the 624 physical incidences exactly two points remain. **Together** with X they are checked to form a 20-cap with solid sizes 2,5,8 of respective frequencies 10,36,75. Since each point of any allowable extension must be individually admissible, the completion D is unique.

For reproducible coordinates, maps5.txt provides an explicit isomorphism of each of the 26 representative completions onto one of the two Hill direction lists. The Hill set uses the ten three-coordinate supports in atlas.py and the full supports with an even number of entries 1. Use normal 000001 for chart 0 and 000111 for chart 1, and the same coordinate deletion and normalization as before. The resulting direction and affine lists have sizes 20 and 36. There are twenty placements to chart 0 and six to chart 1. The rows in maps5.txt are normal index, chart, then the images of the five basis vectors **from last to first** encoded as five-trit integers with the most significant trit first. Their ranks and actual twenty images are checked; no equivalence is inferred from a spectrum.

## Triviality of the projective automorphism group

At a clean cut form the following multiset on its 121 projective directions u:

    (1[u∈X], 1[u∈D∖X], number of unordered pairs {b,c} in B with [b−c]=u).

An equivalence of cuts induced by a projective transformation acts by a projective linear map on X and, in the exterior chart, by an affine map whose linear part is the same up to scalar. Differences therefore transform by that same projective direction map. The two missing points are intrinsic by uniqueness. Hence the multiset is invariant.

The checker computes 26 **different** multisets. An automorphism must fix every clean hyperplane. The six normals indexed 19,21,30,32,49,121 form a basis, and in that basis normal 256 has coefficients (1,1,1,2,1,1). A linear action fixing the six projective basis points is diagonal in that basis; fixing the seventh, with every coefficient nonzero, forces all diagonal entries equal. Applied to the dual action, this proves projective triviality. The prime field has no extra field automorphisms.

## Independent verification

The original package is `unique44.tar.gz` (SHA-256 `1ffe6173542039a4c45e17224bc38a8caa3d11145464417fa6734d788a7cb576`). The complete downstream checker was rerun from the published physical bank; the bank's historical native generation was not rerun. The included `independent-replay.log` records the result. With the archive unpacked, running `python3 -B -S /path/to/independent-representative.py` independently checks the representative in homogeneous six-coordinate space: the 26 clean cuts, their two simultaneous completion points, distinct fingerprints and the projective frame.

## Replay

Use CPython 3.10+ with assertions enabled. In a clean unpacking directory:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full ../force119.tar.gz

The short mode verifies the 62 literal rows, 24 isomorphisms, 624 simultaneous completions, 26 direction charts, 26 distinct signatures and the projective frame. The full mode adds reconstruction of the 62 rows from all 118,436 physical entries. Obtain force119.tar.gz from mxym/math commit 78e084a9cf5afa8878540a48c31deb5bc2d5ba95: extract pg63-n119-no-nine.tar.gz from pg63-cap-upper-118.tar.gz and then components/force119.tar.gz. Its SHA256 is f54d14973400abc42ecbf8b3af8455f60997c3d3a040b9c1ef0c1165496ab71e. The physical binary has SHA256 51f10862b180c1529c8f9a7cbc86afcc83465ad2fa77d02876fb3fece3b06103. The original native single-bank generation is a cited input, not repeated in either command.

rows.json contains [type, row, 44 point indices, clean normals, number of other 18-cuts, comparison bit]. targets.txt provides explicit coordinates for later use, one row per clean cut of the representative: normal, chart, 18 actual projective direction labels, 26 actual affine labels, then the chart's full 36 affine labels. All labels are five-trit integers. The two missing directions are not actual points. The checker recomputes this file byte for byte.
