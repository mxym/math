# #090 upper 130: pinned inputs, proof map and replay manifest

The theorem is no 131-cap in PG(6,3), hence (m_2(6,3)\le130). The exact maximum is not determined. The older upper131 proof and its log are not changed. Main proof: `README.md`.

## Dependency and review map

| Proof part | Main exact files / external restriction |
|---|---|
| Bad 20 gone | `bad20-verify.py`: seven actual 20 types, two physical H48 bank catalogs and (27,27) split. The numeric threshold is new for N=131. |
| No9 final | `2026-12-11-pg63-N131-no9.md`, `dep-complete19-verify.py`, `no9-glue-verify.py`. First rule out H48 through an original J9 using the old **local** complete K19/J* lemma (J* need not be J); then regenerate **all** selections of K19 through the original J (complete and incomplete) in 34 orbits and rule out the four47 pencil. |
| hmax≤46 | `max46-verify.py` plus the six elementary flags in the main note, and the known affine cap bounds 112 and 45. |
| hmax47 | `2026-12-11-pg63-N131-h47-hill-classification.md`, `h47-hill-classification-verify.py`, `2026-12-11-pg63-N131-h47-max.md`, `h47-hill-pair-bitset.py`. Exact normalization over both fixed no9 K19 classes, neither using Δ20-only classification nor assuming elliptic containment. |
| hmax48 | `2026-12-11-pg63-N131-h48.md`, three H48 scripts. K19 catalogue and top Gram; d2 same K18 pairing with the pinned local normalized alien d2 absence. The radical is the actual kernel, not the zero locus of the form. Four true 18 directions give 3×3 tomography; the final 12 exact center-vs-ten-bank tests use the real four ten-banks of each shape. |
| hmax49–53 | `2026-12-11-pg63-N131-h49-h53.md`, `h46-47-with-delta20-verify.py`, `h51-intact-delta-negative-verify.py`, two H52 scripts, r3 `delta-near-verify.py`, literal `dep-match25-verify.py`. The two new 46/47 classifications fix the *same absolute K* and verify genuinely compatible signed-coordinate stabilizers. They have no count or elliptic input beyond that actual designated Δ20 and no9. Triple matching covers every translated/sign third bank, not merely identically paired coordinates. No N=132/135 table used. |
| hmax54–55 | `2026-12-11-pg63-N131-h54-h55.md`, `hill-fourier-verify.py`, r1/2 `delta-near-verify.py`, `gamma-near-verify.py`, `dep-alien-low-verify.py`, `h54-h55-energy-verify.py`. The Gram/quadratic arithmetic is exact. |
| hmax56 | `2026-12-11-pg63-N131-h56.md`, `h56-near-verify.py`, `hill-fourier-verify.py`, `h56-physical-verify.py`. The actual Δ20/47 companion is exhaustively tested whether or not already known to be Hill. |

The three `dep-` scripts are verbatim local inputs copied without modifying their originals. `dep-complete19-verify.py` comes from mxym/math fixed commit 55a41f4cdadd6f34f478eeeeb4a0d2ef4249403e, path research/theory-2026-12-11/pg63-cap-upper-133/pg63-N134-no9solid-verify.py, Git blob 94ec9af42368c26afa2618070f78ed91632a671a. Its statement is only the obstruction to a 48 extension of a complete 19 (no10/no20), independent of the 134 ambient size. `dep-match25-verify.py` and `dep-alien-low-verify.py` come verbatim from the fixed no132/upper131 proof, respectively its local 25-disjoint-triples and local 1/2-deletion ellipse/alien checks. Their SHA-256 is unchanged. For the latter, d1 supplies two Δ normalized aliens (both ≤38 raw holes even with four extra bank removals), d2 supplies no normalized alien at all; no ambient inequality of N=132 is imported. All notions concerning PG(4,3) 20 types, ≥47 19/20, Hill extension of ≥49/good48, no9 19 types and complete19 step are explicitly sourced in the main note. The literature cutoffs 132 and135 in the 2004 paper are not used in this proof.

