# Upper-123 certification correction (v2)

The earlier snapshot is superseded. This package repairs the high-section calculation for N=124.

## Replace the triangle paragraph and the one raw row
The explicit invalid premise is in the original proof's final high intervals paragraph, from “Each selected disjoint genuine P2/diagonal forbidden triangle” onward. Keep true external widths capped at22 and their required physical total 32+r+s. In the positive shore e1+e2, exact free diagonal positions number |R∪S|=r+s−|R∩S|; add p actual unlocked non-diagonal positions. In the other shore the 40 old points occur in 20 incompatible direction pairs, so its cap can contain at most 20 old positions, plus n actual extra unlocked positions. Therefore total≤20+r+s+p+n−|R∩S|, so p+n−|R∩S|≥12 is necessary. No extra positive loss is assumed. When padding S only with fresh positions outside R, its overlap stays fixed and both actual hole sets and raw score are monotone; request the smallest original actual target, not a threshold for the inflated padded shape.

A center a_i+a_j can be free while one of its endpoint diagonals is not. The independent [counterexample verifier](https://github.com/mxym/math/blob/fc7165dffa83000e0f07da0bbee8ac45f175c9d4/research/theory-2026-12-11/pg63-cap-upper-124/P2-pruning-counterexample.py) verifies R=S={16} and the actual 6-point positive cap, refuting the old local bound5. It is not a 124-cap or evidence an actual 124-cap exists.

The original N124 schedule had 18 union entries (including five mid0), 2 colex and 3 large negative. With no P2 credit, original raw-only (3,5,0) now genuinely triggers the no-raw-hits assertion (record preserved below); a raw hit is not a geometric survivor. Replace this one entry by (3,5,38), because the interval s=3..5 has minimum real target 32+3+3=38 with r=3. This exact physical check runs all 66 r3 left orbits (weight7140), finds 762 relaxed hits and zero independent true successes. Additionally the true cases (3,3,38), (3,4,39), and (3,5,40) all separately exit0, so this repaired interval has an unpadded exact verification too. The other four raw-only rows still satisfy their original postconditions without the P2 charge. All unchanged higher/normalization predicates remain scoped as before.

## Source diff and CLI
Replace the two small drivers with -P2disabled-v2 names. Byte comparison verifies both new sources differ in SHA and neither has `lose++`; exactly one C++ line replaced in each:
```diff
-  for(int i=0;i<40;i++)if(!(edgeends[i]&used) && !(edgereq[i]&~Z)){used|=edgeends[i];lose++;}
+  ; /* P2 loss disabled: the center can be free without both diagonals. */
```
The extant initialization lose=0 now remains zero throughout; no new assumption. Invoke Python 3.12.16 with assertions, native GNU g++14.2.0/GNU ld2.44 x86_64 Linux, as `python3 <name> --memfd r s target [lo hi]`. Run first 18 rows with union, last2 with colex; program high-large-negative-verify.py is not affected, and its three original jobs are untouched: --memfd (5,7), (6,6,0,1000), (6,6,1000,50000). Earlier obsolete attempted patch files -no-P2loss are byte copies of old and explicitly not used.

## Actual source-bound terminal table
Every one of these 20 amended schedule receipts is an actual exit0 and has the relevant repaired source SHA as line1. The two r4/s8 shards cover [0,444), physical weight25,485+33,420=58,905; aggregated orbits / tight / leaves / hits are 444 / 6981281 / 27765772 / 26687216. Rows reaching their physical thresholds run the exact independent affine cap tests. True raw-only entries rely on valid raw/physical upper postconditions; they do not claim to enumerate nonexistent affine survivors. The original raw failure is recorded separately from true successes.
| Args | Left orbits | Left weight | Tight | Leaves | Hits | True |
|---|---:|---:|---:|---:|---:|---:|
| 0,7,0 | 1 | 1 | 697 | 0 | 0 | 0 |
| 0,9,40 | 1 | 1 | 18305 | 37600 | 37600 | 0 |
| 0,12,42 | 1 | 1 | 45569 | 11686810 | 8873485 | 0 |
| 1,5,0 | 2 | 36 | 34 | 0 | 0 | 0 |
| 1,7,39 | 2 | 36 | 1484 | 85 | 85 | 0 |
| 1,9,41 | 2 | 36 | 42001 | 130460 | 128990 | 0 |
| 1,11,43 | 2 | 36 | 86771 | 6166433 | 4878074 | 0 |
| 2,5,0 | 11 | 630 | 554 | 0 | 0 | 0 |
| 2,6,40 | 11 | 630 | 1933 | 64 | 64 | 0 |
| 2,8,41 | 11 | 630 | 98828 | 108846 | 108447 | 0 |
| 2,10,43 | 11 | 630 | 451345 | 7329356 | 6496247 | 0 |
| 3,5,38 | 66 | 7140 | 5329 | 762 | 762 | 0 |
| 3,7,41 | 66 | 7140 | 166945 | 128602 | 127910 | 0 |
| 3,9,43 | 66 | 7140 | 2038589 | 13688882 | 13310676 | 0 |
| 4,5,0 | 444 | 58905 | 62665 | 27718 | 27046 | 0 |
| 4,6,42 | 444 | 58905 | 262161 | 194729 | 189437 | 0 |
| 4,8,43,0,200 | 200 | 25485 | 2624138 | 2826985 | 2669969 | 0 |
| 4,8,43,200,444 | 244 | 33420 | 4357143 | 24938787 | 24017247 | 0 |
| 5,5,42 | 2544 | 376992 | 348231 | 257774 | 249436 | 0 |
| 5,6,43 | 2544 | 376992 | 2324288 | 3013670 | 2854957 | 0 |

One optional diagnostic receipt (3,5,0) intentionally fails exit1; three explicitly scoped (3,3,38),(3,4,39),(3,5,40) supporting receipts each exit0. Scope statement before substitution remains a list of exactly 18 union, 2 colex, 3 independently unaffected large checks.

## SHA-256 of exact UTF-8
```
79e8977a834a74db5b92b65defe14a9ae7e41dfd7f155cd0512b280c998cb7db 2026-12-11-pg63-N124-high-small-fractional-union-verify.py
22aa78be72a557c0586e01053331d0d73450aa6d5c2aa477e421b4d28bff1267 2026-12-11-pg63-N124-high-small-fractional-union-P2disabled-v2-verify.py
46d7a41043ced3df0d0694985e388c59a2cd436e9fe13bd4b79e7848548299fb 2026-12-11-pg63-N124-high-small-fractional-colex-verify.py
648c6c7bd451213e1fca5c56d450301020981aad7bded4ee23b460ddc76060c6 2026-12-11-pg63-N124-high-small-fractional-colex-P2disabled-v2-verify.py
8e4b6858c32a71efe821818dc895774e4aad62ed041ca3d4931c2be8949f7da5 2026-12-11-pg63-N124-high-v2-safe-0-7-0-runlog.txt
75b8dc8282872a41f2bcb4bf95724cabd6d9e20b525300bcf34361c2c90c299a 2026-12-11-pg63-N124-high-v2-safe-0-9-40-runlog.txt
2d8597ea73df61fc17642fb2c461645d383f8c6b211694d5ac3a22cedae691f2 2026-12-11-pg63-N124-high-v2-safe-0-12-42-runlog.txt
3423df5a08bb6f5a144c2125c2c9995732caca0de41322e98060fcab5fa6912a 2026-12-11-pg63-N124-high-v2-safe-1-5-0-runlog.txt
715831c64baf4b7201d6453144d3983fcc387c4fe790d15f0202d9ef4c7f33c4 2026-12-11-pg63-N124-high-v2-safe-1-7-39-runlog.txt
8cce9373e30c557bb3f539a5d09dcacd76a32bb64828accf2a0acfb6151236e8 2026-12-11-pg63-N124-high-v2-safe-1-9-41-runlog.txt
5611509d910dd58414f42ad5ba6367be21e569d8e649e985c882476adf2d5782 2026-12-11-pg63-N124-high-v2-safe-1-11-43-runlog.txt
9267c3b061a8949f58b6b2c27005f874fba8048c940f3d46611d740a177f5b55 2026-12-11-pg63-N124-high-v2-safe-2-5-0-runlog.txt
127071fdecab42be346ce0f9c7401dfa435f07c3459181c98b8d7a988b73d999 2026-12-11-pg63-N124-high-v2-safe-2-6-40-runlog.txt
fbe29a44af09e10b36808c2ecfa7c97fd140ed7b09dba94ea7a252664a0dd463 2026-12-11-pg63-N124-high-v2-safe-2-8-41-runlog.txt
ab23a5aeacaadf8576cd5a84fcc6c2da839c6867096bafb92b67a69c8cfd0a32 2026-12-11-pg63-N124-high-v2-safe-2-10-43-runlog.txt
874bb624d20c6ff7c5be75c4ed0763d09d9eb787f1069a955f87c03d7a1a1f58 2026-12-11-pg63-N124-high-v2-safe-3-5-38-runlog.txt
4be6ca3144f7309dc6280a12f9957576d1744f50ed2fede86684f2a7ce4b90f6 2026-12-11-pg63-N124-high-v2-safe-3-7-41-runlog.txt
c3673236ce3aedd2505eaf51f78373caefe2b58e26b51070f0271dc6700c92a6 2026-12-11-pg63-N124-high-v2-safe-3-9-43-runlog.txt
07f4f88c76045ad636e54ccccf8d134c1584ddfd974d64ec7e80ae1359f75ba3 2026-12-11-pg63-N124-high-v2-safe-4-5-0-runlog.txt
4768a0b8270cd10c0036ffbb2a7ec5bea6983b943cd83584d10aa6e18cc66e1b 2026-12-11-pg63-N124-high-v2-safe-4-6-42-runlog.txt
cea4eadaa192e1a2abeb921fbb8bab783faa38a9d5f521803043074eb21dfddd 2026-12-11-pg63-N124-high-v2-safe-4-8-43-0-200-runlog.txt
23f73a4c5dc4a2d7607814a42850c2df2f5f00d378d9c6f0f42994181eb2e4db 2026-12-11-pg63-N124-high-v2-safe-4-8-43-200-444-runlog.txt
56f3b6ccc1c59dfed4267a8b051839eccbad0679534ff014d78c8122a9b9df0b 2026-12-11-pg63-N124-high-v2-safe-5-5-42-runlog.txt
a0bc4f404dff9119fcfd45dca3984bd57e0380a51706cc3dc8612aa5211796c1 2026-12-11-pg63-N124-high-v2-safe-5-6-43-runlog.txt
e78783ce43eef7c7345fab9c64d859334fa9bbf622652c18b3c9eff4d4fc330b 2026-12-11-pg63-N124-high-v2-safe-3-5-0-runlog.txt
8ebece6bab116b45de1cbcc6e45ac1bac68b9130cffefbda7f2433e22fc0e7b6 2026-12-11-pg63-N124-high-v2-safe-3-3-38-runlog.txt
8e199db34ba78e0cef0fe4d17651100f3e45b2bf0b4edce3f185acafd70a549e 2026-12-11-pg63-N124-high-v2-safe-3-4-39-runlog.txt
a96f0abab62e2deb9c951ddbc460b9762a365ad1407f67adbeb36bfccdac5a6b 2026-12-11-pg63-N124-high-v2-safe-3-5-40-runlog.txt
```
