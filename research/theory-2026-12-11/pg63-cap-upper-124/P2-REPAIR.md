# Upper-124 certification correction (v2)

The previous snapshot is superseded. This package repairs the high-section calculation for N=125 and does not certify N=124.

## Mathematical replacement
Replace the paragraph beginning “The triangle-strengthened padded computations” in the original proof, and its numerical counts. In positive shore e1+e2, the number of free diagonal positions is exactly |R∪S|=r+s−|R∩S|; add p actual newly unlocked non-diagonal positions. The 40 base negative positions are arranged in 20 incompatible pairs (their nonzero direction lies in the actual Δ20), so the negative cap takes at most 20 base positions, plus n actual unlocked nonbase positions. The two true affine shores therefore total at most 20+r+s+p+n−|R∩S|. Their true required total is 33+r+s, implying score p+n−|R∩S|≥13. Charge no extra compulsory loss from any P2 center. A padded right deletion set S′ adds only indices outside R, preserving the overlap penalty and monotonically enlarging the actual signed holes. The raw score cannot decrease. A padded test requires only the minimum total of the original interval, not an inflated 33+r+|S′|. The physical cap bound ≤23 on each side and actual Δ direction/affine-third checks are unchanged.

Why the original loss was invalid: for a center a_i+a_j with only two ordered representations, freeing it does not ensure that both 2a_i and 2a_j are free. R=S={16} on the literal Δ chart gives precisely one diagonal and five eligible centers, a real 6-point compatible positive cap; old marking incorrectly deducts one. Standalone [`P2-pruning-counterexample.py`](P2-pruning-counterexample.py), exit0, independently proves the local defect, not a geometric large-cap counterexample. This witness does not meet the actual two-shore ambient target.

## Replacements and exact diff
Replace only the two marked source names in the frozen N125 driver by their respective -P2disabled-v2 names; preserve all arguments. Other source files and thresholds are unchanged. Verified both differ in SHA from their old version, both no longer contain `lose++`, and byte-for-byte differ only by:
```diff
-  for(int i=0;i<40;i++)if(!(edgeends[i]&used) && !(edgereq[i]&~Z)){used|=edgeends[i];lose++;}
+  ; /* P2 loss disabled: the center can be free without both diagonals. */
```
The existing initialization lose=0 is now permanent, and all calls pass it by value. The old independent raw and large negative predicates do not use any P2 loss. No new dependency on earlier ambient bounds is introduced.

## Actual affected replay receipts
All 15 cases below exit0 with the above changed source hash as line1 of each stdout file. The seven coupled rows assert both possible exact survivor counters zero; the eight union rows explicitly report true successes0. Arguments are r,s,total,[lo,hi). The last four disjoint actual ranges cover 444 left orbits, weight 19805+14320+12480+12300=58905. Their aggregated counters orbits / tight / leaves / hits are 444 / 5329030 / 10107901 / 9812890. Old reported P2-charged candidate totals are superseded.
| Scope | Left orbits | Orbit weight | Tight | Leaves | Hits | True |
|---|---:|---:|---:|---:|---:|---:|
| 0,9,41 | 1 | full by source assertion | 7250 | 0 | 0 | 0 |
| 1,7,40 | 2 | full by source assertion | 0 | 0 | 0 | 0 |
| 1,9,42 | 2 | full by source assertion | 20399 | 0 | 0 | 0 |
| 2,6,41 | 11 | full by source assertion | 0 | 0 | 0 | 0 |
| 2,8,42 | 11 | full by source assertion | 23372 | 0 | 0 | 0 |
| 3,7,42 | 66 | full by source assertion | 20600 | 0 | 0 | 0 |
| 4,6,43 | 444 | full by source assertion | 22975 | 0 | 0 | 0 |
| 0,12,43 | 1 | 1 | 45543 | 3886390 | 1073060 | 0 |
| 1,11,44 | 2 | 36 | 85740 | 2734499 | 1631276 | 0 |
| 2,10,44 | 11 | 630 | 438766 | 3815839 | 3041470 | 0 |
| 3,9,44 | 66 | 7140 | 1806852 | 6059708 | 5925647 | 0 |
| 4,8,44,0,160 | 160 | 19805 | 1584447 | 832995 | 799520 | 0 |
| 4,8,44,160,260 | 100 | 14320 | 1129163 | 873873 | 835227 | 0 |
| 4,8,44,260,350 | 90 | 12480 | 1144974 | 1319367 | 1262642 | 0 |
| 4,8,44,350,444 | 94 | 12300 | 1470446 | 7081666 | 6915501 | 0 |

