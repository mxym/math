# Reproducing the upper bound of 128

Main proof `README.md`. This excludes a 129-cap; it is not an exact value. No earlier size-130/131 package was edited. All mathematical case cores completed in their dedicated author runs. New checkers normalize the final assertions/log names around those same algorithms and counts. The single full verification driver has not been rerun as one aggregate job.

## Reproduce

Run the commands below from this directory, preserving the dated filenames and the UTF-8 bytes. Run `python3 2026-12-11-pg63-N129-verify-all.py`; `--list` prints every component. Recommended five separate jobs with `--group foundation`, `--group h46`, `--group h47`, `--group h48`, and `--group h49to56`. Later groups use the geometric proven lemmas of the earlier groups as mathematical hypotheses; compiling and running the scripts in parallel does not change these dependencies. Rough estimate 1–2 hours sequential, depending on CPU (legacy Γ47 and H47 bitsets are longest). Python 3.10+ stdlib. The three native helpers are embedded C++17, compiled normally with GNU `g++ -std=c++17 -pipe -O3 -shared -fPIC` in a temporary directory; their actual tested Linux read-only approach is `--memfd` with GNU g++/ld, `/proc` and x86-64 popcount. No solver, internet, or other data required.

## Independent-audit priorities

**Scope of the 46 local result.** In PG(5,3) alone, a 46-cap with all 4-cuts≤18 and solids≤8 necessarily contains a literal J8⊂K18, by Griesmer inside H46 and inside K18. The four bank widths over J8 total38 and are bounded by10, so exactly 10/10/10/8 or 10/10/9/9. These are local assertions without any N, Ward, or global geometry. Both verifiers regenerate the 3 literal J8 types and 19+8+41 pointed K18 orbits; for each use independent basis translations of the two directions to normalize A,B without reassigning K. The first local proof uses fixed native old N130 machine source, hash unchanged, 68 rows and terminal0. The fresh balanced shape has 33,165,759 exact C nodes, 6,064,298 D holes of size≥9, 5,007,197 D holes after saturated-capacity pruning and no complete leaf. The balanced positive control has 46 true cap points, max4-cut19, all solids≤8 and actual widths 10/10/9/9. The only instance of N=129 is when arguing a hypothetical cap with max≤46 has no K19 or J9 by its pencil/solid sums. The [129,7,≥84] Griesmer contradiction excludes ≤45.

**Bad20 and no9.** Pinned old seven bad20 geometric representatives regenerate the H48 catalogue in the same K chart. Under N129, true double48 remaining sizes are (25,28)/(26,27) in both directions; mixed H48+H47, needed for the new one-H48 pencil, requires (27,27). Γ2 has actual 30 H48/1170 H47 affine tails, Γ4 2/78. Real mixed distinct graph/size solves: 2988/246; all fail. Then in H48 containing a J9, the existential complete K*19 and its own J*9 are not identified with original J. The new N129 J9/K19 glue replays all 34 pointed orbits, including every incomplete orbit, across (26,28),(27,27),(28,26), rejecting all 1648 possible individual 47 tails in their pairwise combinations. Three heavy rows each tested 55062 distinct graph/size masks. The old complete19 lemma and the 2004 local theorem imply no further global assumption; no Table 3 ambient threshold is used.

**Ordinary H47.** Reuse the independently scoped no9/no20 same fixed 19-cut classification of genuine H47, not a global bound or a classification of all H46. Three H47 would lose just24 among full same-chart banks against25 disjoint triples. The sole remaining pencil type 46/46/47/47 demands two 27 branches. New Δ bitset full 17,154-left traversal gives 106,786,096 positive raw candidates, 1,874 post-match, and no viable pair. Γ's old three disjoint intervals cover all 68,770 left orbits and already have zero via positive-side ≥27, without the previous negative cutoff. These are sufficient and no convenient relabeling of the common K differs between the two H47s.

**H48 and high spectra.** Γ26 and Γ36 are new complete actual matching certificates. H48 pair thresholds now sum52/min24 through 19 and sum51/min21 through 18. On each actual K19, H48+H47 mixed positivity 26/27 both ways yields 29,168 raw, zero after matching, establishing (27,27,27) in all 48 genuine 19-normal directions. Then linear and quadratic moments vanish directly; no centering by dividing by the outer mass81. Real split Gram radical yields four 18-cuts and nine cells of size9 each. Native root solver checks 14,368 actual no9 center banks in each of twelve real H48 shapes: all zero; plain independent control runs confirm multiple rows. The high Δ source rebuilds all five score-17 cases; only (4,5) has four raw ties, each true affine capacity sum32<46. The prior Δ44–47 physical classes, 37 and 25 matchings are reused solely with their local hypotheses.

