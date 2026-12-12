# A marked 20-cut exclusion at size 118

Author: Zhang, Yongxian.

**Proposition.** Let C be a cap of size 118 in PG(6,3) with no ten-point solid. Every projective 4-space containing a nine-point solid of C has at most nineteen points of C. This is a marked assertion only: it does not exclude unmarked 20-point sections, all nine-point solids, or 118-point caps. The no-ten-point-solid hypothesis is available separately at commit 9c7b21213266e25a8e82eb2ea91e4128d77532de (research/theory-2026-12-12/pg63-n118-no-ten-point-solid).

## 1. Geometric input, without any old numerical join

This package uses only the single-hyperplane geometry from the earlier component *No oversized four-space through a nine-point solid in a 119-cap*. The source bank119.py and its receipt banks119.txt are unchanged. The old line labelled PROFILES and all previous paired results are irrelevant. The new paired tests regenerate all quota profiles using **118**. No statement that every 119-cap has a certain property is applied to a cap of size 118.

Use J,K,H for sections of projective dimensions 3,4,5 respectively, with a suffix for their cap cardinalities. Coordinates use ternary vectors in lexicographic order, projective representatives with first nonzero entry one. The geometric input enumerates all 84,240 nine-caps of PG(3,3), each having a unique extension; they are equivalent to the zero set of x₀x₁+x₂²+x₃² minus (1,0,0,0). The stabilizer has order 288 in GL₄(3). A stripe of affine labels over J avoids differences in both signs of J and the affine third −x−y for each selected pair. Enumeration after translating a label to zero gives 59,706, 19,968, 3,682, 512 and 0 translation representatives at sizes 8 through 12. In particular K has size at most 20. For eleven labels the stabilizer leaves eight orbits; the first six give a K with a ten-solid, impossible here. Orbit 6 or 7 remains. These are true K20 models in five coordinates obtained by adjoining the respective labels at last coordinate 1 to J at last coordinate 0:

    6: 0 1 3 4 17 35 56 59 60 61 71
    7: 0 1 3 11 14 15 26 33 36 53 62

The geometric input enumerates H on each K. In H, labels (u,s)∈F₃⁵ at transverse coordinate one have index 3·index(u)+s. The three physical stripes B,C,D at s=0,1,2 can be ordered by decreasing size using a signed translation of (u,s); one may independently put B at its least translate. Each stripe follows the same internal rules as above; if A denotes the fixed eleven labels, C−B,D−C,B−D avoid A and each −b−c for b∈B,c∈C is excluded in D. The source uses the equivalent convention in which its third stripe is negated before encoding. Every size-49 extension is tested; none occurs. A larger extension would give one of size 49 by deleting outside K. Thus every H with such a K has width at most 48.

The full right list at each width 44–48 contains all these normalized rows. Left lists at widths 45–48 use verified projective automorphisms of K (2,880 and 36 respectively), followed by renormalization of the transverse vector. Every removed row is an actual image of a retained one, with disjoint orbit coverage checked by the generator. A common automorphism of K may be extended by two transverse vectors. After using one to reduce the first H, the second H can still be normalized by a signed translation of its own transverse labels independently. Nothing here permits applying a different automorphism of K on that second member.

## 2. Reflagging the leading hyperplane

Suppose some K20 contains a J9. Consider **all** triples (H,K,J) with this property in C. Maximize |H| over them. The four widths on any such K sum to 118+3·20=178, so this maximum h is at least 45. For the maximizers, consider every attainable left-list representation under a coordinate change. Choose the least pair (model number, zero-based index in its left list). These choices are nonempty by §1.

Two types of certificate may therefore remove a left row:

* J: two distinct projective normal indices in the six coordinates of H. Their intersection contains at least ten row points (counting the twenty fixed points too), contradicting the hypothesis.
* G: the index of a strictly earlier left row of the same width and the six columns, encoded as trit indices, of an invertible linear transformation on H taking the entire point set onto that earlier one projectively. The verifier constructs the span of the columns (729 vectors), compares all points, and specifically checks the pullback of the flag defined by last coordinate zero and by both last coordinates zero. Its actual sections have precisely the model K20 and marked J9. Since H is the same hyperplane, its width remains maximal. The earlier presentation is therefore attainable, contrary to minimality.

