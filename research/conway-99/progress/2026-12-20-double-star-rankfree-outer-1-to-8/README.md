# Rank-free double-star gluing: two fixed skeletons, outer matches 1 through 8

Research progress, 2026-12-20. Zhang, Yongxian.

This extends the published outer=0 calculation ([proof and code](https://github.com/mxym/math/commit/1837bc9)) . The only skeletons are #33279, #33287. The two 3-point groups common to the core furnish 3! x 3!=36 possible outer bijections. Their order is 6i+j, using the lexicographic permutations of the two *ordered* triple groups read from the input. For each outer, the remaining nine sites are glued in any of 9! ways and 64 private-to-private adjacency bits range over all possibilities with only necessary structural and projector constraints. Neither a global mod-seven rank restriction nor an automorphism is imposed. This supplement certifies **only** outer indices 1,...,8, not 9 through 35. With outer=0 these cover nine of 36. No graph-existence claim.
Each of 16 cases covers [0,362880) exactly, with 252 contiguous ranges of length 1440. In each interval the combination DFS uses common-neighbor budgets, projection minor sign/square checks, and when needed the 48th vertex obstruction (as documented at the prior commit). There were 5,806,080 new assignments of the nine indices before the binary private gluing choices; zero unresolved private gluings. These are labeled assignments, not necessarily graph isomorphism classes. The files contain all sixteen aggregate signatures and SHA256 of every raw interval report, as well as its entire terminal counter line. No timeouts used as deductions.
Unpack the companion archive, SHA-256 `04a979a8af655c0ba12b7ce89fd729532380a56ec64f45784632380317f3dc02`. Run with C++17 and GMP:

```sh
  c++ -O3 -std=c++17 rankfree-glue-all.cpp -lgmpxx -lgmp -o rankfree-glue-all
  python verify-outer1to8.py
```

The verifier runs every interval from the frozen matrices and checks raw report hashes byte-for-byte and terminal counters. Use --manifest-only for the independent endpoint/scope/coverage/hash aggregation checks without repeating the graph DFS.
