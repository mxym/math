# Independent no125 seven-field exclusion: original spectrum and all excesses

Zhang, Yongxian

**Required geometric input:** no independent-shore 024 companion of an actual double 121 edge can simultaneously equal a signed sum/difference of two true 016s at angle 4. This artifact certifies the full spectral implication conditional on that separate nonoverlap theorem. The price itself makes no such assumption. The required geometric input has now been independently replayed and published as the [all-rank disjointness theorem](https://github.com/mxym/math/commit/fdfe30a85882f4523e520a0872d57d1c3a3dd17e). Thus the implication below gives a second complete exclusion of N=7. The first is the shorter [single-field D≤397 proof](https://github.com/mxym/math/commit/f35e5c5c7d73e719782c31302aab5b8218d63f8b).

Scope: fourth rank-38 branch with no true 125, both its remaining supports. Assuming exactly seven native genuine 123s, 60daeaee4fbb9f41ce4c2b794cc4ab455da472b6 and bdd996f6ff837b6965e907dcaac81c7275ab77f7 together exclude real centered rank at most five of those fields. All seven are perpendicular to every 016. From 6d66a198996bda3aaf3b768fcb363b6c2fbb7fb4 and the projective shell bound, the codimension of the real span of all 016s in the negative 44-space is at most six. It is therefore exactly six. Hence the real 016 frame has rank 38. Previous actual inventory bounds give 404≤D≤410 (including 45c7b97106c6aa7e73c3c43d6ed6afa4080848cd); all true native 123s have independent positives, so E=0.

There are at least g/2−693 physical double edges, with two independent 024 companions per edge. No companion is charged twice by dafb84f516f950034066e0b7d043719d2a689d7e. If the required geometric input holds, all those 024 companions are disjoint from the injective actual angle-four-pair range; thus b4≤L24−g+1386. This is an inventory of *unoriented* axes. Never deduct 2g or add 2L24.

The provided exact 221-coordinate price on the same original source chart as 49630a20aa0de29ef3030d2eae74f483a31f4d50 gives

    g−L24 >= −98236115/4872 − (46558/203)(D−404) + (9370525/4872)(N−7) + (184009/696) E.

Exactly 27 nonnegative and 18 signed multipliers are used. At D≥405 we can also use the earlier global prices for g/2−L24 and g−70N (49630a20aa0de29ef3030d2eae74f483a31f4d50 and d248be7dbd0306cb2e57b7a76a648d500af5b9b5). Add one half of the latter to the former at N=7,E=0. Take the larger bound at each D. Let e be the true excess of native projective buckets, z≤choose(e+1,2). The conditional upper and unconditional lower Q bounds from 628610c16d35291227a70b88b42783dc541d797f give

    196 e + (16D−14e)^2/(38−e) <= Q <= 448D + 392 choose(e+1,2) + 60D²/43 + 32(1386−(g−L24)).

Every e=0,...,37 is tested; e=38 would make all eigenvalues 14 and is excluded already by trace 16D. For each of the seven integer D the strict upper-minus-lower maximum is negative, attained at e=0, including −619038964/497553 at D=404. Consequently the geometric nonoverlap, now proved, excludes every N=7 possibility on the two supports; it does not exclude all smaller N, the whole fourth branch, or the graph.

Reproduce: python verify.py source.zip base.py replay.tar.gz joint.b64 H0-directory nine-verify.py (exact standard-library replay; certificate.json next to verify.py).

Independent cold replay passed all original coordinates and all seven D values at each of the 38 excess values.
