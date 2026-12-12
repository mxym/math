# A cap of size 118 in PG(6,3) has no ten-point solid

Author: Zhang, Yongxian.

**Theorem.** If C is a cap of size 118 in PG(6,3), every projective 3-space contains at most nine of its points.

Write J,K,H for sections of projective dimensions 3,4,5 and use a numerical suffix for the number of cap points. This is a finite exclusion for J10. No upper bound on the maximum hyperplane size, assumption on other 4-spaces, or paired calculation for a different size is an input. This does not settle J9 or exclude a cap of size 118.

## 1. The two pencils

Suppose a J10 exists; fix it. The local enumeration in §2 gives |K|≤20 for every K on J. These thirteen K partition the 108 exterior points. For a K with |K|=k, its four hyperplanes partition the 118−k exterior points; their widths sum to 118+3k. Write x≥y for the two largest exterior counts on those hyperplanes. We need x+3y≥118−k, and the other two exterior counts must sum to 118−k−x−y with each ≤y.

First suppose some K20 contains J. Choose the earliest marked type (§2) of a K20 on this particular J, and use such a K. The entire single-member calculation in §3 finds no admissible exterior of size 29 or 30 at any chosen mark; 30 is the absolute maximum from the three stripes. Consequently all four hyperplanes on this chosen K have size ≤48. Their sum is 178, so the two largest widths are at least 45 and 44 respectively (48+3·43=177). Hence x≥25 and y≥24. This conclusion is local to the pencil. The paired calculation in §§4–5 excludes this case.

**Only after that first case is excluded**, every K through J has at most nine exterior points over J. Since 108>13·8 there is a K19 through J. Choose the earliest marked type of such a K19 through J. Every H through J is the union of the four K through J in H, so its width is at most 10+4·9=46. The four widths through the chosen K total 175. Their largest is at least 44. If the second is at most 43 then 46+3·43=175 forces precisely (46,43,43,43). Thus x≥25, y≥24 again. At (x,y)=(27,24) the two remaining counts are **both 24**, with no truncation. The separate K19 calculation explicitly includes this case.

## 2. Solid and marked 4-space models

Use lexicographically ordered ternary tuples throughout. Projective points have first nonzero coordinate one. A model ten-cap J consists of the zeros in PG(3,3) of

    x₀x₁ + x₂² + x₃².

The code checks that these ten points are a cap and cannot be enlarged inside the solid. A direct increasing search among all forty points, deleting the other two points on each newly formed secant, counts 8,424 ten-caps. For the full linear stabilizer, take the first four independent members of J as a basis. Try each ordered image on four distinct members with all signs; check invertibility and the images of all ten points. There are 2,880 distinct such actions on the 81 vectors. Since |GL₄(3)|=80·78·72·54=2,880·8,424, the orbit covers all ten-caps. None can be extended to an eleven-cap.

Place J on s=0 in the five coordinates (u,s) of K. The remaining cap points in K are (u,1) with u in some A⊂F₃⁴. Differences of distinct labels avoid both signs of J; affine thirds −u−v of distinct labels are excluded. This is exactly the cap condition for this section. Translate some label to zero, recursively enumerate by increasing index with these constraints, and keep the least sorted translate (a minimum contains zero). For sizes 8,9,10,11 the counts of translation representatives are 21,840, 5,220, 1,024, 0. A larger stripe would contain an 11-subset. Thus k≤20 on J.

The linear stabilizer of J acts on translation classes. The affine actions are exact marked equivalences: a linear map preserving the solid acts on s by a nonzero scalar, which upon renormalization can be absorbed by negating the linear part. Conversely all those affine actions lift. Take successively the least unassigned representative and mark all its images. Number the orbits from zero. There are five at size ten, ten at size nine. The fixed orders on these marks are

    k=20: 4,0,3,1,2
    k=19: 7,9,8,3,6,2,1,4,5,0.

For a chosen mark A, let a=k−10. Over this J, all other stripes of size a must have mark no earlier than A. Smaller stripes are not tested for a mark. In particular, the bound a=9 on the second stage is not imposed on the first stage.

## 3. A full single-member domain

