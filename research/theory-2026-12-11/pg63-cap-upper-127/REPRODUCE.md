# #090 upper bound 127: fixed audit manifest

This proof excludes size128 in PG(6,3), hence establishes only the upper bound 127. It does not assert that a 127-cap exists, and does not alter any earlier immutable/public snapshot. Main: [proof](README.md). The exact coordinate, coverage and fractional dual audit appendix is `2026-12-11-pg63-N128-upper127-audit-details.md`.

## Reproduction

Run the commands from this directory, preserving the dated UTF-8 filenames and bytes. The new bundle uses Python 3.10+ standard library and GNU C++17 on Linux for four elementary search helpers (as embedded sources, compiled with GNU g++/ld via memfd and popcount); no third-party solver or network is needed. Do not pass `-O` to Python. Run:
```sh
python3 2026-12-11-pg63-N128-verify-all.py --list
python3 2026-12-11-pg63-N128-verify-all.py --group foundation
python3 2026-12-11-pg63-N128-verify-all.py --group low
python3 2026-12-11-pg63-N128-verify-all.py --group high
```
The default runs all three groups. `--with-pinned-legacy` additionally reproduces the prior local finite inputs listed below, by copying their unchanged same-prefix files. Recommended to run the three groups in separate jobs, as the J9 catalogue fusion and Γ2 all-four-H47 pair loop dominate. Expected roughly 15–30 minutes on the observed fast single-thread case runs; actual CPU throttling can make it longer. The only primary-source assumptions are the geometric classifications listed explicitly in the proof (including Hill–Jones as cited by BEHS), plus the standard Griesmer bound. The older ambient bounds themselves are not imported.

## Actual closure status

Each new mathematical predicate was tested in complete author runs. In the final J9 branch, the first native pass covered all 155 actual shapes and 17,250 possible center-bank representatives per shape, exactly 2,673,750 physical center/shape combinations. There were exactly 18 retained centers in nine shapes; second-stage fresh enumeration of the true (C,D) options for every retained center completed with all None and exit0. The 155 distinct stage-one rows plus all 18 recoupled rows appear in the frozen author log. The optional redundant combined single-process replay of the final J9 source was started and has already regenerated all 155 shapes/17,250 centers; all numerical subclaims were previously studied in the two completed exact stages just described. The new high Δ source with final assertions has completed all five padded rows (plus the small (1,4)/(2,4) rows on separate processes). The r=5 pure-negative case reuses the pinned exact size22 obstruction. Two-slot menu tests used in preliminary max48 and other backup lines are not dependencies.

New local section results: intact Γ20/H46 98,876 B / 132,096,384 D; fixed Δ19/H46 114,308 / 2,739,973; fixed Γ19/H46 98,876 / 57,856,582; Δ19/H45 114,308 / 9,871,185. The native search discards a D domain wholesale only when one and the same compatible true translated signed Hill bank contains its entire domain together with B,C. A candidate non-Hill actual leaf must still obey every actual no9 cut, and for K19 also all no20 cuts, before being accepted; no such leaf survives. The only positive source threshold from former H48 pairing is its *classification* of no20/no9 H48 at fixed K19, not that pair solver's result.

No-bad20: all seven types, new Γ2 four-H47 685,035 raw pairs, 55,427 distinct hole computations, none; new K19 and K18 pointed two-H47 tests both complete. Original J and the complete-K19 auxiliary J* are not identified. Weighted Δ exception: pinned actual 171 triples, integer total108, per vertex ≤4. All Γ and remaining Δ shift/sign classes use 27 actual pairwise disjoint triples. The bounds are on total deletions, not universal 27 disjoint triples in Δ. No LP solver appears in verifiers.

## SHA-256 for new UTF-8 files

