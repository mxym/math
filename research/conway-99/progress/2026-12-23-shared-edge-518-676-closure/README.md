# Two complete original labels 518 and 676

Zhang, Yongxian.

This is one more complete physical domain, in the existing final-seven rank-38 shared-dark-edge palette. It does not exclude all rank 38, nor even all other representatives in this marked case.

Run `OPENBLAS_NUM_THREADS=1 python hull.py 518 518.json`: all 24 restricted original boards are covered, 20 by nine grouped prices, two empty joint families, two grouped intervals and seven ordinary intervals. Exactly board IDs 0,15,18,21 remain.
- 518/18 was already closed by the stronger GF7-independent real projected kernel at immutable commit dcbc856a6089f4af81d3ea4927930ec22d968293; the 371 initial assignments leave 2 first-stage candidates, 1 third wing, 0 final extension.
- For the other three, run `OPENBLAS_NUM_THREADS=1 python wings.py 518/0` (or 518/15 or 518/21; no arguments checks all three). Full first-matching tickets by board: 25,147; 131,148; 91,266. Beyond these, the exact stage counts (surviving 38-site seeds, examined third-wing candidates, candidate tests sent to final extension) are respectively (1,767,116579,360), (349,139287,411), (31,11460,36). All end CLOSED. Every branch of every initial matching is counted; the 38 moment filter is used on boards 15 and 21 only for log reproducibility. Floating proposals require exact integer acceptance as in preceding wing packets.
- `python transfer.py` binds both labels to the same set of physical (2,2) domain IDs in the former 24,797-board atlas; hence 676 also closes. An isomorphism alone is not an exclusion.

The old board-reduction evidence is reused, not counted a second time in the 1108 tally. No scan of earlier solved row groups is required except where the user chooses to repeat a check.

Independent verification at publication: full hull of 24 boards and complete 518/676 transfer passed. The separately rerun wings 0 and 21 strictly closed with exact expected counts (1,767,116579,360) and (31,11460,36); wing 18 has the earlier separately verified stronger certificate. The original researcher fully closed wing 15 as logged; its full independent replay is still running. No full independent numerical replay of wing 15 is claimed. With the earlier 91/450 package, the public worker-certified tally for the marked catalogue is now 691/1,108 (417 labels, 319 equivalence domains remaining). Full internal replay tally remains 687 while both trailing heavy wings run.

Independent replay update: the final full wing 518/15 also closed with `RESULT 518 15 CLOSED [349, 139287, 411]`. Every required wing and both domains have now been independently fully checked; the previous 687 count increases to 689 with only the 91/450 trailing wing still replaying. Public worker-certified count remains 691.