Put a transverse coordinate t=1 on points of H outside K. A row is a set of labels (u,s)∈F₃⁵, encoded by 3·index(u)+s. Call the u-sets at s=0,1,2 respectively B,C,D. These are physical residues; D is not negated. Each is a stripe over the same J, hence has size ≤a. A change of transverse vector allows any signed translation of all the five-dimensional labels. It gives an arbitrary permutation of the three residues and an arbitrary simultaneous translation of the u-coordinates. Sort the three sizes decreasingly, and put B in least translated form. For exterior count ≥24 its size b is in [8,a].

Try each such b. If b=a take all eligible B (as specified by the marked order); otherwise take all B. We may reduce B further: for each actual stabilizer matrix M of J admitting q with MA+q=A, (u,s)↦(Mu+s q,s) is a true action on the marked K. This q is unique since a nonzero period of A would give an affine line. The code verifies these maps and the orbit-stabilizer counts. Scan the eligible B and retain a representative, deleting its translated images under these maps. The accumulated images must be exactly the eligible family. These reductions act on C,D as well, not separately.

With B fixed, enumerate the remaining stripes. In addition to their internal tests of §2, the differences C−B,D−C,B−D must all avoid A and each pair b′∈B,c′∈C forbids −b′−c′ in D. This follows by taking differences of two normalized t=1 points against K and taking affine thirds of three such points. In local.cpp, handle projects the remaining lists for C and D onto bit indices; lengths are checked before a 64-bit mask is used. The projected masks encode those tests. The procedure middle enumerates increasing C, maintaining the available D mask. Its lower goal is ceil((24−b)/2), and neither C nor D can be larger than b. It prunes only when the remaining list cannot meet that goal, D cannot reach 24−2b, or the combined remaining sizes cannot reach 24. For every eligible C prefix, endmark enumerates increasing D up through |C| and emits each row of exterior count ≥24. The program checks actual marks of any further size-a stripes. This gives every required row up to the indicated transformations. No member of the pencil is assumed to have exactly a prespecified third or fourth width.

## 4. Simultaneous coordinates and residual holes

The leading members determine independent quotient axes e,f in F₃² over K. On each axis independently, scaling and adding a vector of K effects a signed translation of the exterior row. In norm10 we try all residue orders sorting the sizes, and translations putting one label in the first stripe at zero. For a reversed residue order the u-coordinate is negated as well. The selected key is always an actual image. Any already sorted choice related by a signed translation yields the same set of tested images.

In reduce10 each row of §3 is transformed under **all** verified actions (M,q) on K, then normalized by these signed translations. Use the least of these keys on the left U, and the union of all keys on the right W. Indeed, a common action can put the left member in its chosen position; after that the right member is still represented by a raw row up to some action on K and an independent signed translation. Including all its images is essential. The normalized full right list at each constructed width also represents any other member in the same K coordinates up to a signed translation. No independent action on K is assumed for the two sides.

The new rays X,Y lie on e+f,e−f in the quotient. Consequently their available labels are, respectively,

    F₃⁵ minus (U+W),   F₃⁵ minus (U−W).

Within either ray, forbid differences along any direction of K and the affine third of any chosen pair. Between them, each z∈X forbids −z−U and z+W in Y. These are the collinearities with quotient directions e and f, since (e+f)+(e−f)=−e and (e+f)−(e−f)=−f. Flipping one axis may interchange the roles of the remaining rays; **all ordered splits** of their required total are considered.

## 5. Checking the splits

For each nonempty pair of leading domains allowed by §1, take the full Cartesian product. Compute the holes and truncate their capacities at y. In each hole the sum over its three residues of min(a, available count in that residue) is another upper bound, because the three stripes on that ray also lie on J. The cheap conflict bound partitions labels into cliques of forbidden differences, permitting at most one selection per clique. Every extra member placed into an existing clique reduces the trivial cardinality bound by one. Early stopping after y cliques merely returns the already imposed quota y. In the exact recursion, disjoint conflict classes give upper bounds on the number selectable in each prefix. Branch in reverse order, deleting conflicting neighbors and affine thirds with previous choices after each inclusion. A failed empty-prefix search remains a failure for any larger target in the **same** set; memoization compares full masks and resets between calls.

For every split (l,t) not rejected by the capacities, test the larger quota first (X first for a tie). For each quota n:

