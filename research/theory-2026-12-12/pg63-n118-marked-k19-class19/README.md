# Seven types of 19-point four-space through a nine-point solid at size 118

Author: Zhang, Yongxian.

Let C be a 118-point cap in PG(6,3). Assume (i) no projective 3-space J contains ten of its points, and (ii) no projective 4-space K of size at least twenty contains such a solid of size nine. We show that any K of size nineteen containing a nine-point solid must have unmarked type **19**, in the zero-based numbering below. This does **not** exclude type 19, a nine-solid with no such K, or a cap of size 118.

## Geometric input and choice of cases

Use the purely section-local lemma *A local width-47 lemma and eight models of 19-point cuts*, component 03 of the no-nine-solid package included at mxym/math commit `7e8547b4e749a5557d1a1871fa0cc9df7fe424bf`. Its inputs are precisely (i) and (ii), not the size-120 pencil sum. A solid of size nine is the zero set of x₀x₁+x₂²+x₃² in PG(3,3) minus (1,0,0,0) up to a projective change of basis. A 19-point K containing this J is represented by J and ten affine labels A. The J-stabilizer and translations give 34 marked types, 19 of which avoid a ten-solid. Explicit invertible five-dimensional maps group the latter into eight unmarked types, with distinct solid-size spectra; the representative indices are 3,5,12,19,21,26,28,32. Any actual K of the indicated kind may be carried onto the representative without requiring its initially specified J to go to the chosen J in that representative. Extend the isomorphism on K by two transverse coordinates. The same lemma shows every hyperplane H through a nine-solid has width at most 47.

Through K the four widths have sum **118+3·19=175**. No size-119 or size-120 pencil conclusion is used. The local enumeration below rules out widths 46 and 47 for each of the seven indicated types other than 19. Therefore their possible sorted profiles are

    45,45,45,40    45,45,44,41    45,45,43,42
    45,44,44,42    45,44,43,43    44,44,44,43.

The last profile is essential; the argument need not assume a width-45 occurrence.

## Single hyperplanes and reflagging

The generator files banks19.py and catalog.py and their original point-geometry receipts are unchanged from the seven-type component at commit 78e084a9cf5afa8878540a48c31deb5bc2d5ba95. These catalogues precede any numerical joins. No previous profile or conclusion at size 119 is applied here.

For a fixed K put its affine stripe A over J on (1,0) inside a hyperplane. Put stripes B,C,D over (0,1),(1,1),(1,−1) respectively. Exterior labels over K are (B,0),(C,1),(−D,2) in F₃⁵. All stripes have size at most ten by (ii). Changing the transverse vector by scaling and adding a vector of K acts as every permutation of the residues and permits arbitrary translation of B. Thus |B|≥|C|≥|D|, and B may be the least sorted translate over all translations subtracting one of its members. Since the total is at least 44−19=25, B has size 9 or 10. All 19,968 and 3,682 translation representatives of these sizes enter. Labels within one stripe avoid difference directions of J and affine thirds −x−y of distinct chosen x,y. Between stripes C avoids A+B, and D avoids A−B, −A−C, B+C, by the quotient coordinates. These are exhaustive tests by the possible supports of a collinear triple. The search uses compatibility cliques, deleting affine thirds as points are added. Greedy partitions into compatibility-independent classes bound the clique size in each prefix, so backwards extension is exhaustive.

For every other 4-space of size at least nineteen inside H, the 121 solid sizes are computed with the projective normals whose pivot coordinate of the 4-space normal is zero. These are all nonzero restrictions up to scale. Reject on a ten-solid (mask 256) or on a cut of size at least twenty with a nine-solid (mask 512). These are safe local deletions: all such subspaces are contained in H, hence actual. The low eight bits on surviving rows list the other 19-cuts containing nine-solids by the eight spectra in the order above. The width-44 file also records counts of other marked 19-cuts, other unmarked 19-cuts without a nine-solid, and larger cuts without a nine-solid, in three seven-bit fields beginning at bits 10, 17, and 24 respectively; overflow aborts. These counts impose no extra filter.

|Type|Kept 45|Kept 44|Left 45|Left 44|
|---:|---:|---:|---:|---:|
|3|1|150|1|59|
|5|0|94|0|32|
|12|0|57|0|12|
|21|176|7,400|8|363|
|28|4|30,398|4|2,177|
|26|360|22,620|implication|implication|
|32|0|5,564|implication|implication|

## Two leading widths

Use the first five rows of the table in turn; in each, let h≥c be the two largest widths. Only h,c≥44 are possible, since 45+3·43<175. The right bank is always **all** retained physical rows, with no further equivalence filter.

For types 3,5,12,21 the linear similitudes M preserving J and translations q satisfying MA+q=A act by (x,s)↦(Mx+sq,s) on the vector space of K. Change an exterior row by a sign and a translation, restoring its size order and translation normalization. Every removed first row must occur in this explicit orbit construction, which verifies disjointness and full coverage. A map of K extends over the two transverse directions, after which the second direction can be normalized again. Nothing permits an independent automorphism of K for the second bank.

### Two stages for type 28

Type 28 is the index of an unmarked **19-point** section with ten labels 0,1,3,11,14,15,26,33,36,53 adjoining its distinguished J. It is not the size of a section.

