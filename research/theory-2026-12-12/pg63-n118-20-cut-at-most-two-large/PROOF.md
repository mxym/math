# Three large hyperplanes on an intact 20-cut at size 118

Author: Zhang, Yongxian.

**Conditional result.** Let C be a 118-cap in PG(6,3). A solid is a projective 3-space, a cut is a 4-space section, and a hyperplane is large if it contains at least 44 cap points. Write

* G: there exists a cut of size at least 19;
* L: every large hyperplane contains at most eight cap points on each of its solids.

Under G and L, **each 20-cut has at most two large pencil members**. In particular if the maximum hyperplane width h is at most 46, the only possible widths around a 20-cut are 46,46,43,43. This does **not** exclude this last profile. G alone neither implies L nor requires the existence of a 20-cut. The result about a specified 20-cut needs only L. Neither the case of some large hyperplane containing a nine-solid, nor the whole 118-cap question, is settled here.

The new finite computation concerns the two **unequal** triples of exterior sizes 27,24,24 and 26,25,24 in the Delta chart. The assembly below states all the other inputs separately. The computations on a single 43-point example in MOMENTS.md are independent diagnostics, not used in the exclusion.

## 1. Common coordinates and exact size reduction

At an intact 20-cut K the four pencil widths total 118+3·20=178. Some member is large, so K is internally free of nine-solids by L. The local transfers in [C] put K in the Delta or Gamma chart, once for all four members. For each large member the same file's threshold results apply: take subsets retaining K of size 43 in Delta, 44 in Gamma. Each such subset is internally free of nine-solids **in this member** by L. No absence of other intact 20-cuts is needed. Signed translates of the chart's 36-set that differ intersect in fewer than 22 labels, so exchanging one exterior label at a time gives the same signed parent throughout each member. The threshold subsets are connected by these exchanges, and all labels belong to some subset. This does not classify an arbitrary width-43 member under L. We use no size-120 or size-119 ambient quota from [C].

Each bank is the set of labels on one ray in the two-dimensional quotient by the common vector cut V=F₃⁵. The four banks total 98 labels. Four large members would have 144−98=46 deletions from four signed parents, contrary to the pure four-bank bound of at least 48 in [F]. Now suppose there are exactly three large members. They each contain at least 24 labels, and total at least 75 since the fourth contains at most 23. This argument does not yet assume a point on the fourth ray.

* **Gamma.** The three banks lose at most 33 labels in total, at most 12 individually. The Gamma check in [P] (gamma33.py, gamma33.txt) has **zero three-bank cover leaves**, on all nine sign/shift orbits. Thus even before imposing a fourth label there is no such triple. The sign normalization there puts two equal dependency coefficients first; the deletion bounds are symmetric, not tied to that choice.
* **Delta.** In §2 we certify eleven vertex-disjoint forbidden triples across the three parents for every sign and shift. Therefore at least eleven labels are missing and at most 97 present. The fourth bank is nonempty. Trim arbitrary labels one by one from a bank still larger than 24 until the three total exactly 75. After sorting the sizes, their excesses over 24 partition 3. Thus the possibilities are 27,24,24; 26,25,24; 25,25,25. Retaining the entire fourth bank, in each case we have a contradiction:
    * For the first two sizes, §§2–4 directly exclude even one fourth label.
    * For 25,25,25 use [Z] and [P]. With the orientation in §2 the three quotient vectors sum to zero. If the signs agree, reverse all three as necessary to put labels in translates of the **same** A; the three directions still sum to zero, so [Z] applies. With one exceptional sign, make the majority positive by simultaneous reversal as needed. Reverse just the exceptional vector to obtain directions u,v,u+v with positive-parent labels; [P] applies. Both finite lemmas admit arbitrary offsets in the common coordinates and forbid any fourth label, not just labels in a classified bank. Their six-coordinate Hill supports and normal 000001 give exactly the Delta set used here. The 25,25,25 case is not counted among the 72 new cases.

This proves the stated at-most-two result without a restriction on h. For h≤46, the sum 178 is exactly 46+46+43+43, forcing all four equalities in this upper estimate.

## 2. Signs, shifts and eleven disjoint triples

Normalize a projective vector by its first nonzero entry. Use the Hill cap in F₃⁶ with supports 123,124,245,345,135,146,156,236,256,346 or full support with an even number of entries 1. The cap and the Delta split are checked directly. Keep the 20 directions on the last-coordinate kernel; for the other 36 scale their last coordinate to 1, delete it and call the five-coordinate list A. Indices in A use the original lexicographic order of the normalized six-vectors; labels in V use base-three integers in most significant trit order.

Let the fourth quotient ray have representative (1,0). Use (t,1) for t=0,1,2 on the other rays. We may order their bank sizes: every permutation of 0,1,2 is t↦st+c with s=±1, which is a linear change of the two quotient coordinates preserving the fourth ray. Do not permute the signs independently of the banks. Relative to these representatives, each large bank sits in a translate of ±A. Negating the five-coordinate space simultaneously preserves K projectively and can make the majority of signs positive. The exceptional sign index e is either absent (−1), or one of 0,1,2. **All three placements are checked**, including when the quotas are unequal.

A shear x↦x+u·x₇+v·x₆ allows the shifts of banks 0 and 1 to be set to zero; it bijects the possible fourth labels. Write the remaining shift as −q. Thus, for signed lists Dₜ (A except for −A where t=e), the physical parent lists are

    M₀=D₀,     M₁=D₁,     M₂=D₂−q.

An edge (i,j,k) is forbidden when D₀[i]+D₁[j]+D₂[k]=q: the sum of the three corresponding physical vectors is zero. All original shifts are allowed. The two linear maps with columns (9,81,1,27,3) and (162,54,9,3,1) in label notation preserve A and K and commute with both signs. Each sends q to its linear image, preserving the entire incidence problem and the number of admissible fourth labels. geometry.py verifies both on the full chart and partitions all 243 shifts into disjoint closed orbits:

