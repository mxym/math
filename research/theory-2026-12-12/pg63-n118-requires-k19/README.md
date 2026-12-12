# No nine-point solid at size 118 under a global bound of 18 on 4-spaces

Author: Zhang, Yongxian.

**Lemma.** Suppose C is a 118-point cap in PG(6,3) and every projective 4-space contains at most 18 points of C. Then every solid contains at most eight points of C.

A solid is a projective 3-space. Write J,K,H for sections of dimensions 3,4,5 respectively, and append an integer to specify the size of a section. The assumption applies to **every** 4-space, not only those containing a large solid. The geometric enumeration and ambient calculation here do not invoke a numerical search for any larger cardinality.

## 1. A marked section and an unmarked choice

The thirteen 4-spaces on a solid of size s have total width 118+12s, since they partition its exterior. This is at most 13·18=234, so s≤9. Suppose s=9 for some solid. The thirteen deficits 18−|K| sum to 234−226=8, leaving at least five zero deficits. In particular some K18 contains a J9.

For a K18 through a J9, every H on K also contains this J. The four 4-spaces through J **inside H** have width sum |H|+3·9≤4·18. Thus |H|≤45 on this particular pencil, without any assertion about the global maximum hyperplane size. The four H on K have width sum 118+3·18=172; their second largest width is at least 43 because 45+3·42=171. Hence only widths 43–45 are needed for the two leading members here. Width 45 enters the single-member computation; after its exclusion on the chosen mark the ordered leading widths are (44,44), (44,43) or (43,43).

A *mark* on a K18 means a choice of one of its J9. We will group marked sections by an actual change of mark in the same 4-space. Once the list is constructed, order the groups as in §2. Among all K18 with a mark in C, take the earliest group occurring. Choose the specified mark of that group and fix coordinates carrying this K to its normal form. We are allowed to change the initial J9. The chosen J is still a true J9 of C, all K have the same global bound, and every K18 through this J has group at least that of the chosen K.

## 2. Geometry of the marks

All indices start at zero; list ternary vectors in lexicographic order, restricting for projective points to first nonzero entry one. Use F₃⁴ with solid model J the points of

    x₀x₁ + x₂² + x₃² = 0

other than (1,0,0,0). The program directly tests the cap property. In the forty-point projective 3-space, an increasing search, deleting both further points of each new secant, finds exactly 84,240 nine-caps. To enumerate the linear stabilizer, take the first four independent representatives of J as a basis, assign them signed images from ordered distinct points of J, and verify all of J and invertibility. The 288 distinct permutations of the 81 vectors give the full stabilizer by construction. As |GL₄(3)|=80·78·72·54=288·84,240, one orbit covers all nine-caps.

In the fixed K, write the points as (j,0) for j∈J and (a,1) for a nine-element label set A in F₃⁴. Differences of two labels avoid the directions of J, and no three distinct labels sum to zero. Translate a label to zero, enumerate the other eight labels in increasing order under these two restrictions, and take the lexicographically least translate. The minimum includes zero. There are 19,968 translation representatives. Applying every element of the stabilizer of J and translating again gives 120 orbits, indexed by the increasing least representatives. These are invariant marked types: after normalizing the last coordinate the action of any linear equivalence preserving the marked solid is exactly a translation and an element of that stabilizer, which already contains negation. Conversely every such action extends linearly on K.

For each type, try every normal n cutting out nine points of K. Drop the pivot coordinate of n and use n itself for the last coordinate; this is invertible. Rotate the new nine-cap to J by a checked linear bijection, normalize the new exterior nine labels, and read their marked type from the orbit dictionary. The resulting set of types is exactly the set of possible marks on the unmarked section. These sets partition the 120 types into 74 groups: any equivalence induces the same set, and a shared marked type provides an actual equivalence. No count depends on guesswork from a spectrum.

The program records the 121-normal test for the section bound s≤9: for 19 marked types in 16 groups it gives a normal cutting out ten points. These groups cannot occur. The remaining 101 types form **58 groups**. For a group S, let w(j) count the translation representatives in marked type j. Choose j minimizing (w(j),j) in S. Order groups by the increasing fraction w(j)/Σ_{i∈S} w(i), then by j. This is just a fixed order; no estimate about group sizes is needed. All choices and the full 74-group cover are encoded in atlas.json; the TEN line in the ledger gives a witness normal for each of the 19 types removed.