Prepend `2026-12-11-pg63-N128-` to every name below. The manifest itself is not a proof input.
```text
J9-quotient-verify.py fd20f0609fdeffedd939e9d76463ef2928c063fc86e0f52c9028b96ea8960ab7
J9-twoH47-K18-verify.py 02863682312b7bae384ba6623a07c5a7b0497a51e6e77e7a542194d606faa454
J9-twoH47-K19-verify.py 93691e393805d4c206642c16281b9d6a706017f28e6246bf1c1575a91c3dff92
bad20-verify.py c4b59feb411bdbf01cdc6c021da1c4b4893b98a55b9d62ece8aa21bdaa2f5e4b
Delta19-H45-verify.py 191bf3baebd99e55a909fb98c4e1cce0ccba54590186026b35b176ba2184150c
Gamma-four-match37-verify.py 5d123dff2646275abc6a0a909bca35c1bf9ee80ea604d07bb6921110d8addbb7
Gamma20-H46-verify.py e2aea9912a5a0304ab9e01d29ce2ee919e71234806029bb2cf5e3bad5c9d03b2
K19-H46-verify.py 0bfd4ab4f96c21b02c1f9d38d22e2a527c14a39f68ec30c51d390283391ba57a
Delta-match27-verify.py 0312469d645458d3a5d0ebd92f2f3f2489529c6f9d6570782cba2142536c41f9
Gamma-match27-verify.py 99cd408c2a1f4f40b596f0da785d69b49021e064a834695bd5de2423bd016699
J9-one-H47-coupled-verify.py 6b4474da46a4791211e61aac185b093285142c467d9193eccf06f9dd729fad86
delta-high-verify.py 66459c62ec686a8a8b8803e24231c7ad322f406fcd6d1d555e1b0267b33df569
author-exact-runlog-private.txt de650dfdc0dd8fbb702da0f46141cd49adbbc20053f1de3053e61a370133c36a
verify-all.py 5f5c60c8dda1556af4c1cf9ce71380853ec67a1178c586986a44e084952f6596
```

## SHA-256 for unchanged, already fixed local dependencies

Prepend only `2026-12-11-pg63-` to names below. The equivalent complete-K19 local proof additionally appeared in the older public upper133 package fixed at commit `55a41f4cdadd6f34f478eeeeb4a0d2ef4249403e`; the pinned local script is listed here as N131-dep-complete19.
```text
N129-no9-glue-verify.py 6d45d47be4296f82da324841887b2f7a60d614dabcb5ac6ae388fdef2a3d3a34
N130-bad20-verify.py e0ec46de47df94a7b3b19809b9c58327816a17c462ac0f3ba76af7d09dcfa977
N130-h46-special-verify.py a429248fecf138aa46aec726182baea9dad8cdeeae60fd2288625d23068195dc
N131-dep-complete19-verify.py d26e7303d258c9e9dbef8647f1ef3e5ae2b1405c3ac109905e47a35334cee291
N129-h46-balanced-verify.py c7f12eca032230d11d644d0669dba7098110eaf203af8074a52990e3b5626746
N129-h48-pair-k19-verify.py f2caf97861bc9a5d8c1a014aec6851edab86f21379e0deb570191fc29f8e8e5c
N130-h47-with-gamma20-verify.py 779e3af6263d2da25243cbf994294c142a272232d387695d556306a71b3f0eff
N131-h47-hill-classification-verify.py 548c56a17b71154aa2c1775982c13d6dbe65261c7df2fadb2bac73c72f1c51d6
N129-gamma-match26-verify.py e6441ec854501287e5e96e0c3d9b8594a747bebb958ee596ed78ec36ffe2bd81
N130-four-delta-hill-match37-verify.py bab4428f7a35a68b355376f595da6017a6ca5472e005deae8b3e32d65837f3ce
N130-h44-with-delta20-verify.py 0c3a2e5d4410a871df9f2cb5e433c1989f81cbded54f074fad36cc532da1ec82
N131-dep-match25-verify.py 43b09dc7246d7ea623e4283329ae40cf82a6c482316f4eccca31a58fb975bed5
N130-h45-with-delta20-verify.py 80843d9625f8a36b31f82926121b0d3d68570bcbb8fb8916248796509a02cb64
N131-h46-47-with-delta20-verify.py 0deeaf12e4a2dfea0a0b438b76ac38934144d9716ee4cb66ca58e9d35f4e1ed0
N131-h51-intact-delta-negative-verify.py cc1fa69532a692d1bc5b4b6d78373118ae49d4b100c2bca355d6777cb9c63696
```

## Optional legacy replay correction

The copy of `2026-12-11-pg63-N131-h51-intact-delta-negative-verify.py` in this bundle drops one unused, syntactically incomplete `CASES` line from the earlier attachment. Actual search statements are unchanged. The corrected `(5, 5, 22)` run exited 0: 2,544 orbits, 420,797 calls, zero survivors. The default replay and mathematical proof are unchanged. The [full J9 replay log](J9-fixed-full-replay.log) is also available.
