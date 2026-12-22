# Fixed nonnative Hoffman axis: a 337 incidence inequality with three actual population terms

Zhang, Yongxian

Work on the rank-38 terminal six-family face. Let C be any actual 22-coclique whose original residual line τ is nonzero. Write G^τ_(a,t) for the old physical fields of charge a, raw squared norm t with original residue in τ⊥, as in the [quasi-40 theorem](../2026-12-22-rank38-quasi40-nonnative-Hoffman/README.md). This is a subset of the actual global G, not a generic rank-40 graph count. Let A(C) count positive-charge true (3,37) fields b with b(C)=−5. All such b are in the restricted inventory and give fixed-normal bin s=(−b(C)−12)/7=−1; every raw (3,37) in this bin is true on this face. Then every such C satisfies

    95 A(C) + 2960 G^τ_(1,23) + 105 G^τ_(2,22) + 467 G^τ_(0,14) ≥ 843754.

No high-B condition, H=0, prescribed number of distance-eleven neighbors, or special number of cocliques on τ is required for this inequality. The neutral (0,14) shelf uses both orientations. The two positive-charge shelves and A(C) do not double their sign counts. This is not a new upper bound on G337.

## Certificate and scope

Use the 296 coordinates of the published quasi-40 argument, its 139-coordinate physical rank-40 atlas, and exactly its existing harmonic, marginal and nonnegative rows. No solver output or new geometric hypothesis enters the check. The new affine functional divided by 95, combined with 31 strictly positive multiples of the old nonpositive rows, differs from 843754/95 by a linear combination of 139 old equality rows. The verifier checks every coordinate and the constant in rational arithmetic. The trial restriction G^τ_(0,14)=0 has been eliminated: its coefficient is −467/95 in the equality certificate before paying the term explicitly. Likewise the trial upper caps 102,107 have been replaced by the actual variable populations. The 31 retained inequalities are all from the unconditional original fixed-C cone.

Run with standard Python only:
`python3 verify.py ../2026-12-22-rank38-quasi40-nonnative-Hoffman/verify.py /path/to/high-atlas/rank40.json.gz`.
Prior script SHA-256: 0b4764367c65bc5021d6c31d8ea6a1718e98258ba9dfca9085ef4909d1a84509; unchanged public atlas gzip SHA-256: 2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4.

## Counting actual objects

Because G^τ≤G separately for all three types, when G014=0, G123≤112 and G222≤111, the first bound gives A(C)≥ceil(500579/95)=5270. These three caps, and G222≥88, are available on the H=0,Q=1,T=E=0 subface for 100229≤G337≤100260 ([exact shell bounds](../2026-12-22-terminal-six-high-band-Hoffman-degree/README.md)). H=0 means all actual cocliques are nonnative. Counting physical flags (C,b) and using the proved inverse multiplicity at most three for w=b−1_C ([inverse theorem](../2026-12-22-favorable569-three-inverses.md), requiring G014=0) yields at least ceil(5270·88/3)=154587 distinct actual (5,69) fields with the narrow independent-double shape. No two τ axes are being added as disjoint; the bounded inverse multiplicity is used explicitly. The p=0 improvement ([five-double refinement](../2026-12-22-569-three-inverse-caps/README.md)) may be added if the source is split by type but is not needed for this total.

With the tighter *conditional* G014=0,G123≤102,G222≤107, one gets A(C)≥ceil(530599/95)=5586. If moreover H=0 and G222≥91, at least 169442 distinct narrow outputs are necessary. Both cases concern genuine objects, not just incidence capacities of abstract neighboring lattices.
