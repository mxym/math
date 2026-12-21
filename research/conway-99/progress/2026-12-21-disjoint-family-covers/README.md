# Disjoint three-family covers at rank 38 and the 337 alternative across ranks

Zhang, Yongxian · December 2026

Let the notation N_at denote actual oriented selected-field counts (for nonzero charge, use the positive-charge representative; for zero charge count both signs). No rank or symmetry is assumed unless specified. These are necessary populations, not constructions or an exclusion of the 99 graph.

## Two disjoint hits globally at rank 38

Every rank-38 candidate graph, whether or not 018, 026 or 337 fields are absent, satisfies

* N016+N024+N125 ≥ 273, and N024+N125+N127 ≥ 273;
* N018+N026+N337 ≥ 2473.

Thus the triples {016,024,125} and {018,026,337} are disjoint and must BOTH occur as hits: every graph has at least one type from each. The alternatives in either triple are not mutually exclusive. Nothing asserts that the two hits occur in the same extension. The two first rational bounds agree because of the native N127≥N016 conversion. The unconditional bounds N018+N020+N026+N230 ≥ 1525 and N018+N026+N121+N127 ≥ 6961 also hold.

**When rank 38 has no 018 or 026 anywhere in the graph**, two further disjoint pairs, {020,230} and {121,127}, each must be hit, with respective total populations ≥2612 and ≥6961. There is no hypothesis on the total number of selected types or on negative triangles. If also no 016 occurs, the three *disjoint* companion pairs {020,230}, {024,125}, {121,127} must all be hit, with total counts ≥2735, ≥19824, ≥6961, and N127+N226+N230 ≥143. The last implication allows the verified graph-wide capacity N121≤9738 (no 016 and no 018), not an assumption that only four selected types occur. Together with the existing ≥5-type theorem in the no018/no026 rank-38 branch, these constrain all larger supports.

## Fixed maximal extensions, without a rank assumption

Here each N means instead the actual *eligible* oriented population in this particular maximal determinant-49 extension H; no global absence is needed. Unconditionally N018+N020+N230+N337≥41. In particular if only 026 among the original three cover types can be present, 020 or 230 must additionally occur in this same H. If H has neither 018 nor 026, the following six integer lower bounds hold in that same H:
   
* 016+024+125 ≥25 and 024+125+127 ≥25;
* 020+024+230 ≥199 and 020+127+230 ≥11;
* 121+127+226 ≥180 and 121+127+230 ≥19.

For example, an H with neither 018/026 nor 121/127 must contain both 226 and 230; if instead 020/230 are absent it must contain both 024 and 127. These consequences cannot be inferred just by deleting colors from a graph-wide support.

## Replay and scope

Run `python3 verify.py` next to `exact.json.gz`. The 18 certificates use positive rational weights and the published ordinary rank-38 138-coordinate and fixed-H 115-coordinate three-mark transfer charts. The new supplemental rows, when used, are exactly negations of the explicitly absent eligible types or (only on the no016 subcase at rank 38) the physical 121 capacity 9738. No conditional raw-040 or negative-triangle shortcuts enter. The true oriented objective multiplier is 344 for whole-graph rank-38 populations, 8 at each fixed H. Every used rational row is included with its original native name, sparsely stored. The verifier checks all coordinates, signs, supplements, integer ceilings and native objective normalizations without a solver.

Archive conway99-disjoint-covers.tgz (121353 bytes, SHA256 dbc2f445312dec4bd9637285199bcba08579b415084ba077379be36a38f86643).
