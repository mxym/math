# #090 upper 131: fixed audit manifest

Main proof: [upper bound 131](README.md). New bound only: no 132-cap in PG(6,3), hence ≤131. No assertion of exact maximum. Prior public 132 snapshot untouched. The nested local complete-19 lemma is pinned at mxym/math commit `55a41f4cdadd6f34f478eeeeb4a0d2ef4249403e`, directory `research/theory-2026-12-11/pg63-cap-upper-133/`, files `pg63-N134-no9solid.md` and `pg63-N134-no9solid-verify.py`. Its local numerical input does not depend on N=134; no other old numerical search is required by the new checkers.

## Reproduction

Run the commands below from this directory, preserving the script filenames and bytes. Python 3.10 or newer, standard library only; no solver, catalogue data files, network, or random searches. Do not use `-O`. Run:
```sh
python3 2026-12-11-pg63-N132-verify-all.py
# To parallelize the one long bundle:
python3 2026-12-11-pg63-N132-verify-all.py --skip-delta
python3 2026-12-11-pg63-N132-verify-all.py --only-delta
# Optional local old complete-19 lemma, independently replayable:
python3 pg63-N134-no9solid-verify.py
```
Each individual Δ case can be replayed separately as e.g. `python3 2026-12-11-pg63-N132-delta-negative-verify.py 7 7 27`; the default checks all cases. Expected serial runtime roughly 20 minutes at the observed CPU rate, dominated by the 139M-call (7,7,27) and 70M-call (6,8,27) cases. All constituent cases completed; the largest case was independently checkpointed at orbit 21,400, with its two exact runs recorded below.

## Exact evidence summary

* Bad-20 no9, seven original caps: the normalized 48-tail counts by type Γ₂ to Γ₈ are 30,0,2,0,0,0,0. All 465+3 possible same-K unordered pairs fail. The complete-19 step uses its own J*, not the original 9-solid.
* Disjoint cross-fiber matching: 486 sign/shift cases per full Δ and Γ chart. Every case has 25 actual collinear vertex-disjoint triples; fixed certificate for the involuted greedy exception. The first 20 negative conflict edges used for the near-hole bound are a separate, explicitly label-checked matching.
* Near-Hill normalized deletions: Δ (4,7) max19 versus necessary20, 62,338 tight intersections; Γ (4,6),(3,6),(2,5),(1,4),(0,3) pair-load bounds 15,13,6,2,0 versus required18. The auxiliary Γ (3,7),(2,8) check returns zero exact residuals after selectively computing mask unions.
* Non-Hill/alien d1–3: Δ d1 finitely two alien fibers, combined raw holes ≤38 after up to four original-bank deletions, and 16 internal 20-cuts apiece. All other d≤3 alien-fiber counts zero. d4 for h52 has thresholds (r=0, raw≥44), computes D 739,535 and Γ 233,385 nodes; h51 uses (r=1, raw≥46), D 26,623,260 and Γ 8,483,653 nodes. d5 h51 (r=0, raw≥45), D 1,020,322 and Γ 419,925 nodes. Zero raw survivors in every test. d4 projective restriction ranks 14/13 are fully explored; d5 literal rank-stratum counts for Δ are 14,004/1,500 and Γ 14,424/1,080 at ranks14/13, respectively.
* h54 and h53: h54 literal two-deletion spectrum 126/144/38; h53 raw preloss spectrum {10382:2520,10487:10080,10550:8400,10571:6720}. 55 three-deletion orbits cover all27,720 triples; 120,120 factored nonzero quadratics give max8324<8927. Final centered Q=0 gives 6092<8927 analytically.
* h52: 478 four-deletion orbits cover 367,290 literal subsets; 12,906 moment forms exact, maximum6239<8840. High-cut section rules cap all positive-d cases at47 and intact Γ at49.
* h51: 4,275 five-deletion orbits cover all binom(56,5)=3,819,816 sets; actual observed 791,289 moment forms, maximum8343<8748. Positive-d Δ and Γ with d≥2 cap47; Γ d1 cap48; intact Γ only cap51. The exact selected check asserts these arithmetic consequences but doesn't assume a higher local cap.
* h48: 12 normalized Δ ordinary profiles with no20, no Γ, two Δ aliens each excluded by 16 genuine internal 20-cuts. 78 unordered pairs, only four meet both raw thresholds, zero compatible. Rank4 split global Gram, 5906 pencil types and integer flag score min92,848,043.
* hmax≤46: 4820 pencil types, minimum 71,097,283. hmax47 excluded geometrically.