Reproduction: Python 3.12.16, GNU g++ 14.2.0 C++17 and GNU ld 2.44, Linux x86_64. Export filenames with exact 2026-12-11-pg63-N125- prefix and run `python3 <fixed-v2-name> --memfd r s target [lo hi]`; first seven use coupled and the other eight union. Assertions on. These are genuinely changed code runs, not the older provisional receipts.

## SHA-256 of exact UTF-8
```
6483895c16013bc640e88de73b545227dbb9fcbf0b044eed90db182e40c4fee8 2026-12-11-pg63-N125-Delta-high-coupled-footprint-verify.py
842dfadf6aee3fb960479bdebc33d1227e4f0e688e710daa264b289906cde513 2026-12-11-pg63-N125-Delta-high-coupled-footprint-P2disabled-v2-verify.py
f12508e9a7ae479ea3a95f3bdcf4b24898e006f48abebec2880dc4e5c310c3a0 2026-12-11-pg63-N125-Delta-high-fractional-union-verify.py
a1da1c2c5dd566d42708d3fe33445bfead50b2649c2ef54acb51216b59cacff7 2026-12-11-pg63-N125-Delta-high-fractional-union-P2disabled-v2-verify.py
b75744cdf05f092f195314aa469ad83f3abbf7333009b78b2f35efd32018d519 2026-12-11-pg63-N125-high-v2-safe-0-9-41-runlog.txt
277602442e634a8d349c49695b7db1953d1278d57f9f98a70adab1d3400e1e32 2026-12-11-pg63-N125-high-v2-safe-1-7-40-runlog.txt
61de98ee67e7b73323507dbb975b8797011f9aaf5c29dadfb8ef8f6a60a459fc 2026-12-11-pg63-N125-high-v2-safe-1-9-42-runlog.txt
4a94992f8b3ef5b749ec4bf9539f8a5a1a5cb85edf669c9ce1b2435f451b1070 2026-12-11-pg63-N125-high-v2-safe-2-6-41-runlog.txt
aa6b13d48f5abd2f35002af5756934c1d0a675f27539d2fd1b91718cdb82ef0c 2026-12-11-pg63-N125-high-v2-safe-2-8-42-runlog.txt
0560af639b8f7bd29680b04d39966250d483adf7dbcda216025c2bf3afc23a6e 2026-12-11-pg63-N125-high-v2-safe-3-7-42-runlog.txt
895cea812a6ecb59372902dea3f8bbee56126a62d3ee8514aa886fe551ae71c2 2026-12-11-pg63-N125-high-v2-safe-4-6-43-runlog.txt
fafce6d8c9c15a1d5ee5d50095a8f332ba59895a88c2b37768800716659a9fb8 2026-12-11-pg63-N125-high-v2-safe-0-12-43-runlog.txt
1547ae05ba5b579d92d8ad0f099b3953a6de66f3a3c2fd050d7a4ccc654dfb5f 2026-12-11-pg63-N125-high-v2-safe-1-11-44-runlog.txt
e19c8823a508f2e065f310811fb586184cd9c5dc805a78c2bc4867188075d848 2026-12-11-pg63-N125-high-v2-safe-2-10-44-runlog.txt
034837d132d028de0c54eb35c68ea2bc865261d621c1c1957150caa338a60bef 2026-12-11-pg63-N125-high-v2-safe-3-9-44-runlog.txt
346006146f5a38485788598e8303a8fdfb835255f1f8bbe1ae1fe74ad0b61918 2026-12-11-pg63-N125-high-v2-safe-4-8-44-0-160-runlog.txt
b5110d3732abc990671924d02233e2c05695b1de950bc5b5136d3dccde3a0d85 2026-12-11-pg63-N125-high-v2-safe-4-8-44-160-260-runlog.txt
671ccc7898e48d3c7fc44e09ccfebb25287e17c0822e18b37a105d99763364ad 2026-12-11-pg63-N125-high-v2-safe-4-8-44-260-350-runlog.txt
03dfdeec241383161331eb48dbf2f447493c87361cb83c2d1cd18a76b371f03f 2026-12-11-pg63-N125-high-v2-safe-4-8-44-350-444-runlog.txt
```