## Reproduction

Run from the folder containing these scripts, preserving the complete dated basenames and UTF-8 bytes. Python 3.10+, no third-party library, no input files outside the listed local scripts, no network during replay, no `-O`. The driver fails immediately on any nonzero script status.
```sh
python3 2026-12-11-pg63-N131-verify-all.py --list
python3 2026-12-11-pg63-N131-verify-all.py
# Disjoint groups may be run concurrently:
python3 2026-12-11-pg63-N131-verify-all.py --group foundation
python3 2026-12-11-pg63-N131-verify-all.py --group h47
python3 2026-12-11-pg63-N131-verify-all.py --group h48
python3 2026-12-11-pg63-N131-verify-all.py --group h49to53
python3 2026-12-11-pg63-N131-verify-all.py --group h54to56
```
Estimate 20–40 minutes sequential at the measured single-worker speed, dominated by the two ordinary h47 pairing replays (many millions of profiles bitpacked together), the two true 47 classification searches, no9 gluing and H56. On faster CPUs or parallel groups much shorter. This is an estimate, not a claim of a complete new one-process replay.

## Terminal counts and scope of replays

* True bad20 counts (Γ₂/Γ₄) 30/2 and 465/3 true pairs, zero (27,27) completion. No9 last branch: all 34 pointed J9/K19 orbits, actual H47 bank counts sum1648, zero (28,28).
* hmax≤46: 5281 types, positive certificate minimum 540138152. hmax47 classification: distinct K19 quadratic ranks5/4, Δ exact B ranges [1,23999], isolated24000, [24001,32492], Γ [1,21300], no non-Hill in any. Ordinary field checks: Δ 17154 left orbits, 54,384,379 raw positive, 328 after the genuine disjoint positive conflict matching, zero after negative; Γ exact disjoint slices [0,20000),[20000,45000),[45000,68770), positive-raw totals14650/17058/17118, zero after positive pruning. Final bitset source adds assertions of the unchanged traversal and the old-negative explicit matching.
* hmax48: 12 Δ and no Γ, zero sharing 19, no sharing18 (only two relaxed Δ raw pairs both (27,40), exact caps16/22). The 12 radical center tests each enumerate 6272 possible center banks; first-direction survivors 24/24/24/24/30/33/34/35/28/27/33/28, then none. Fresh final-source replay of all H48 components completed.
* No9 46/47 containing designated Δ20: 4811 B-orbits each, exact post-prune tails419472 and99911 respectively, zero non-Hill. Both final merged-source cases replayed completely from zero with exit0.
* h51 strengthened negatives: (5,5,22) 420797 calls; (5,6,23) 1154757; (5,7,24) 3555809; (5,8,25) 10545199. Every case covers2544 left orbits and zero possibilities.
* h52 (4,6) exact combined score≤18 and no survivors, 1490 tight intersections; (4,7) 225730 tight intersections, twelve true tied deletion pairs, exact affine caps each sum <50. (4,8,24) exact negative zero, 444 left orbits, 1323908 calls. h53 r3,s8 max18, 250476 tight intersections, zero possible. These terminal results re-use only exact arithmetic, not the exploratory LP.
* h54/55: Δ thresholds at r1/2, s8 max15/16, Γ separate-mask upper bounds 5/6/10. h56 Γ `r0,s8` joint larger-mask bound3; Δ 6+12<19. h56 gluing full raw exploration with actual Δ20 and H56 had 5,826,737 C nodes, 27,654,234 D nodes, 11,648 raw eligible final tails, all in [104001,114308]. That complete suffix replay with both true physical orientations gave 8,108,736 D nodes, all 11,648 regenerated, zero. The unified source can be rerun from zero, and the split evidence avoids relying on a truncated process.