* **D:** if an entire right bank of that exact size has been built, an actual remaining ray is a signed translate of a row in it (§4). Test containment in the hole of at least one such image. This is a necessary test, not a joint construction.
* **R:** otherwise use the original exact individual recursion on all available labels. In particular every 23+23 split uses that recursion on both sides, and a missing size-24 bank is not treated as empty.

The containment check uses a prefix tree over every byte of each stored row. For a hole S and label v=(u,s), bit h of M[v] records whether (u+h,s)∈S. The bit permutation for a unit trit performs a cyclic shift by −1 in that trit; composing gives every u. The program checks the full action on all singleton holes against direct ternary arithmetic. It tries both signs and all three translations of s, intersecting the 81-bit masks down each tree path. A zero mask allows skipping precisely that subtree; a surviving full path gives a common translation on the first four coordinates. It checks the six sign/residue maps and tests **each** stored right row j against its own image obtained by the shift with label j mod 243 and sign + for odd j, − for even j. Each pair scope also compares the first left row against up to eight right rows by both the original recursion and this filter.

If both individual tests passed, the function named both in residual.cpp would perform the full joint recursion: for each chosen element of X it deletes the displayed cross-conflicts in Y, and at a complete X tests Y in that remaining set. A joint witness would abort the stage, retaining indexed rows and selected labels.

## 6. Results, scope and replay

    k     types   pair scopes    ordered pairs    eligible splits    first side passes
    20        5            26        4,746,282          8,767,413                    0
    19       10            42       25,405,950         15,178,374                    0

For k=19 the exceptional (46,43) leading widths occur in the candidate domains for marks 2,1,4,5. They contribute 117,200, 208,122, 120,050 and 30,670 ordered pairs, respectively, all using only (24,24) as the remaining quotas. The 23+23 split passes the capacity tests 85,463 times at k=20 and 2,831 times at k=19; none of these is rejected by absence of a dictionary. All eligible splits already fail the first individual test.

No ordered split extends both leading members, excluding first K20 through J10, then K19 through J10. This contradicts the pencil alternative in §1.

Use Linux x86-64 with POPCNT, GNU C++17, Python 3.10+ with assertions enabled, and executable in-memory shared libraries:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

The short command checks ledger structure, hashes, scope coverage, pair and split counts, and process exits; it does not rerun the native searches. The full command invokes python3 -B -S -u run.py, checks both stages and compares the new output byte for byte. No external atlas files are required. The launcher starts stage 20, waits for its actual process status and verifies its five domains, pair total and zero joint count before passing that ledger to stage 19. The second stage itself checks the same receipt and binds it with the PRIOR digest. The two inner ledgers begin with their FILE lines and include the terminating ACTUAL_PROCESS_EXIT line; BOTH gives their two hashes. The outer launch stamp and exit line belong to full.log only.

ATLAS records the number of ten-caps, the stabilizer order, the four translation-class counts, the marked representatives and their processing order. DOMAIN gives a, mark, A, the number of stabilizer maps of A, the count of eligible size-a stripes, the B-seed search records and the retained row summaries by size. Each seed record contains b, counters, a digest of the sorted seeds and a digest of all emitted rows concatenated by size. The counters are seeds, C nodes, entries to the D search, D nodes, emissions, then counts at sizes 24–30. Row digests use one byte per label, concatenating the three stripes in physical order with increasing index within each. BANK records n, the left and right counts and their two digests. COMPARE gives x,y, then the two sample domain sizes and original counters, then the filtered counters.

JOIN gives x,y, left and right counts, the counter array and the ordered split records. The counters are input pairs, pairs surviving raw, residue and conflict bounds, a duplicate count before the split loop, eligible splits, first single passes, both single passes, joint solutions, spare zero. Each split records l,t, the test path for X and Y, and four counts: eligible, passing the larger-side test (X for ties), both, joint. The second test is short-circuited on first failure. The paths specify which test applies **if needed**, not necessarily two invocations. All residual quotas are actual ordered values, not maxima substituted for those values.

The [independent replay](INDEPENDENT-REPLAY.txt) reproduces both stages byte for byte. The [proof archive](jten118.tar.gz) has SHA-256 `655f20f6fb3557f1b45b992f8a0306eea2c911029ec2ec964b8ff4a274c0bf5f`.
