# The three nonzero-sum sections need six distinct width-44 companions

Author: Zhang, Yongxian.

## Conditional claim

Assume a cap of size 118 in PG(6,3), with maximum hyperplane width at most 46, maximum four-space width at most 19, no nine or more points on any solid **inside any hyperplane of width ≥45**, and **every** 19-cut pencil of the cap having widths 46,43,43,43. Suppose one hyperplane H is one of the three 46-sections of the centered-lift note in mxym/math bb4c686e98ef462296001ee55142e3e71d99908f, with nonzero sum T of its 72 normalized outside vectors. Neither global pencil balance nor the other hypotheses are claimed unconditionally.

On any of the 90 true 18-cuts of H, at most one other hyperplane of the pencil has width ≥44, and that companion, if present, has width exactly 44. By the centered-lift note there are at least **six distinct** such cuts and hence six distinct width-44 hyperplanes. In fact the only possible triples of companion widths are

    (41,42,43), (39,43,44), (40,42,44).

This makes **no assumption** about nine-point solids of the 44-companions and does not exclude them, any of the three sections, or an ambient 118-cap.

## Incidence and two candidate banks

The centered-lift note fixes the normalized outside vector sum T projectively. Every 18-cut of H has a normal p with p·T≠0. Since the three exterior counts n_i sum to 72 and n₁−n₂=p·T, their residues modulo three are all distinct. The companion widths are 18+n_i, sum 126, each ≤46, hence ≥34. The ten sorted triples appear at the start of VERIFICATION.txt. Call a companion high if it has width at least 44. Two high companions require at least one of them to have width ≥45.

Take any candidate companion H′ of width 45 or 46 on this true 18-cut K. Our use of the Hill classification comes specifically from *Local Hill containment down to 44 under the eight-point solid bound*, in mxym/math add49445486c2b428dcb3683525174fd72d747e7, component hill44 SHA256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490, especially the common coordinates section for up to three punctures. H and H′ both meet its solid hypothesis. Their Hill parents each meet the common four-space in twenty directions D, since the only possible parent widths are 11 and 20. The two deleted directions D∖K are the **only** directions that extend K singly while respecting the cap and eight-solid restrictions. This also is directly checked on each of the four final representatives by testing all 121 projective points. Hence both parents use the same twenty directions. Only the direction completion is being claimed unique, not a full Hill parent. Applying the intact classifier to H′ inside its own completed parent in these common coordinates puts its exterior labels in a signed translate of the same 36-list A. Neither missing direction is ever counted as an actual point.

Choose transverse vectors e and f for H and H′, changing f by a sign and a shear to absorb the translate. The actual banks are U⊂A of size 28 on e, B⊂A of size 27 or 28 on f, and unknown sets C and Z on e+f and e−f. The actual common direction set is K of size 18. No condition on C and Z belonging to a Hill parent is used. Every possible B is tested with U fixed. The other generators are normalized only **after** fixing these first two; the final tests include both orientations.

* H′ of width 45 cannot contain a 19-cut, since no width 45 occurs in a balanced 19-pencil. Its bank deletes nine of 36 and **each** of the 308 full width-20 normals must lose at least two actual points in all, counting the two known holes where incident.
* H′ of width 46 deletes eight and each such normal must lose at least one. There is an extra transverse test. Let n,n′ be ambient covectors defining H,H′, and S the sum of outer products of cap columns. This matrix is independent of representative signs. In coordinates with H at infinity, Sn=(T,0) up to scale, since 72≡0. Thus n′ᵀSn≠0 by p·T≠0. In coordinates with H′ at infinity, Sn′=(T′,0) up to scale. So the restriction of n to H′, the normal of the common 18-cut, evaluates **nontrivially** on T′. Every actual 19-cut normal of H′ vanishes on T′ by the assumed balance of all those pencils. Consequently the common-cut normal cannot belong to their span. This excludes full linear rank and may exclude some lower-rank rows as well. We test this exact necessary condition; the normalized common normal is the last unit row.

## Physical representatives

Use normalized projective vectors (first nonzero entry 1) in lexicographic order, with zero-based indices. The Hill list in six entries uses the ten indicated size-three supports and full-support vectors with an even number of ones. For each of Δ 9196161154, Γ 10813063441 and Γ 17735882888 in the previous note, reconstruct the list in the original Hill coordinates by inverting its change to the distinguished normal 000001 or 000111. In those chart coordinates delete the first point of the 20-list and the affine labels at the nine one-bits, bit 0 for the first sorted label. Call the ten omitted points L and the actual 46 points H.