| Representative | 0 | 1 | 4 | 12 | 13 | 37 | 40 | 121 | 122 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Size | 1 | 10 | 20 | 20 | 40 | 40 | 80 | 16 | 16 |

For each of the 36 keys q:e, packing.json records eleven edges as triples of zero-based indices. The checker tests the physical vector sum and requires eleven distinct indices **in each bank**. No selection from the three parents avoiding all edges can lose fewer than eleven labels.

## 3. Exhausting the two unequal quotas

For target sizes (n₀,n₁,n₂), generate.py constructs the edge list from the physical labels and independently checks it by the full 36³ trit equation for each q:e. For q=0 and no exceptional sign, the diagonal alone needs 36 deletions, so the row is closed directly. Otherwise triple.cpp selects or skips first-bank vertices until exactly n₀ have been selected. The maintained graph on banks 1 and 2 consists of all pairs forbidden by the selected vertices. A given pair determines at most one first vertex, checked explicitly, so undoing a selection by removing its edges is exact.

At most 72−n₁−n₂ vertices can be deleted from this graph. A matching of one more edge thus precludes the branch. The native routine checks actual edges and distinct endpoints whenever it takes this cut. An unsuccessful matching search removes nothing. Once the first set is complete, branch on including a second-bank vertex (banning its neighbors) or skipping it. More than 36−n₂ bans or 36−n₁ skips is impossible. When no undecided vertex has an available neighbor, save a box containing the first selection, all included or undecided second vertices, and all unbanned third vertices. This is a cover by boxes, not necessarily a partition. Every feasible selection follows such a path; the exact subsets of the last two lists are expanded in Python, with each box checked against all forbidden edges. Duplicate physical rows are removed only after expansion.

| q | e | sizes | boxes | expansions | distinct ordered rows |
|---:|---:|---|---:|---:|---:|
| 12 | −1 | 27,24,24 | 2 | 2 | 2 |
| 40 | −1 | 27,24,24 | 458 | 27,530 | 23,746 |
| 40 | −1 | 26,25,24 | 1,200 | 32,843 | 30,199 |

These are the only nonempty rows. For both quotas every single-negative placement gives zero on all nine orbits (54 cases). For no exceptional sign the empty orbits are 0,1,4,13,37,121,122 at 27,24,24 and 0,1,4,12,13,37,121,122 at 26,25,24 (15 more). GENERATION.txt lists all 72 cases in the order q, three quotas, exceptional index, edges, search nodes, complete first selections examined, boxes, expansions, distinct rows. The two diagonal rows record no native nodes. As a sign control for **each** exceptional position, the same code recovers the unique expected q=13, 25,25,25 physical triple from the opposite orientation in [P] (opposite.json). The full 95-point cap on that triple and the intact 20-cut is checked, not merely the integer counts.

## 4. Physical fourth labels

For each of the 53,947 distinct ordered rows at these representatives, let B₀,B₁,B₂ be the physical banks (including −q on the last). In characteristic three the differences of successive quotient vectors are all (1,0), in cyclic order. Therefore any fourth label must avoid

    (B₁−B₀) ∪ (B₂−B₁) ∪ (B₀−B₂).

Every such union equals V. The three physical-*.bin files are independent of the search format: a row consists of exactly 75 unsigned bytes, giving the sorted actual labels of B₀, B₁, B₂ consecutively. The file gives q and the size n₀ in its name; n₂=24, n₁=51−n₀. Rows are sorted lexicographically. physical.py checks order, counts, signs and translations, absence of forbidden triples and all 243 fourth labels directly from the raw lists. Individual banks plus K are caps by the original Hill chart, signed translation and taking subsets. The only additional possible collinearities among these three banks are the three-ray triples tested above. For sample rows and all opposite controls the 95 points are also checked directly. This part does not require a compiler.

## Verification

Use CPython 3.10+ with assertions enabled. The generator additionally needs Linux, GNU C++17 and memfd. From the extracted directory:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

The short command binds all source and data receipts, checks the 72-case ledger, recomputes the orbits and disjoint witnesses, verifies a literal row from each nonempty group and the single-J positive control. The full command also regenerates the complete ordered lists from the signed graph, recomputes every fourth-label union, and replays the separate three-gate comparison, matching the logs. To reproduce one component run generate.py, physical.py or compare.py instead. generate.py with --produce additionally writes any missing raw files and otherwise compares them byte for byte. The older packets invoked below are inputs, not rerun here.

## Fixed inputs in mxym/math

* [C] commoncut, commit add49445486c2b428dcb3683525174fd72d747e7, SHA256 15d4824fdeabfa919f0cdb485febafe6e968157cc1747baddf3fb0fbf88274e9. See its SOURCES.txt for the local threshold classifiers. Only the intact 20-case local transfers, classifiers and single exchanges are used.
* [F] signed119, same commit, SHA256 15ed61d2074ef89f1daad966a9391e76da7c31a6ab003f7a04066d3b61ec6b8b. Only the unrestricted four-bank loss ≥48 is used.
* [Z] three118 in the small-section bundle at 977bec411913bbafca5c80ba271e1417ec586772, SHA256 c66da2d689a74e299ecfe3856f2be820a5e2a3480f2fcc3a8506f010db0dbc9d. Only the common-model zero-sum triple lemma is used.
* [P] plus118, commit 663a631e09854871db211dbb897790aa8e10d831, SHA256 ca64ee755f574e93316e6728452b1a80f5b46af3e28a8472a54985bef462a55d. The opposite-orientation triple lemma and the Gamma loss-33 check are used.