1. Before any change of the marked cut, take all four H45 rows on the left and all 4 or 30,398 physical rows on the right for the 45/45 and 45/44 pairs respectively. These tests exclude **every** H45 incident with a cut of type 28. The HIGH_CLOSED line follows those complete loops; a positive joint witness aborts the search first.
2. Thus through **any** type-28 cut all four widths are at most 44, so they must be 44,44,44,43. Suppose one such cut exists. Choose the least attainable first row over every H44 with every such cut in the cap. Order rows by the numeric 243-bit mask after the two local rejections, zero based. An entry [a,c₀,…,c₅] of transfer.json for row i gives an earlier row a<i and six columns of an invertible linear map in the six coordinates of H. Each column is a base-three integer with most significant trit first. The map takes the **entire** 44-point set of row i projectively onto that of row a, checked pointwise. In particular the inverse images of the sections defined by the last coordinate zero, and the last two coordinates zero, are an actual type-28 cut and a nine-solid inside it. They need not be the previously selected pair. The map extends to the ambient space by adjoining a complementary vector. The new pencil still has profile 44,44,44,43 by step 1, so a second width-44 member exists and belongs to the full right bank after orientation. Thus minimality forbids row i.

An empty entry means retained. transfer.py checks the rank by successive spans, every point image after projective normalization and the target flag. Of 30,398 possible first rows exactly 28,221 have explicit deletions; the remaining 2,177 rows meet all 30,398 right rows. discover.cpp is an optional search aid; matching incidence profiles alone makes no deletion. In the ledger a zero stabilizer field for type 28 records that the ordinary first-row orbit routine was not used.

### Actual joint tests

Use the right bank first in the internal order; call the two lists L,R on (1,0),(0,1) over K. Unknown stripes X,Y on (1,1),(1,−1) avoid L+R and L−R respectively. Each avoids differences in K and affine triples. For either order of the target sizes use all pairs with sum 137−h−c and maximum at most c−19 as given by the six profiles. The bounds are raw availability, sum of residue counts truncated at ten per residue by (ii), and greedy coloring of the compatibility graph. Every color class has at most one selectable vertex. Stopping when c−19 colors are used gives a truncated upper bound, and a partially formed class of d vertices has already lost d−1 places even if all remaining vertices are singletons. The routine also tests each residue size by descending exact feasibility until the sum of upper bounds is insufficient or a feasible size is found. Full single-shore feasibility uses the same compatibility and affine-third recursion, memoized by the actual mask and target. A simultaneous test is implemented (a selected x removes −x−L and x+R from Y). No ordered target passes both whole-shore tests.

All 11 groups across 85 consecutive right intervals cover **69,057,555** pairs, including 66,176,446 at 44/44 for type 28. Every execution finished normally, with no joint passes.

## Actual alternative cuts for types 26 and 32

The largest width is 44 or 45. For each surviving single row at these widths exhibit one different 19-cut in the same H with a solid of size 9. The following table counts the **selected witnesses**, not all possible cuts.

|Original type|Width|Eligible rows|Selected alternative types and counts|
|--:|--:|--:|:--|
|26|45|360|21: 360|
|26|44|22,620|5: 60; 12: 24; 21: 22,536|
|32|45|0|none|
|32|44|5,564|28: 5,564|

Thus these two types imply one of the already excluded five. It would not be valid to require type 21 throughout the type-26 rows.

The file normals.bin contains exactly 28,544 little-endian two-byte normal indices in the displayed table order and increasing raw row index within a part. Projective 6-vectors are ordered lexicographically with first nonzero coordinate 1. Index zero is the original cut and is not used as a witness. The file normal-index.tsv lists the zero-based tape index, source type and width, raw row, normal, target type and original status modulo 1024. The checker normals.py checks each actual intersection has size 19 and its 121 restricted solid sizes equal the indicated spectrum. Independently, normal_index.py deletes the pivot of the proposed normal, projects the selected 19 vectors and computes the spectrum by packing 121 incidence counts into five-bit lanes (no carry since 19<32). The eight spectra are distinct by direct check. Their classification significance is precisely the local lemma above.

## Reproduction

With CPython 3.10+ and assertions enabled, run

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

This checks the input digests, terminal receipts, actual 28,221 transformations, all alternative normals and their raw-index table, widths, quotas and all 85 ranges. It does not repeat the main searches. On Linux x86-64 with POPCNT, GNU C++17 and ld and executable memfd support run the following for a full regeneration of all catalogue rows and joined domains, comparing each complete transcript:

    python3 -B -S -u verify.py --full

A binary row under generated/ has a 31-byte little-endian mask followed by two status bytes for the upper and four for the lower run. Only the five files used for direct checks of the transformation and alternative-cut evidence are included; the other files are regenerated by --full. The option --data audits all previously regenerated bank and chunk hashes without rerunning the searches. The two optional discovery commands are python3 -B -S -u transfer.py --discover . and python3 -B -S -u normals.py --create; their prior proposals already undergo actual verification.

[Independent complete replay](INDEPENDENT-REPLAY.txt). [Source archive](seven118.tar.gz), SHA-256 `99aa5080ad774f571445b5f0daf0a2a1a6e1841f78eff95f2e08dbfb6288c174`.
