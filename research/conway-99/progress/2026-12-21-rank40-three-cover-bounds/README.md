# Three whole-graph covering bounds at rank 40

Zhang, Yongxian

Let the Seidel rank over F7 of a hypothetical SRG(99,14,1,2) be 40. Write N for counts of actual oriented, signed-unit markings: both signs for neutral fields and only positive charge for 337. Then, without any family absence,

    N018 + N026 + N337 >= 373.

If 018 and 026 are absent graph-wide, N337 >= 4084. If 018 and 337 are absent graph-wide, N026 >= 7994. If instead 026 and 337 are absent, the first bound and evenness give N018 >= 374. None of these is a nonexistence statement or a bound in one prescribed maximal extension.

The exact right sides before rounding are respectively 560249/1503, 926979/227 and 447639/56. The previous 34 and 289 were actual counts *within each maximal extension*, not whole-graph improvements of the same type. Averaging them gave previous graph-wide 213 and 1807; a [native one-site join](../2026-12-21-rank40-native-337-bound/README.md) raised the second to 1874. Previously 660 eligible 026 per extension with no018/no337 gave 4125 graph-wide (and evenness gives 4126).

## Proof and reconstruction

Use the full 120-coordinate fixed-extension physical triple table in [the public all-rank three-color census](../2026-12-20-conway-allrank-three-color-census/README.md), averaged over all maximal extensions. Separately run the published `original_site_populations.calc(40,[],export=True)` in `unpublished-neighbor-sieve/shared-norm-18`. This is the graph-specific rank-40 two-cusp one-station table in 21 free coordinates. Write both in direct sum and equate:
* their physical affine unit;
* every W single-station orbit (172 rows), by identical graph incidence and translation normalization;
* all twelve normalized genuine counts and the four common shell totals W014, W123, W222 and W339.

One also normalizes the common affine unit to one. Equating repeated forms is harmless. The unrestricted equalities have rank 18 including the affine normalization. The eight-vector residue orbit factor converts each nonisotropic marked count in this averaged chart to graph-wide count by multiplying by P=7^((44−40)/2)+1=50. In particular N016, N018, N020, N024, N026, N121, N127 and N337 use 50 times their **genuine** W counts. The global G014 and G222 on the native side are **not** 50 times their W populations: on an isotropic class use 50W−49C.

Only four additional physical inequalities receive positive multipliers:
1. G222 >= G014: an oriented Fano labeling maps to its oriented Hoffman endpoint; the [Fano matching](../../marked-coset-shells/README.md) allows only one partner of that endpoint.
2. N121 <= 2772: at most two centered directions per physical edge, each yielding two true 121 fields (the [all-edge exclusion](../2026-12-21-all-rank-two-direction-cap/README.md), commit a31cbdae).
3. N121 <= 1386 + N024/2: every double occupied edge consumes its two different unoriented independent 024 companion lines, each usable at just one such edge. There are at most N024/2 such lines ([one-use companion theorem](../2026-12-21-orth121-independent024-price-one/README.md)).
4. N127 >= N016: the [physical oriented 016-to-127 injection](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md#every-oriented-norm-16-vector-gives-a-different-unit-labeling-of-type-127).

All four inequalities are unrestricted. In particular no rank-38 cap or Fano/016 mixed flag enters any witness. No step assumes symmetry of the graph, or that a fixed extension includes every physical marking.

`python3 verify.py` checks exactly all 142 homogeneous and affine coordinates of all three published identities including nonnegative multipliers. To verify all fixed-side primitive rows against the full independently published source, pass the concatenation of `census.part00` and `census.part01` (SHA256 f060510af3d8b321e4f47afc11afbf75e6586bb57ef31efc094044af069654fa) as first argument, or the enclosed original `allrank-trip-joint-reduced.json.gz`. To independently regenerate the original-side exact orbit coefficients too, pass the path to the repository's shared-norm-18 Python directory as second argument with its published dependencies installed. The archival code is not a numerical optimizer.