## SHA256 (fixed proof/code files)

```
ff5b4913b01809e49be4dcc53b86c30c89e14b8adf61998f5e0e45738386968c 2026-12-11-pg63-N131-verify-all.py
d26e7303d258c9e9dbef8647f1ef3e5ae2b1405c3ac109905e47a35334cee291 2026-12-11-pg63-N131-dep-complete19-verify.py
43b09dc7246d7ea623e4283329ae40cf82a6c482316f4eccca31a58fb975bed5 2026-12-11-pg63-N131-dep-match25-verify.py
00bc2aab7d705bec6fb8af05495b49a99f9c25cd26cd15465ec9e696cac091d4 2026-12-11-pg63-N131-dep-alien-low-verify.py
4c12e2ab772f0060f044a9dc4f25d8e1516e4c84bcc96a51d9c3635c7c15bf5f 2026-12-11-pg63-N131-bad20-verify.py
3d45c83b6709f7d4c1415276d19105e92d74d2ee04e5be804cc25b0d97fa0d16 2026-12-11-pg63-N131-no9-glue-verify.py
8d8b3d708ff8db5844971d848996cc24bc498320cbac0ad1c820dd025364ebaf 2026-12-11-pg63-N131-max46-verify.py
548c56a17b71154aa2c1775982c13d6dbe65261c7df2fadb2bac73c72f1c51d6 2026-12-11-pg63-N131-h47-hill-classification-verify.py
75aae83e951268a78a145de0362e7c5a49b7f251682bdb7aa45a8223fdb58649 2026-12-11-pg63-N131-h47-hill-pair-bitset.py
8080771958b701b717af663a435d34f07f9653376676845b60a2e3f2ded3d120 2026-12-11-pg63-N131-h48-d1-catalog-verify.py
bde76e547376bfb1ce1cb8b715c92b62851af1d0eb4191c60df2fbbcf14f9af7 2026-12-11-pg63-N131-h48-d2-verify.py
fef8e2de3fe6411f35c9b030772ce949d5dcc6f5d83f154d9e6d9b8af38b4ac2 2026-12-11-pg63-N131-h48-radical-rows-verify.py
0deeaf12e4a2dfea0a0b438b76ac38934144d9716ee4cb66ca58e9d35f4e1ed0 2026-12-11-pg63-N131-h46-47-with-delta20-verify.py
872a4b7434302f90403866b13be7126ff07ceb3dc53917d15e3e317f47eb1ac8 2026-12-11-pg63-N131-h51-intact-delta-negative-verify.py
ce6305cfd58997f0eacc24f4c3bf16411fdc1d7b8ddc0d53e2a90fd1ca47a125 2026-12-11-pg63-N131-h52-near-verify.py
da6504034b78f5d04e425cc79e09c568b595ccf49ee10673ac59ec96923944e5 2026-12-11-pg63-N131-h52-delta-4-8-24-verify.py
4431504ac2576be161da5f8491d4aecbd891ba9e082b12c7ba124ef2c2adeb05 2026-12-11-pg63-N131-delta-near-verify.py
20c8940270474f3b43207401b77565f140974dc63ac6e890b35f3e7d752fce0d 2026-12-11-pg63-N131-gamma-near-verify.py
438170478d12349af4aaaddd6f52c67e34211d160498b5ce3d3588e0e30cd550 2026-12-11-pg63-N131-hill-fourier-verify.py
851479382154fa8d74c37baa3b72132b99685849e9612faa0375000f977ba2b3 2026-12-11-pg63-N131-h54-h55-energy-verify.py
07808af3b60a75e3e805180c2cb8fbd096823a80055f02e3201d98761f322869 2026-12-11-pg63-N131-h56-near-verify.py
d2deb0d9a305a4c089a17efe28f40da5d8717bee50b744d45aacd62568dbbea4 2026-12-11-pg63-N131-h56-physical-verify.py
```