All intact-Δ negative tests had zero acceptances. The case table is (r,s,z): left orbits; DFS calls:
```
(2,8,23)    11        16,164
(3,7,23)    66        45,288
(3,8,24)    66       132,784
(4,6,23)   444       137,962
(4,7,24)   444       412,896
(4,8,25)   444     1,234,153
(5,5,23)  2544       369,995
(5,6,24)  2544     1,038,358
(5,7,25)  2544     3,289,996
(5,8,26)  2544     9,876,565
(6,6,25) 12653     7,105,336
(6,7,26) 12653    23,098,520
(6,8,27) 12653    70,240,489
(7,7,27) 53150   139,285,899
```
The two actually executed checkpoints for the last case:
```
PROGRESS 7 7 27 21400 passes 0 calls 56728886
RESUME 7 7 27 21400 prior weight 3364160 prior calls 56728886
RESULT 7 7 27 0 0 82557013 with prior 139285899 orbit count 53150 samples []
```
Combine the fields `r,s,z` and `orbits/calls` with the independent geometry; do not substitute a positive relaxed DFS branch for an actual cap.

## SHA-256 of fixed files

```
7410c2a29ef532778d2316757d5d58122c64e7f1b127e1d9c84b69eb537db892 2026-12-11-pg63-N132-delta-negative-verify.py
8d962da8d9498bbdba91571cfdf8a33edb7d3207fea1251feed996d8a593f941 2026-12-11-pg63-N132-near-hill-verify.py
670e705aa45e6c395b1cadb386ab78ef57f502fcec88cd38b1412acf837660d1 2026-12-11-pg63-N132-h48-catalog-verify.py
2837a250b74e47ca324cf495f5105d2dcf2e3fbfe6d1203abbbfbdeebd9959ac 2026-12-11-pg63-N132-h51-energy-verify.py
e8392a206c3fb7f4ac50f18cd6cd94bc0db11ddea1ed55123b9d39f5d9e45809 2026-12-11-pg63-N132-h52-energy-verify.py
ff78bec80fa859a4c77963306c8697136dcffcdd51e8c1e0773c3613d2d79aaa 2026-12-11-pg63-N132-h53-energy-verify.py
00bc2aab7d705bec6fb8af05495b49a99f9c25cd26cd15465ec9e696cac091d4 2026-12-11-pg63-N132-alien-low-verify.py
8736644ea286021e3d2846998b1e4a606d11fe5969f30e0518a5b4899931e7d7 2026-12-11-pg63-N132-alien-high-verify.py
d67d8af6da28b398e77bf2435fc89714875a3befa03114a1b82c3e7064a7af8e 2026-12-11-pg63-N132-bad20-verify.py
43b09dc7246d7ea623e4283329ae40cf82a6c482316f4eccca31a58fb975bed5 2026-12-11-pg63-N132-match25-verify.py
afd45ac05260dec348def6251df0864d716bf608507aa8db22808a66fdb1fcf9 2026-12-11-pg63-N132-max46-verify.py
922efe419ccdc5bec4b7572b0d8ff1c04de8481bf1921da82fc23ab7b7f504cd 2026-12-11-pg63-N132-h48-flag-verify.py
6e3cb395f4d62ff0acbbbb9ecb2f4f6d60939bea6d82dfcc76eacd79e88d61a5 2026-12-11-pg63-N132-verify-all.py
```

## External range bounds used by the exact flag generators
The generators for max≤46 and max=48 start the hyperplane size at 20 because the complement of a hyperplane is AG(6,3), whose cap maximum is 112: Aaron Potechin, *Maximal caps in AG(6,3)*, Designs, Codes and Cryptography 46 (2008), 243–259. Each pencil size difference h−x is at most45 because the corresponding fiber is AG(5,3): Yves Edel, Sandy Ferret, Ivan Landjev and Leo Storme, *The classification of the largest caps in AG(5,3)*, JCTA 99 (2002), 95–110, https://doi.org/10.1006/jcta.2002.3261. The cap maximum10 in a solid PG(3,3), used by no9, follows either from the known oval/ovoid theory cited in the 2004 paper or from the exact finite local 9-cap enumeration in the pinned earlier no9 checker (every 9-cap extends uniquely to at most one further point).

The h48 final test has no inequalities from a numerical relaxation; only the derived integral flag equalities remain, with a strictly positive integer certificate. The previously fixed 132 upper bound is not used as logical input (only the independent, old local complete-19 lemma is imported). Any >132-cap contains a 132-point subcap.

## Validation scope

The fixed certificate and geometric proof were independently audited. The component replay is separate from verification of the imported literature and from the question of the exact maximum.