The first and third charts give literally the same L and H on inversion. From the first to the third the coordinate change is

    (x₀,x₁,x₂,x₃,x₄,x₅) ↦ (x₀,x₁,x₂,x₄,x₅,x₃+x₄+x₅).

The first chart's distinguished 19-cut maps to normal index 1 in the third; the reverse distinguished cut maps to index 8 in the first. The verifier checks the whole Hill set, the holes, the actual points, both incidences, T and the complement quadratics of that note under this map. The complements are carried to one another with zero translation. The consequence used below is the same for all three translation classes.

In the original coordinates, atlas.py supplies explicit invertible matrices preserving H and L separately, checked on the actual points. A map G from normal j to normal r is certified by Gᵀp_r proportional to p_j. These projective maps extend to the ambient space, so checking all possible partners of a retained physical cut suffices. No completeness of the transformation group is required. Check the disjoint coverage in maps.json. The first and third charts share **one** 90-cut set partitioned as 36+36+18. The second chart is treated independently with a further 90 cuts. For each representative the transformation dropping the first nonzero position of the normalized cut covector, after normalization of nonzero evaluations to one, gives D and K at infinity and the two fixed lists A and U.

| Section group | Cut normal | Covered | Two hole indices in PG(4,3) | H45 | H46 before transverse test | H46 after |
|---|---:|---:|---|---:|---:|---:|
| First and third | 2 | 36 | 83,90 | 2 | 1,669,836 | 22 |
| First and third | 6 | 36 | 41,42 | 2 | 1,669,836 | 22 |
| First and third | 11 | 18 | 5,7 | 2 | 1,598,832 | 18 |
| Second | 1 | 90 | 11,12 | 2 | 1,669,836 | 22 |

In banks.cpp each 20-cut demand equals the total required loss less the already missing incidence in D∖K. Select the first deficient row and branch on the smallest eventual additional deleted position on that row, forbidding the earlier possibilities. A shortfall larger than the total remaining deletions or the available positions is impossible. When no demand is active branch on all remaining positions in increasing order. This partitions the valid sets. The full width-11 rows can never produce width 19. For H46, ordinary ternary elimination with the last index last detects membership of the last unit row by a pivot there. Two bit sets hold 1 and 2, and subtraction gives a one from (1,0),(0,2),(2,1), a two from (2,0),(0,1),(1,2). The Python replay also rechecks all 92 retained masks by ordinary coordinate sums and ordinary row ranks.

## Two opposite-bank tests

For fixed U,B the only possible domains are C⊆F₃⁵∖(U+B), Z⊆F₃⁵∖(U−B), by actual collinearities. In each domain, a true bank avoids pairs of difference direction in **K**, and avoids affine triples of zero sum. The recursive test maintains the corresponding conflict graph with earlier selections. Greedily taking mutually adjacent vertices (intersecting all their neighborhoods) partitions the current list into cliques; each permits at most one selection. A clique count below the remaining quota rejects. Otherwise split on a maximum-degree vertex: omit it, or include it, remove all its neighbors and add conflict edges y,z with y+z equal to the negative of that vertex. Both possibilities are searched until a quota is met or the domain is exhausted. A visit limit is an error, never a rejection. Separate bank tests are necessary, not sufficient, for simultaneous feasibility.

1. **Double high.** One of the two remaining banks must have at least 26 labels. Try both choices. All 92×2=184 tests fail. This part does not depend on the single-high tests.
2. **Single high at 45 or 46.** By the ten triples, the remaining ordered targets, including their reverses, are (24,20),(23,21) for H′=46 and (25,20),(23,22) for H′=45. For every one of 92×4=368 ordered choices at least one bank fails. If the first fails the second need not be tested.

It follows that any high companion at these cuts is a lone 44. The prior lift dichotomy, which used neither a double-high exclusion nor a single-high exclusion, now gives at least six such cuts. Any two yield distinct companions by intersection with H.

## Replay and provenance

Use CPython 3.10+ with assertions, and GNU C++17 with POPCNT for full mode.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

Short mode regenerates the geometric transfers, rechecks the 92 banks against the stored native outputs, and executes both opposite-bank tests. Full mode also recompiles and regenerates all four physical candidate lists and complete enumeration counts, comparing native output byte for byte. The first run used pilot.txt as raw output, with input and output hashes and actual exits in PILOT.log but **no** original source-header hash. Its auxiliary greedy pilot is not a proof dependency. The other three native runs include the source hash and original exits in bank-*.log. Original source is included and full replay resolves the first binding by direct comparison.

[Original archive](high14.tar.gz), SHA-256 `c0b04ec24e906e5055dba2179c41c026efe3895bcdfc493a858f4a02c7183350`. [Separate full replay](root-replay.log) regenerated and matched the stated certificates and checks.
