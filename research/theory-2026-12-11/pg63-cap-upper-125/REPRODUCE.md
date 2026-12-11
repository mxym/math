# #090 upper 125 fixed author manifest

This is the exclusion of every 126-cap in PG(6,3), hence upper bound 125. It is neither an existence result nor an exact maximum. The earlier upper126 and upper127 packages remain unchanged. Main proof: `README.md`. Audit notes: `2026-12-11-pg63-N126-upper125-audit-details.md`. Run ledger: `2026-12-11-pg63-N126-author-runlog.txt`.

## Running the new package

Run from this directory, preserving the exact dated filenames and UTF-8 bytes. Use no optimized Python assertions. Tested Python 3.12.16, GNU g++ 14.2.0, GNU ld 2.44, Linux x86_64. The Python only certificates use stdlib. Native kernels use GNU C++17, popcount, and anonymous Linux memfd compiled by g++/ld, so they do not require a writable source directory, network, or external solver.

```sh
python3 2026-12-11-pg63-N126-verify-all.py --list
python3 2026-12-11-pg63-N126-verify-all.py --group foundation
python3 2026-12-11-pg63-N126-verify-all.py --group low
python3 2026-12-11-pg63-N126-verify-all.py --group high
```

Without a group the driver runs all new checks. The whole monolithic driver was not run; the author ran component proofs and real shards. Runtime depends on native performance: allow roughly an hour or more in serial; parts can be parallelized. For the low max45 test, the fixed individual invocations took tens of seconds each plus chart preparation; separate exact shards were `1 2 6 8`, `11 14`, and `19` after `--memfd`. The heaviest actual J9/K18 pair job was chart106, around several minutes with other jobs sharing cores. The H46/J9 K19 three shards use true indices 0–11, 12–22, 23–33, not padded shapes. The high large-tail split can be verified as a single invocation, or the r6 set verified via half-open 0–500 and 500–12653. The author's corresponding two shards completed with exact weights 75,440 and 1,872,352. Fixed r4 final-source repetition was still running at author-log freeze; original native mask search fully exited 0 with the three exact raw capacity entries, and only zero/histogram checks and input schema were added.

## Audit-critical outcomes

- New no9 hinges on the already fully rejected J9 carrying an actual K19, *then* on independently changing the absolute chart for the saturated all-K18 J9. 120 flagged models are covered by 74 actual K18 models through 46 explicit invertible maps. The 74 real outcomes are individually logged. The representative's own genuine J9 is allowed only because all J9 in the whole hypothetical cap satisfy the saturated condition; no flag-preserving claim is made about the 46 maps. Independently, no10 is an actual J10/K19 paired exclusion with the one exceptional K18 in its thirteen K, not a rounded average.
- At max45 the new N126 geometry needs 68 pointed inputs but only seven unflagged K18 representatives. The exact 61 projective maps prove coverage; any J8 on the transported cut obeys the six deficit profiles and supplies two same-type H45s. No cache removes a candidate. Fixed chart19 exited 0: 11,951,936 C nodes, 420,936 completed C banks, 4 exact H45 tails, all type (7,10,10), 1 absolute left representative, 2 raw-reaching pairs, 4 exact hole questions, 0 true pairs. The earlier dynamic source and fixed version have byte-for-byte equal CPP. The fixed version adds requested representative guard/bookkeeping and exact final coverage print, and removes the old generic 68-chart CLI default. No mathematical cut or pairing routine is changed. The two separate literal H45 positive controls recover their expected physical 27-point tails.
- At high `(4,8)`, only three unclipped coloring capacities meet 44: one (20,24), two (24,20). Each true outside H is at most43 and the true K20 has 20, so each affine bank is ≤23; consequently all three actually give a sum ≤43. The raw search, score≥14 and padding premise are unchanged. Larger true deletion transitions are matched by negative-first exact covers; (6,6) exhausts exactly 1,947,792 left subsets in 12,653 verified group orbits, with 973 generated exact right sets across those representatives and zero even at the conservative necessary capacity stage.

## Inherited independent inputs, not replayed simply by this driver

