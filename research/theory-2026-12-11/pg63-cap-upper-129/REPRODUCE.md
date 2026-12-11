# PG(6,3) upper 129 verification manifest

Main: `README.md`. Three proof sheets are pinned below. This package is the size-130 exclusion; no file in the ≤130 or ≤131 snapshots has been changed. Fixed source review and author execution are complete as described. Independent audit rechecked the key proof steps and selected exact enumeration components.

## Replay

Run from the directory containing the files, preserving UTF-8 bytes, line endings, and dated script basenames. Typical Linux with Python 3.10+ and GNU g++ C++17. No nonstandard Python package, internet, GPU, or input binary data. Only the h46 checker compiles a local C++17 part, embedded as text; it uses the compiler's unsigned 128-bit integer type to represent 81 bits. Standard Linux command `python3 2026-12-11-pg63-N130-verify-all.py` uses a temporary directory to compile with `g++ -std=c++17 -pipe -O3 -shared -fPIC`. Linux read-only fixture, if needed: append `--memfd` (GCC, GNU ld, /proc available; native word population count compiler target on x86-64). That is the actual tested build mode for the fixed h46 check. `--list` prints all exact commands. Groups can be run separately (`--group foundation`, `h46`, `h47`, `h48`, `h49to56`) and parallelized. Portable standard temp-directory build and end-to-end integrated driver have not been rerun as single jobs; exact case sources have completed in the branch-specific runs. The fixed h46 memfd wrapper itself completed with exit 0, not just pre-wrapper core. Expect about one to two hours sequential on one cloud CPU, with the Γ47 classification and pair-bitset stages longest; actual times vary.

## Coverage and dependence

| Item | Inputs, execution and terminal evidence |
|---|---|
| Foundation, no9 | Old pure local complete19 by fixed public code and no ambient N assumption. Fresh bad20 has seven representatives; Γ2 30 tails, 450 distinct threshold checks; Γ4 2 tails, 15; all exact pairs fail. Fresh all 34 pointed J9/K19 (complete and incomplete), with 1,648 true 47 profiles, have no matching (27,28) both ways. |
| h≤45 | Exact first three moments, binomial combination −56,670. |
| h46 | Optional Ward-free check 125,970 weak compositions, 91 valid two-line sums; J8 890→472/58/360; exact local chart 19+8+41. Full fixed Python/C++ run 1,882,910 /1,777,335 /1,292,240 /0. Positive control genuine H46 with max4-cut19 and all solids≤8. |
| h47 | Pinned ordinary Δ/Γ same-K no9/no20 47 classification. Fresh pair checks Δ all 17,154 and Γ intervals 23,000 + 23,000 + 22,770 with both 27/28 orientations, zero. |
| h48 | Correction holds genuinely over both K20 types (full Γ47 check [1,85000]+[85001,98876], 28,922,594 + 27,361,222 raw D tails, zero; old Δ47 plus four-bank 37/35 checks). K19 pairs with targets 25/28 or 26/27 both ways eliminated. All actual d2 raw same-cut pairs and all 12×26,220 radical center banks replayed to zero. The d2 non-Hill prerequisite is the pinned low-deletion lemma. |
| h49–56 | Pinned fixed Δ20 46/47 plus fresh fixed Δ20 44/45; 44 has 11,165 true B orbits plus 9,988,658 tested exact tails, 45 has 4,811 and 1,819,573; both zero. Four-bank literal 37 triples over all Δ signed shift cases, and old 25 matching. Fresh exact (r,s) high subtraction target18 checks complete, max16 and14 on the nonempty final enumerations. |

The only classical external classification dependencies are listed with their scope in the main proof (Barát–Edel–Hill–Storme II, §2–4). Prime-field Ward is explicitly *optional* because the 13-point certificate supplies the same structural implication; Griesmer remains a standard mathematical input. The old five code files below are frozen local lemmas from the N131 upper130 package; no old global N132/N131 inequality is imported. The complete19 source there is byte-identical to the pinned public Git object blob `94ec9af42368c26afa2618070f78ed91632a671a`, commit `55a41f4cdadd6f34f478eeeeb4a0d2ef4249403e`; the other four are already pinned in the prior upper130 package manifest. An upper bound is not a determination of the exact maximum. The full replay and the independent spot checks are distinct.

## SHA-256

Full filename prefix: `2026-12-11-pg63-`.

```text
N130-verify-all.py 9c7d5d59a1b7087dec070470227f469a901fb4915bad871fadeef0f44c0e630f
N130-bad20-verify.py e0ec46de47df94a7b3b19809b9c58327816a17c462ac0f3ba76af7d09dcfa977
N130-no9-glue-verify.py f5b88510ba48539e0202f099501d470fc6b2101b3d25fa6d40f11220e1e92119
N130-moment-and-griesmer-verify.py 6669d2754d51823c135c83f77fc189b1871c600447b53c10c82a7db185837bda
N130-j8-types-verify.py 4f11178dfe6f5152b3aad362910f4ee8a80c00b9f1e9e4984eaaaa47909e214c
N130-deficit-plane-verify.py 92e89bd43019ad5086272e52b87c865cfc20d8c65e6d59a9656d6cdd5c92c5cc
N130-h46-special-verify.py a429248fecf138aa46aec726182baea9dad8cdeeae60fd2288625d23068195dc
N130-h46-native-full-log.txt 931b435cb4de03bc192dca9791e00382a6f62fef0e4ab949e20e54d21ecf80a6
N130-h47-pair-bitset.py eb20d83701dea43887c56afb3a43139df024c4e8d760b9965818f8a51a47db8c
N130-h47-with-gamma20-verify.py 779e3af6263d2da25243cbf994294c142a272232d387695d556306a71b3f0eff
N130-four-gamma-hill-match35-verify.py a23e2fb329ff4f8e5836bf60eb8be0ebb18e75fd8733aad71dc820ff61b3be4a
N130-h48-pair-k19-verify.py 779d7254a105a5422b27ed4c3ddb915407e0160eaad3821f922be013438fecab
N130-h48-pair-k18-verify.py ae70d99b40f7d05653d6d07a8b4b3d0028810cc218538b068d52791184f55213
N130-h48-radical-verify.py 222176d2a43fe84824ac007416a930540a25f8f1e02622e37aa07260174a571b
N130-h44-with-delta20-verify.py 0c3a2e5d4410a871df9f2cb5e433c1989f81cbded54f074fad36cc532da1ec82
N130-h45-with-delta20-verify.py 80843d9625f8a36b31f82926121b0d3d68570bcbb8fb8916248796509a02cb64
N130-four-delta-hill-match37-verify.py bab4428f7a35a68b355376f595da6017a6ca5472e005deae8b3e32d65837f3ce
N130-delta-high-near-verify.py 34d8f4ac8ad94e6f8df6e768801a632df8c4d3fe1a3fd512aeac34605fa8d014
N131-dep-complete19-verify.py d26e7303d258c9e9dbef8647f1ef3e5ae2b1405c3ac109905e47a35334cee291
N131-dep-match25-verify.py 43b09dc7246d7ea623e4283329ae40cf82a6c482316f4eccca31a58fb975bed5
N131-dep-alien-low-verify.py 00bc2aab7d705bec6fb8af05495b49a99f9c25cd26cd15465ec9e696cac091d4
N131-h47-hill-classification-verify.py 548c56a17b71154aa2c1775982c13d6dbe65261c7df2fadb2bac73c72f1c51d6
N131-h46-47-with-delta20-verify.py 0deeaf12e4a2dfea0a0b438b76ac38934144d9716ee4cb66ca58e9d35f4e1ed0
```
