# At least 2,355 distinct angle-six 016 pairs would be needed without 018, 026 or 121

Zhang, Yongxian

Assume rank 38, and assume the actual unit 018, actual unit 026 and genuine 121 are all absent. No absence of 024, 228, 230, Hoffman fields, or any other additional mark is required. Then the number b6 of **unordered pairs of distinct unoriented genuine 016 lines of absolute ordinary product six** must satisfy

    b6 ≥ 2,355.

This is an independent necessary condition. The estimate does not assume that angle six is forbidden, and it does not drop b6 from any geometric kernel. If the rank-free angle-six obstruction is available, combining it with this theorem excludes the **whole no-121 subcase** of the no-018/no-026 entry, not merely a no-024 or seven-colour corner.

We use the [full actual fourth-branch atlas](https://github.com/mxym/math/commit/8533df1d1b1efc037f188f712e34f75ec4658c94), with 513 full-entry profiles and 489 in the no-121 physical domain. Ordinary raw 026 equals its unit portion plus the independently known nonunit contribution from 121; the no-121 subcase therefore, and only therefore, may drop the entire raw 026. Inputs include the independent rank-free exclusion of angles eight and five and the prior norm-two residue kernel. The certificate actually uses none of the new seven-colour square-packing rows, no b6 equality, and no rank-42 restriction. It establishes, before the ceiling,

    b6 ≥ 2237216471645118470040511945904267724813790651216529639745972684072582004002051787891856126571353226179253234946934232609885561549065352581540893378677 /
          950053027989621629789157866258004615924336367875690341935053628833280026430213253655092749494393830458991036966934676329720200167760399879662159480

or approximately 2354.8332627. The 164 signed row multipliers are reproduced in all 221 original coordinates. The sign-free physical count is not multiplied by the two orientations of a line.

Run the check from this folder with the same six inputs as the preceding full-entry atlas:

    python3 -IBu verify.py ATLAS_DIR BASE_PY SCALAR_REPLAY_TAR ATLAS_PYTHON ACTUAL_FIELD_DIR TWO_SPHERES_DIR

The verifier rebuilds all needed geometry from the archived neighborhoods and checks the rational identity and integer ceiling directly. No optimizer is invoked in the proof.