## Actual author logs

`N129-full-case-logged-output.txt` gives original real full case runs for new bad20, all 34 no9 charts, Δ balanced H47 and the completed native radical9-cell test. `N129-h46-balanced-native-log.txt` gives all 68 real balanced native rows, exit0, and the exact final assertion wrapper reuses them. The older source hashes are retained without changes. Independent review used the proof, fixed checksums, and selected exact replays; it was not a full second end-to-end run. Where a code revision only turns a logged condition into an assertion, the log may carry the immediately preceding label and not the polished output tag.

## SHA-256 for UTF-8 source and proof files

Full basenames add prefix `2026-12-11-pg63-`.

```text
N129-verify-all.py d581215b6ef71415c55846b052c9032093fd0ab109cd22b777d7ee4350baa58e
N129-full-case-logged-output.txt d169b993621cf05a4b7c249d6f53fedb27a1e86e8e295bc6c63b7996e70b6d26
N129-h46-balanced-native-log.txt f9a0c07fa08d73a7d2a9b5f0d66fd7e8e2a5854b9f6331523875f3cdc7d6458b
N129-bad20-mixed-verify.py 1508741a488572cd1cfeb545bf684828249a3c748a6f4d760e6f2d124beecfe6
N129-no9-glue-verify.py 6d45d47be4296f82da324841887b2f7a60d614dabcb5ac6ae388fdef2a3d3a34
N129-h46-balanced-verify.py c7f12eca032230d11d644d0669dba7098110eaf203af8074a52990e3b5626746
N129-h47-balanced-verify.py b4cffdbe8a1939559315107aed044bb8c87a04a3d07b3c81dfaa8f69e59cc79e
N129-gamma-match26-verify.py e6441ec854501287e5e96e0c3d9b8594a747bebb958ee596ed78ec36ffe2bd81
N129-four-gamma-match36-verify.py 345d022158fcd29f99621c8ef0b668041af0a354147a92b0f1d54e5f0d120a6b
N129-h48-pair-k19-verify.py f2caf97861bc9a5d8c1a014aec6851edab86f21379e0deb570191fc29f8e8e5c
N129-h48-pair-k18-verify.py 76738841655e8d66208bb9182b4bce5a94fe512f2d73b0cbf5a55fe07a7a1c98
N129-h48-h47-mixed-verify.py 636797987f38614f653cd901e2d9599bdc27061ad7137b11bd4610dc3283b54e
N129-radical-9cell-verify.py c8bd6091f793f9d54dfd1fbb1ceceb3283d8b5b8f697834a0dc850e64bb9b020
N129-delta-high-verify.py 057e80acff2ba4dbb24ffd3e2a8820843cbddf826176bec2afa3438ba401d655
N130-bad20-verify.py e0ec46de47df94a7b3b19809b9c58327816a17c462ac0f3ba76af7d09dcfa977
N130-j8-types-verify.py 4f11178dfe6f5152b3aad362910f4ee8a80c00b9f1e9e4984eaaaa47909e214c
N130-h46-special-verify.py a429248fecf138aa46aec726182baea9dad8cdeeae60fd2288625d23068195dc
N130-h47-pair-bitset.py eb20d83701dea43887c56afb3a43139df024c4e8d760b9965818f8a51a47db8c
N130-h47-with-gamma20-verify.py 779e3af6263d2da25243cbf994294c142a272232d387695d556306a71b3f0eff
N130-h44-with-delta20-verify.py 0c3a2e5d4410a871df9f2cb5e433c1989f81cbded54f074fad36cc532da1ec82
N130-h45-with-delta20-verify.py 80843d9625f8a36b31f82926121b0d3d68570bcbb8fb8916248796509a02cb64
N130-four-delta-hill-match37-verify.py bab4428f7a35a68b355376f595da6017a6ca5472e005deae8b3e32d65837f3ce
N131-dep-complete19-verify.py d26e7303d258c9e9dbef8647f1ef3e5ae2b1405c3ac109905e47a35334cee291
N131-dep-match25-verify.py 43b09dc7246d7ea623e4283329ae40cf82a6c482316f4eccca31a58fb975bed5
N131-dep-alien-low-verify.py 00bc2aab7d705bec6fb8af05495b49a99f9c25cd26cd15465ec9e696cac091d4
N131-h47-hill-classification-verify.py 548c56a17b71154aa2c1775982c13d6dbe65261c7df2fadb2bac73c72f1c51d6
N131-h46-47-with-delta20-verify.py 0deeaf12e4a2dfea0a0b438b76ac38934144d9716ee4cb66ca58e9d35f4e1ed0
```