## 3. All possible leading members through a chosen K

For an H containing K18, use coordinates (x,s,t) with x∈F₃⁴, t=0 on K and s=t=0 on J. The exterior points have t=1, and split into three sets B,C,D at s=0,1,2. Each set together with J lies in a 4-space and has size at most nine. Hence |H|≤45. On the pencil of four such H, the sum of the widths is 118+3·18=172. The two largest widths are at least 43: otherwise 45+3·42=171 is too small.

Signing and translating the exterior labels (x,s) permutes the three values of s arbitrarily and permits an arbitrary simultaneous x-translation. Sort the slice sizes decreasingly and normalize B by translation. For the relevant widths the possibilities are precisely

    43: (9,8,8), (9,9,7)
    44: (9,9,8)
    45: (9,9,9).

In particular B determines another marked K18 over the same J. Keep every B whose unmarked group is at least the chosen group. No restriction of this kind is needed on C or D.

### Reduction of B and restoration of the second member

For each stabilizer matrix M of J for which MA+q=A, use the map (x,s)↦(Mx+s q,s) on K. These are actual bijections of K preserving the chosen mark and the full 18-set. The translation q is unique when it exists: a nonzero period of A would give an affine line in A. Keep the first still uncovered eligible B and erase the images MB+t normalized by translation. Each erasure is witnessed by one of the computed transformations. On the exterior labels the corresponding change is

    (x,s) ↦ (Mx+s q+t,s).

The offset t is realized by changing the transverse vector, so it does not affect K. All associated B,C,D are transformed together. It suffices to use these representatives on the **first** member. On the **second** we restore every image under the displayed maps with B normalized. Indeed, the common transformation used to reduce the first member also acts on the second. After that, by an independent choice of the second transverse vector, the latter can be put in sorted, B-normalized form; its own B is eligible, and reversing its erasure places its full row over one of the searched representatives. Restoring all erasures therefore covers the second member without assuming two independent actions on K.

### Enumeration

For each chosen B, internal slice differences avoid J and internal affine triples are forbidden. In the orientations just fixed, C−B, D−C, B−D must all avoid A. Each b∈B,c∈C also forbids −b−c in D. These conditions are obtained by taking differences with an exterior point or summing three exterior points; D is in the **physical** residue 2, not negated in the representation.

In local.cpp, lists C,D after B are compressed to bit positions by explicit bijections (the lengths are checked). The search visits each increasing eight-element C prefix with enough remaining D candidates, deleting affine thirds after each inclusion. It tries every feasible D of size eight at that prefix and, separately, appends every eligible ninth C label and tries D of sizes seven through nine. Every reported D prefix is tested against all 121 nonzero projective normals n on K and each of their three offsets: at most 18−|K∩ker n| exterior labels can be selected on a level. This is precisely the global cut bound within H. A violating prefix cannot become valid by extension. Kept labels are numbered 3·index(x)+s. There is no width-45 row in any selected group. This only excludes H45 through the chosen minimal K in an actual cap under the hypotheses.

## 4. Remaining two directions

Choose the two largest widths through the chosen K. Their exterior sizes a≥b are therefore (26,26), (26,25) or (25,25). For these choices the remaining exterior sizes must respectively sum to 48,49,50, each at most b. Both orders are allowed. The two chosen normalized label sets U,W lie on quotient axes. The remaining X,Y on their sum and difference lie in the complements of U+W,U−W in F₃⁵. Within either X or Y, any pair differing by a direction of K and any distinct triple summing to zero are forbidden.

For every left representative and **every restored right row** of the two sizes the routine residual.cpp applies these necessary conditions. A cover by disjoint cliques of forbidden differences bounds the number of labels that can be selected: after each extra point in a clique the trivial bound has fallen by one. Returning the quota b on reaching b cliques remains a valid bound after truncation. For each surviving ordered split, individual feasibility uses the same conflict classes to bound a prefix, branching in reverse order. Inclusion deletes every conflicting neighbor and all affine thirds with earlier choices. If needed, a joint test includes each x chosen in X while excluding −x−U and x+W from Y, the cross conditions from quotient-ray collinearity. At a complete X it tests Y independently in the remaining domain. Empty leading domains contribute zero ordered pairs, not a missing search.