The map may change K and J. It extends linearly to the ambient space by adjoining one independent vector. For the **new** K, the other three hyperplanes still have width at most h by global maximality among the qualified triples. The second member on this new pencil therefore appears in the full right list in the new coordinates. In particular no earlier choice, local minimality test, or spectral cutoff is imposed on the right. These certificates use no claim of complete classification by the signature buckets employed to discover them; failure to find an explicit witness leaves the row in the search.

## 3. Certificate counts

    model  h   kept   J10   earlier GL(6,3)
    6     45     28     7              18
    7     45   1294    48            2273
    6     46      7     1               7
    7     46     82     3             260
    6     47      1     0               1
    7     47      8     0              16
    6     48      1     0               0
    7     48      0     0               0
    total      1421    59            2575

Each of the 4,055 left rows has one entry in flags.json, grouped by width in increasing order, then model 6 followed by model 7, then zero-based row index. [] means retained; ["J",i,j] supplies a pair of zero-based normal indices; ["G",a,b,c₁,…,c₆] supplies the earlier pair (a,b) and the six transformation columns. The four-space models are encoded without quotienting the fixed twenty points again. Row files concatenate one byte per exterior label and are checked against the geometric digests. All indices for unnormalized vectors use the most significant trit first.

## 4. The fresh 118-point tests

Write u≤v≤c≤h for the sorted widths on the resulting K. They have sum 178. There are exactly 47 profiles at widths between 20 and 48, with 13 different leading pairs (h,c). In particular, h≥45 and c≥44 (otherwise even 48+3·43<178). For each pair use **all** ordered residual sizes (s,t)=(u−20,v−20) and their reversals. Equivalently s+t=138−h−c and each lies between 158−h−2c and c−20 inclusive. In particular the extra pair (46,44) has s=t=24.

Work in the remaining two-dimensional quotient over K with the **unreduced right row first**: call the two lists L,R on (1,0),(0,1) respectively, of sizes c−20 and h−20. Let X,Y be the two unknown lists over (1,1),(1,−1). Then X avoids L+R and Y avoids L−R. Within either list differences in both signs of K are forbidden, as is the affine third −x−x′ of two distinct labels. Between lists x∈X and y∈Y are incompatible if −x−y∈L or y−x∈R: adding their quotient directions gives (−1,0) and subtracting the first from the second gives (0,1). These are necessary conditions in the full physical coordinate system.

The join calls the C++ solver embedded in bank119.py. It bounds availability by raw counts separately and in total, then sums residue counts truncated at eleven (each last-coordinate stripe is in a 4-space through J). A greedy partition into classes of mutually forbidden differences bounds the size in each list. A partially completed class of size d already loses d−1 places even counting unprocessed labels separately. The largest target is c−20. For each surviving ordered split, a second bound decreases the trial sizes within each residue until locally feasible or until their sum is too small. For exact individual feasibility, take the graph of *allowed* differences, color it into independent classes greedily, and branch on selected labels in reverse order. Prefix colors bound the size of a remaining clique. Restrict to neighbors of each selected label, removing affine thirds with earlier chosen labels. This includes any true selection. The memoization key is the entire candidate set and target, with the table reset at every call of mverify. For each trial passing on both shores, joint search branches on X, removing the two mixed bans from Y at every step and testing Y at the leaves.

Each GROUP specifies the two widths, actual row counts and SHA-256 digests (retained left and entire right) and the full ordered split list. Each TEST covers the Cartesian product of the retained left rows and the indicated half-open interval of the entire right list, with its byte digest. The zero-based counters include raw candidate pairs at 0, physical pairs separately feasible for some common split at 2, pairs passing the first inexpensive bounds at 3, ordered splits passing the stripe bound at 4, joint successes at 8 and ordered splits passing both individual tests at 9. A joint success aborts the run after printing the candidate. The complete 118-point runs deliberately do not use the sample mode.

The three tasks 6, 7hi, 7lo partition the range by model 6, model 7 at h≥46 and model 7 at h=45. The geometric list for model 7 at h=48 is empty. Among **382,566,446** placed row pairs in the 21 groups, model 7 has no jointly targeted individual passes and model 6 has 1,263 distinct individually feasible pairs at 1,386 ordered splits. No simultaneous choice survives, contradicting §2.

