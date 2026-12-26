# Three unconditional rank-38 stock inequalities for 016, 018 and 337

Zhang, Yongxian

On **all of rank 38**, let D and n be the numbers of actual *unoriented* true 016 and 018 lines, respectively, and B the number of actual positive-charge 337 fields. With no excluded color, no automorphism assumption, and with true and nonunit 026 unrestricted, the original-coordinate identities give simultaneously

    B + D + n ≥ 217,        B + 2D + n ≥ 414,       B + 36D + 19n ≥ 7550.

Thus for the three different two-absence specializations:

* Without 016 and 337, n≥414: at least 828 oriented genuine 018s.
* Without 018 and 337, D≥217: at least 434 oriented genuine 016s. A separate 221-column certificate in this same region yields T≥72,137 true unoriented 026s, or at least 144,274 oriented.
* Without both 016 and 018, B≥7550, irrespective of true 026.

The [December 21 forced-marking theorem](../2026-12-21-rank38-026-forced-marking-routes/README.md) already gave D≥44 and T≥69,427 without 018 or 337. In particular the qualitative exclusion of simultaneous no016/no018/no337 is **old**, not an additional newly excluded support face. The more recent [low-337 table](../2026-12-25-rank38-low-337-physical-pools/README.md) gives the earlier T≥70,576 in this specialization. What is supplied here is a cover with explicit whole-graph quantities and simultaneous positive tariffs, not a contradiction when one or more populations are large.

## Original ledger, without auxiliary bins

The proof uses the same pinned 221-coordinate rank-38 atlas and whole-rank inequalities as the [published two-absence pricing](https://github.com/mxym/math/commit/ef2cf8f44c6b0f7ee745a709dcfa4cfaae9b9116). Though actual 026 bin sizes were used during exploratory optimization, **none of their auxiliary columns or inequalities is needed in any of the four receipts here**. No absent-family equality is used in a.json, b.json or c.json. A physical uniform row used in all three is the raw 042 deficit with real 339 wedge and restored native Hoffman incidence [proof](https://github.com/mxym/math/commit/bbc6dccd94b6ede0a42d50cfa99b6581fe3a0d31); these hold without assuming 016 or 337 absent. The 022 true-box angular costs and finite projector kernel used in c.json are likewise [whole-rank rows](https://github.com/mxym/math/commit/4e002904a0ec40f98f701d2ccc48781f852c5dd1). The generator lists some older available rows with no nonzero multiplier; neither their number nor solver status is a step of a proof.

Only d.json imposes n=B=0. The 018-pair and mixed 016/018 pair inventories are then identically zero. The objective in d.json is T=G026/2−4g, not the raw cost-26 shell; g=G121 is not set to zero. The real 016-pair kernels and angle-five/eight exclusions used here are valid in all ranks/palettes. Each exact identity is a sum of nonnegative multiples of inequalities plus signed multiples of equalities. The strict rational intercepts are 216.707709…, 413.516539…, 7549.217048… and 72136.183178….

Replay with Python standard library, using the unchanged SHA-pinned original source.zip and base.py:

    python3 -I check.py source.zip base.py a.json
    python3 -I check.py source.zip base.py b.json
    python3 -I check.py source.zip base.py c.json
    python3 -I check.py source.zip base.py d.json

Independent cold replay: all four original 221-coordinate identities returned PASS, exact 97/101/105/127 rows and 47/52/56/67 positive inequalities, zero residual. Exit status 0.