## 5. Results and supplementary witnesses

Across 58 groups there are 192,779 B representatives. In 17 groups both leading domains are empty. At width 43 there are 15,419 left representatives and 23,658 restored right rows; at width 44 these totals are 28 and 61. These are rows of the **selected** domains, not a classification of unmarked hyperplanes. The pairs and residual test counts are:

    (a,b)    ordered pairs    attempted splits   X passes   X and Y pass individually
    26,26              139                  68          4        0
    26,25           51,416               1,340          0        0
    25,25       35,797,248             264,422          0        0

There is therefore no need for a mixed residual check at a surviving pair: every split fails already by one of the individual tests. This contradicts the two leading members that necessarily occur on the chosen K18.

All four X successes are at (26,26), surviving group 12 (zero-based), marked type 61, with required sizes |X|=22 and |Y|=26. The positive-banks.json file contains the two left and four right rows of this domain as concatenated labels. Their byte hashes agree with the respective DOMAIN record. The separate implementation positive.py tries all 2·4·5=40 splits without the cheap bounds. It uses the largest remaining bit first for constructing conflict classes, whereas the native solver uses the smallest. It checks each returned X explicitly for size, membership, forbidden differences and affine triples. For (left,right)=(0,2),(0,3),(1,0),(1,1), respectively, the exhaustive search in the independent Y hole ends with no 26-set in 1,229, 45, 1,171 and 33 nodes. These failures do not rely on selecting a particular X: the hole for Y is fixed by the two leading rows. POSITIVE.txt gives the four concrete X witnesses and counts.

## Reproduction and interpretation

On Linux x86-64 with POPCNT, GNU C++17, executable memory-backed shared libraries and Python 3.10+ with assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u positive.py
    python3 -B -S -u verify.py --full

The first Python command checks input and source bindings, all 19 actual ten-point normal witnesses, ledger coverage, domain counts, target arithmetic, joins and recorded exit status. It does not regenerate the atlas or repeat the large searches. The second command replays the 40 supplementary trials. The last command regenerates geometry and checks its digest, then repeats all native domains and joins and compares the entire transcript. The underlying command is python3 -B -S -u run.py 0 58. To inspect individual surviving groups one may instead run run.py with a start and exclusive stop in 0,…,58.

Each DOMAIN record gives the surviving group index, marked type, number of stabilizer maps, SHA-256 of concatenated nine-byte B representatives, eight counters, and two row records for sizes 25 and 26. The counters are B count, C nodes, C eight-prefixes, D nodes, tested D prefixes of total size ≥25, then emitted rows of sizes 25,26,27. Row records contain left and right counts followed by their SHA-256 digests; the labels within each row and rows within each list are sorted, and each label occupies one byte. JOIN gives group, a,b, residual total, left and right counts; then pairs, raw matches, matches after cheap bounds, ordered targets, first individual successes, both individual successes, joint successes and a spare zero. The ledger also includes the source digests, command, per-group completion lines and actual process exit status.

This lemma is independent of any earlier upper bound. Together with the size-118 small-route result (archive smallroute118.tar.gz, SHA-256 8f1de134c7d36c3207754c234223c0df895ffc4f694bbf0ffd58f96c05b40567) it shows that every 118-point cap has a projective 4-space containing at least 19 points: if not, the present lemma rules out the large solid forced by that result. This does **not** establish a global upper bound of 117.

The [preceding low-section exclusion](https://github.com/mxym/math/tree/977bec411913bbafca5c80ba271e1417ec586772/research/theory-2026-12-12/pg63-n118-large-section) and this lemma together force a 19-point-or-larger 4-space. See the [independent replay](INDEPENDENT-REPLAY.txt) and the [archive](marklow118.tar.gz), SHA-256 `a8b978a8b287bbd04897b99f26aa60511a275e81d7f112cb4c9efe134b7c6607`.