The primary projective classification source is Barát–Edel–Hill–Storme, JCMCC 49 (2004), [primary paper](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf), with its stated theorems and quoted Hill–Jones boundary as scoped in the fixed proof. This package uses unchanged earlier local lemmas, not earlier final ambient bounds: the complete19/J* flagged obstruction, seven bad20 types, true K19/J9 and K19/J10 flagged chart classifications, (H46 without J9/K19 impossibility, exact Delta/Gamma19 local low-H classifications, ordinary 12-tail Δ19 H48, Delta20 H44–47 / Gamma20 H46–47 high classification, and actual three-tail loss≥27 / four-tail loss≥38. Use the frozen requirements in the [corrected upper-127 manifest](https://github.com/mxym/math/blob/95a4944ff8d0de14fae8265a93cb39992516f864/research/theory-2026-12-11/pg63-cap-upper-127/REPRODUCE.md) and [upper-126 manifest](https://github.com/mxym/math/blob/28660fee011d32138678ecfddd9ea860d1c72963/research/theory-2026-12-11/pg63-cap-upper-126/REPRODUCE.md). New `Gamma-intact20-H45-verify.py` is not the old Γ19/H45 result. If auditing from first principles rather than the frozen local results, run that local lineage as needed; this driver only stages the present exact additions.

## Fixed SHA-256 (UTF-8)

Each basename below has the prefix `2026-12-11-pg63-N126-`.
```text
bad20-verify.py 3ca8b70a03daf93645b356ac955a2808a4e17f090477964f63c6463899f7b551
J10-H46-pair-verify.py 44ef2011e98e303c9dad5bd938fa540e3f51519c3afa450712eda9546d8c58b1
J9-K19-H47-pair-verify.py 32d2d9b7567557665241ab34224915b125b3affec191a68790e163f2274f4651
J9-K19-H46-pair-verify.py ca68018b4ca78eb292b3c140ac97bcffe8f3195bb24aaaad4616e973afe83b7b
J9-K18-projective-cover-verify.py b7391323de5e401227233adb46f14cfa2ea71c30e41f736500537341cd69f80e
J9-K18-74-representatives-verify.py a28fd06ace843f532ed1d8e31e813000ac08ea6ef2de59bc5e2cfeb62ce06c38
Delta-four-delete39-verify.py 97b18bddd47b1b9e0497145f7dbdc3877f5a02059a5e92adcb4bd7d4c0b5f2ae
Gamma-four-delete39-verify.py 79dfc5b5dd1dc4a3b9b0514ebec97c798c985fa251943ae23283493b9f26e990
Gamma-intact20-H45-verify.py 40dace2b516a19f4c9424881f471eea87621d39cb271b52f5090e3d70bb0d565
H48-pair-K19-2425-local-verify.py 007d4afe61a8b5fef27249ad0c4372f7af0db8005381e8bdc4180ce70508ecc7
H48-H47-K19-2525-local-verify.py e27153f23755555e92d2ce31256fd9eb639ff4394e0ca8207aa4ebffae41c3c1
J8-three-orbit-verify.py db911b6baba6ac81e74897c264615f6693620b2f37aad7ef936dc19ec3b535cc
max45-quotient-deficits-verify.py 957166b110ee8e18841cc1eebf4d6d46ac64c24a6cef99bfc357949bd7340904
max45-K18-J8-projective-cover-verify.py 9738707b423c1226c8e948431a49e8c6b7ae61a4c0d3330c77edae654eea2f03
max45-K18-J8-dynamic-positive-verify.py d9e70aef3095c7eaa28e27b82fe28adf8159622e3323b4905780e610ff242868
max45-K18-J8-seven-representatives-verify.py 1761815ce384a445c5f971c1665160a677fef92dd702fbadae216c02ac18f1d0
high-r0-r4-verify.py dcf8be0602cae9d16960b63582285167bfe5a6df8d8cf71185a55a9eaa8909a6
high-r5-r6-negative-first-verify.py ddb2eb82284395640793217a381f5cc570afb77c2a7d7021811699617d016635
verify-all.py 557b4371ddce86f09b83a6faeff6dd7aaedd2b2984a6a799299c7a8972b2f935
2026-12-11-pg63-N126-author-runlog.txt 8b2a1b4b940a7fbf5f3aa7f0b730963ad9d2610edeae0a48471a59832b592743
H45-counterexample-verify.py 52088ff976ecef3cf47d353977153a40253d363d09adc01dda9901fc4cda55ad
```