|model|h|c|retained left|full right|physical pairs|both individually|ordered passes|joint|
|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|6|48|48|1|30|30|3|9|0|
|6|48|47|1|1,170|1,170|117|234|0|
|6|48|46|1|10,692|10,692|1,026|1,026|0|
|6|48|45|1|96,252|96,252|0|0|0|
|6|48|44|1|854,112|854,112|0|0|0|
|6|47|47|1|1,170|1,170|117|117|0|
|6|47|46|1|10,692|10,692|0|0|0|
|6|47|45|1|96,252|96,252|0|0|0|
|6|47|44|1|854,112|854,112|0|0|0|
|6|46|46|7|10,692|74,844|0|0|0|
|6|46|45|7|96,252|673,764|0|0|0|
|6|46|44|7|854,112|5,978,784|0|0|0|
|6|45|45|28|96,252|2,695,056|0|0|0|
|7|47|47|8|1,024|8,192|0|0|0|
|7|47|46|8|17,016|136,128|0|0|0|
|7|47|45|8|171,456|1,371,648|0|0|0|
|7|47|44|8|1,470,942|11,767,536|0|0|0|
|7|46|46|82|17,016|1,395,312|0|0|0|
|7|46|45|82|171,456|14,059,392|0|0|0|
|7|46|44|82|1,470,942|120,617,244|0|0|0|
|7|45|45|1,294|171,456|221,864,064|0|0|0|

## 5. Independent two-color check of the individually feasible trials

Only four model-6 chunks have any trial passing both individual tests. The file individually-feasible.json gives all such trials in the form [h,c,original left index,absolute right index,X witness,Y witness]. Indexing is zero-based. The witnesses certify the two individual predicates, **not** joint feasibility. The capture script identify.py instruments just these four chunks, checks their full counter vectors and recovers the archived lists. The pure Python mixed.py checks each witness against the literal model, the first two bans above, the internal differences and every affine third. It compares the distinct pair and ordered split counts to the corresponding counters. The three necessary right byte intervals are included and checked against the original digests; one interval serves twice.

For a different, independent joint obstruction, **swap axes**. Now write L′=R, R′=L, X′=X, Y′=−Y. Take all available labels outside L′+R′ on the first shore and all outside L′−R′ on the second. Each vertex is a **colored** label (shore, index); an index occurring twice does not on its own create a conflict. In a single graph on this disjoint union, join two vertices on the same shore if their difference belongs to ±K. Join a first-shore x and second-shore y if −x−y∈L′ or y−x∈R′. Consequently an actual simultaneous choice is an independent set of this one graph (even after forgetting the internal affine thirds). Partition the graph greedily into disjoint cliques, then verify every within-clique conflict directly and equality of the covered set with the whole two-shore vertex set. Every independent set takes at most one vertex per clique. The maximum numbers of cliques **over the physical pairs of each row** are below the required combined cardinalities; these are upper bounds for the two-color independent set, not sums of separate capacity estimates.

|h|c|physical pairs|ordered splits|max cliques|required total|
|--:|--:|--:|--:|--:|--:|
|48|48|3|9|31|42|
|48|47|117|234|35|43|
|48|46|1,026|1,026|39|44|
|47|47|117|117|34|44|

## Reproduction

With assertions enabled, Python 3.10+:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

This checks all reflagging witnesses, the partition, the raw source and terminal hashes, exact target lists, coverage of the right intervals, all saved individual witnesses and the independent mixed conflict proof. The short verification authenticates full-run receipts; it does not repeat all searches. For full regeneration on Linux x86-64 with GNU C++17, ld, POPCNT and executable memfd support:

    python3 -B -S -u verify.py --full

This regenerates all geometric banks, checks literal row and chunk bytes, and reruns the joins in order, comparing every line to the transcripts. The archive omits the large right banks; --geometry regenerates the banks and checks their bytes without the long joins, and --data checks already regenerated banks. The command python3 -B -S -u identify.py --memfd can be run after regenerating the banks to repeat just the witness extraction. The flag witness discovery script discover.py is optional: the checks of flags.json prove everything needed from it. Running from this directory is required.

The independently reproduced [full replay](INDEPENDENT-REPLAY.txt) checks all 21 groups and the joint obstruction. The [archive](jbig118.tar.gz) has SHA-256 `a2f7908e66cb983840cf9f14f969e6d63aab7678e06845d7a5fa1424fed0eb8c`.
