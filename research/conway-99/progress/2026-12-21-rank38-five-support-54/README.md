# Rank 38: only two five-family choices left on the 121/337 branch

Zhang, Yongxian

Assume 018 and 026 are absent **globally**, that positive-charge 121 and 337 occur, and that exactly five of the twelve selected types occur in a candidate rank-38 graph. The previous 0561ab7f reduced 56 possible extra triples to five. The new three integer-positive certificate values exclude **020/125/127, 024/127/230 and 125/127/230**, respectively. The only two unexcluded possibilities are
1. 016/121/127/230/337,
2. 020/024/121/127/337.

The reduction is not valid as stated for faces missing 121, nor is either remaining face known to be realized. The numbers in a certificate all count actual **graph-wide, oriented native populations**; there is no assumption that every positive family occurs in every maximal extension.

**Transferred physical rows.** In the graph-wide lattice notation G014 is the actual number of signed graph Fano vectors. The older published [three-angle Fano transfer](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md) says that among distinct unoriented Fano lines the only positive absolute products are 1,2,4. Their pair counts satisfy 2m1,2m2≤N024 and both 2m4≤N020 and m4≤3G230. Thus if no024 and either no020 or no230, all are pairwise orthogonal. Three orthogonal Fano lines are impossible (same source), so G014≤4. Separately the [Fano difference-packing theorem](../../unpublished-neighbor-sieve/shared-norm-18/fano-difference-packing.md) states 132N020≥7G014(G014−198); no020 yields G014≤198. These are unnormalized G014, not per-extension or projective counts.

For no024, opposite-parity directions cannot coexist at an edge. In the rank-free disjoint-cycle description their centered vectors z,w are orthogonal, supported on two disjoint signed dark six-cycles and wing half-signs. z±w are integral differences between actual charge-one fields (choose either reflection); they have 12 unit dark coordinates, 12 unit wing coordinates, and zero elsewhere. They are true oriented neutral norm 24. Thus each edge under no024 is monoparity. Its γ=C(m,2) same-parity pairs cost at most 2N020 globally by the established four-roots-per-independent norm-20-line cap 2ce90e2d/c11d43f7; each source pair yields one such target line, and N020 counts both signs. The tangent 2C(m,2)≥2jm−j(j+1), summed over 693 edges, yields j N121≤4N020+693j(j+1) (j≥1) since N121=2Σm. In particular no024 and no020 implies N121≤1386. Without no024 the earlier tangent with 1386j(j+1) remains valid.

**Exact static-row proofs.** In each of three certificates impose the listed A absences; the objective is the sum over C of true signed/oriented populations. The lower bound is strictly positive (respectively approximately 574.671, 233.258 and 839.498); on the candidate face C would be zero. The first uses 4−G014, the second 198−G014, and the third 4−G014 and the no024 monoparity tangent. All lower dual coefficients are strictly positive, all coordinates cancel, and the relevant additional row is constructed from the exact native coordinates. The reference station basis and its physical atom inequalities are unchanged from 0561ab7f. These three exclusions do not use the newer 6,802 cap.

**Remaining geometry.** Under the first face, exact lower bounds give N337≥65,684, N127≥123,406, and N016≥4,168 (from 45,838/11 and evenness). It also has N121≤1,386, N014≤4, and N016≤5,196 by the independent [rooted triple cap](../../unpublished-neighbor-sieve/shared-norm-18/norm16-four-good-bad.md). At least 16 distinct actual 337 fields have a common positive pair. Under the second face N337≥89,160 (1,694,026/19) and N121≥2,398, so at least 22 have a common positive pair. The second N337 bound uses the independently derived rank-free 6,802 cap. Neither concentration alone contradicts the graph.

Run python3 verify.py with its two gzip archives beside it (standard library; no floating optimization). The verifier replays the three exclusions and five positive bounds.

## Replay files

- `faces.json.gz` SHA-256: `29856676ab912d56d3e9129a03a2e23e03635c85e388884a386a52540c666bd9`.
- `floors.json.gz` SHA-256: `eee33e0c54a85d41e475e6624a84c25d39d224d894389fadf338358d30713c1e`.

The coordinate convention and earlier replay are in [the 51/56 checkpoint](../2026-12-21-rank38-five-support-51/README.md); the numerical binaries here store the exact selected rows, not solver output alone. The checker evaluates the rational combinations over all 138 coordinates.

### Rebuilding the station chart

The [portable station-atlas archive](station-atlas.tar.gz) contains the physical labels of all 4,066 original columns and the exact generation and elimination scripts. Its SHA-256 is `106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5`. Extract it into a scratch directory and follow its README to regenerate the three-station chart; the existing `verify.py` does not require that rebuild.

With `python-flint` installed, run `python3 verify-chart-provenance.py /path/to/rank38-135040-transfer-reduced.json.gz /path/to/atom-index.json.gz` from this certificate directory. The checker computes the exact change of basis to account for different free coordinates selected by elimination. A full regeneration was tested: all 5,156 original inequalities, 351 native forms, and 32 conditional expressions agreed after this change of basis. The selected certificate inputs then matched in both archives (217 and 234 ordinary chart rows; the additional analytic rows are checked by `verify.py`).
